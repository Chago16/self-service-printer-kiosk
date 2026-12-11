import logging
import subprocess
import sys
import time
from collections import deque
from datetime import datetime
from decimal import Decimal

import serial
from serial.tools import list_ports

from app.core.errors.exceptions import HardwareError
from app.modules.payment.hardware.interface import PaymentHardwareInterface
from app.modules.payment.models import PaymentEvent, PaymentEventType

logger = logging.getLogger(__name__)

PAYMENT_UNAVAILABLE_MESSAGE = "Payment System Unavailable. Please contact the kiosk attendant."
RECONNECT_INTERVAL_SECONDS = 3
INITIALIZATION_TIMEOUT_SECONDS = 10
MAX_RESET_ATTEMPTS = 3
MPREMOTE_TIMEOUT_SECONDS = 15
_USB_SERIAL_VIDS = frozenset({0x0403, 0x067B, 0x10C4, 0x1A86, 0x303A})
_USB_SERIAL_DESCRIPTORS = (
    "USB-SERIAL",
    "CH340",
    "CP210",
    "ESP32",
    "ESPRESSIF",
    "FTDI",
    "SILICON LABS",
)


class Esp32CoinPaymentHardware(PaymentHardwareInterface):
    def __init__(self, port: str = "COM3", baudrate: int = 115200) -> None:
        self.configured_port = port
        self.port = port
        self.baudrate = baudrate
        self._serial: serial.Serial | None = None
        self._amount_due = Decimal("0.00")
        self._amount_received = Decimal("0.00")
        self._active = False
        self._locked = False
        self._buffer = bytearray()
        self._pending_events: deque[PaymentEvent] = deque()
        self._next_connection_attempt = 0.0
        self._connection_error: str | None = None
        self._ready = False
        self._phase = "initializing"
        self._initialization_deadline = 0.0
        self._connection_search_deadline = 0.0
        self._reset_attempts = 0

    @property
    def supports_cash_return(self) -> bool:
        return False

    @property
    def connected(self) -> bool:
        return self._serial is not None and self._ready

    @property
    def connection_status(self) -> dict[str, object]:
        if self.connected:
            phase = "ready"
            message = "Payment system ready."
        elif self._phase == "preparing":
            phase = "preparing"
            message = "Preparing coin detection..."
        elif self._phase == "unavailable":
            phase = "unavailable"
            message = PAYMENT_UNAVAILABLE_MESSAGE
        elif self._phase == "initializing":
            phase = "initializing"
            message = "Initializing payment system..."
        else:
            phase = "connecting"
            message = "Connecting to ESP32..."
        return {
            "available": self.connected,
            "port": self.port if self.connected else None,
            "phase": phase,
            "message": message,
        }

    def start_monitoring(self) -> None:
        self._phase = "connecting"
        self._connection_search_deadline = (
            time.monotonic() + INITIALIZATION_TIMEOUT_SECONDS
        )
        self.monitor_connection()

    def stop_monitoring(self) -> None:
        self.reset_session()
        self._close_serial()
        self._ready = False
        self._phase = "unavailable"
        logger.info("ESP32 coin reader monitoring stopped")

    def monitor_connection(self) -> None:
        if self._serial is not None:
            self._read_available()
            if (
                self._serial is not None
                and not self._ready
                and time.monotonic() >= self._initialization_deadline
            ):
                self._handle_initialization_timeout()
            return
        now = time.monotonic()
        if (
            self._phase == "connecting"
            and self._connection_search_deadline
            and now >= self._connection_search_deadline
        ):
            self._phase = "unavailable"
        if now >= self._next_connection_attempt:
            self._connect()

    def start_payment(self, amount_due: Decimal) -> None:
        if amount_due <= 0:
            raise ValueError("The required payment amount must be greater than zero.")

        self.monitor_connection()
        if not self.connected:
            raise HardwareError(PAYMENT_UNAVAILABLE_MESSAGE)

        self.reset_session()
        self._amount_due = amount_due
        self._active = True

    def eject(self) -> None:
        self._ensure_unlocked()
        self.reset_session()

    def abort_payment(self) -> None:
        self._ensure_unlocked()
        self.reset_session()

    def confirm_payment(self) -> None:
        if not self._active:
            raise ValueError("There is no active payment session.")
        if self._serial is None:
            raise HardwareError(PAYMENT_UNAVAILABLE_MESSAGE)
        if self._amount_received < self._amount_due:
            raise ValueError("The required amount has not been inserted.")
        try:
            bytes_waiting = self._serial.in_waiting
        except (serial.SerialException, OSError, ValueError) as error:
            self._handle_connection_error(error)
            raise HardwareError(PAYMENT_UNAVAILABLE_MESSAGE) from error
        if bytes_waiting or self._buffer or self._pending_events:
            raise HardwareError("Payment status is updating. Please wait and try again.")

        self._locked = True
        self._active = False
        self._buffer.clear()
        self._pending_events.clear()

    def reset_session(self) -> None:
        self._active = False
        self._locked = False
        self._amount_due = Decimal("0.00")
        self._amount_received = Decimal("0.00")
        self._buffer.clear()
        self._pending_events.clear()

    def poll_event(self) -> PaymentEvent | None:
        self.monitor_connection()
        if self._pending_events:
            return self._pending_events.popleft()
        if self._serial is None:
            raise HardwareError(PAYMENT_UNAVAILABLE_MESSAGE)
        return None

    def _connect(self) -> None:
        errors: list[str] = []
        try:
            candidates = self._candidate_ports()
        except (serial.SerialException, OSError, ValueError) as error:
            candidates = []
            errors.append(f"Could not enumerate serial ports: {error}")
            logger.warning("Could not enumerate ESP32 serial ports: %s", error)
        self._next_connection_attempt = time.monotonic() + RECONNECT_INTERVAL_SECONDS
        for port in candidates:
            if self._reset_attempts >= MAX_RESET_ATTEMPTS:
                self._phase = "unavailable"
                logger.error(
                    "ESP32 initialization stopped after %s reset attempts at=%s",
                    self._reset_attempts,
                    _timestamp(),
                )
                return
            logger.info(
                "Attempting ESP32 coin reader connection on %s at %s baud at=%s",
                port,
                self.baudrate,
                _timestamp(),
            )
            try:
                self._run_mpremote_reset(port)
            except (
                HardwareError,
                OSError,
                subprocess.SubprocessError,
                ValueError,
            ) as error:
                errors.append(f"{port}: {error}")
                self._connection_error = str(error)
                logger.error(
                    "ESP32 mpremote reset failed on %s at=%s: %s",
                    port,
                    _timestamp(),
                    error,
                )
                continue
            try:
                connection = serial.Serial(port, self.baudrate, timeout=0)
            except (serial.SerialException, OSError, ValueError) as error:
                errors.append(f"{port}: {error}")
                continue

            self._serial = connection
            self.port = port
            self._connection_error = None
            self._phase = "preparing"
            self._reset_attempts += 1
            self._initialization_deadline = (
                time.monotonic() + INITIALIZATION_TIMEOUT_SECONDS
            )
            self._buffer.clear()
            logger.info(
                "ESP32 mpremote reset completed on %s attempt=%s at=%s",
                port,
                self._reset_attempts,
                _timestamp(),
            )
            self._next_connection_attempt = 0.0
            logger.info(
                "ESP32 coin reader serial port opened on %s; waiting for firmware READY at=%s",
                port,
                _timestamp(),
            )
            self._read_available()
            return

        if not candidates:
            errors.append("No configured or supported USB serial port was found.")
        self._connection_error = "; ".join(errors)
        if self._reset_attempts >= MAX_RESET_ATTEMPTS:
            self._phase = "unavailable"
            self._next_connection_attempt = float("inf")
        elif (
            self._connection_search_deadline
            and time.monotonic() >= self._connection_search_deadline
        ):
            self._phase = "unavailable"
        else:
            self._phase = "connecting"
        logger.warning(
            "ESP32 coin reader unavailable at=%s; retrying in %s seconds: %s",
            _timestamp(),
            RECONNECT_INTERVAL_SECONDS,
            self._connection_error,
        )

    @staticmethod
    def _run_mpremote_reset(port: str) -> None:
        command = ["mpremote", "connect", port, "reset"]
        if getattr(sys, "frozen", False):
            from mpremote.main import main as mpremote_main

            previous_argv = sys.argv
            sys.argv = command
            try:
                result = mpremote_main()
            except SystemExit as error:
                result = error.code
            finally:
                sys.argv = previous_argv
            if result not in (None, 0):
                raise HardwareError(
                    f"mpremote reset returned exit code {result}."
                )
            return

        completed = subprocess.run(
            [sys.executable, "-m", *command],
            capture_output=True,
            check=False,
            text=True,
            timeout=MPREMOTE_TIMEOUT_SECONDS,
        )
        if completed.returncode:
            detail = (completed.stderr or completed.stdout).strip()
            raise HardwareError(
                f"mpremote reset returned exit code {completed.returncode}: "
                f"{detail or 'no details provided'}"
            )

    def _candidate_ports(self) -> list[str]:
        ports = list(list_ports.comports())
        available = {item.device.casefold(): item for item in ports}
        candidates: list[str] = []
        configured = self.configured_port.strip()
        for preferred in (self.port, configured):
            if (
                preferred
                and preferred.casefold() != "auto"
                and (not ports or preferred.casefold() in available)
            ):
                candidates.append(preferred)

        for item in ports:
            if self._is_supported_usb_serial(item):
                candidates.append(item.device)

        if not candidates and configured and configured.casefold() != "auto":
            candidates.append(configured)
        return list(dict.fromkeys(candidates))

    @staticmethod
    def _is_supported_usb_serial(port: object) -> bool:
        vendor_id = getattr(port, "vid", None)
        if vendor_id in _USB_SERIAL_VIDS:
            return True
        descriptors = " ".join(
            str(getattr(port, attribute, "") or "")
            for attribute in ("description", "manufacturer", "hwid")
        ).upper()
        return any(marker in descriptors for marker in _USB_SERIAL_DESCRIPTORS)

    def _read_available(self) -> None:
        connection = self._serial
        if connection is None:
            return
        try:
            available = connection.in_waiting
            if available:
                self._buffer.extend(connection.read(available))
        except (serial.SerialException, OSError, ValueError) as error:
            self._handle_connection_error(error)
            return

        while b"\n" in self._buffer:
            line, _, remainder = self._buffer.partition(b"\n")
            self._buffer = bytearray(remainder)
            try:
                self._process_line(line.decode("utf-8", errors="ignore").strip())
            except HardwareError as error:
                self._handle_connection_error(error)
                return

    def _process_line(self, line: str) -> None:
        if not line:
            return
        if line.casefold() in {"ready", "esp32: ready"}:
            self._ready = True
            self._phase = "ready"
            self._reset_attempts = 0
            self._next_connection_attempt = 0.0
            logger.info(
                "ESP32 coin reader reported READY on %s at=%s",
                self.port,
                _timestamp(),
            )
            return
        if not line.startswith("COIN:"):
            logger.info("ESP32 coin selector: %s", line)
            return

        if not self._ready:
            logger.warning("Ignoring ESP32 coin event before READY confirmation")
            return
        value_text = line.partition(":")[2].strip()
        try:
            value = int(value_text)
        except ValueError as error:
            raise HardwareError(
                f"The ESP32 sent an invalid coin value: {value_text!r}."
            ) from error
        if value <= 0:
            raise HardwareError(f"The ESP32 sent a non-positive coin value: {value}.")
        if not self._active:
            logger.warning("Ignoring ESP32 coin event outside an active payment session")
            return

        denomination = Decimal(value)
        self._amount_received += denomination
        ready = self._amount_received >= self._amount_due
        self._pending_events.append(
            PaymentEvent(
                status="ready" if ready else "collecting",
                amount_received=self._amount_received,
                message="Required amount reached." if ready else "Coin accepted.",
                event_type=PaymentEventType.CASH_INSERTED,
                amount=denomination,
            )
        )

    def _handle_connection_error(self, error: Exception) -> None:
        port = self.port
        was_ready = self._ready
        self._close_serial()
        self._ready = False
        self._buffer.clear()
        self._connection_error = str(error)
        self._next_connection_attempt = time.monotonic() + RECONNECT_INTERVAL_SECONDS
        self._phase = "connecting"
        if was_ready:
            self._reset_attempts = 0
        logger.error(
            "ESP32 coin reader disconnected on %s at=%s; retrying in %s seconds: %s",
            port,
            _timestamp(),
            RECONNECT_INTERVAL_SECONDS,
            error,
        )

    def _handle_initialization_timeout(self) -> None:
        port = self.port
        self._close_serial()
        self._ready = False
        self._buffer.clear()
        if self._reset_attempts >= MAX_RESET_ATTEMPTS:
            self._phase = "unavailable"
            self._next_connection_attempt = float("inf")
        else:
            self._phase = "connecting"
            self._next_connection_attempt = (
                time.monotonic() + RECONNECT_INTERVAL_SECONDS
            )
        logger.error(
            "ESP32 initialization timed out waiting for READY on %s "
            "attempt=%s at=%s",
            port,
            self._reset_attempts,
            _timestamp(),
        )

    def _close_serial(self) -> None:
        connection = self._serial
        self._serial = None
        if connection is None:
            return
        try:
            connection.close()
        except (serial.SerialException, OSError, ValueError):
            logger.exception("Could not close ESP32 coin reader on %s", self.port)

    def _ensure_unlocked(self) -> None:
        if self._locked:
            raise ValueError("Confirmed payment cannot be ejected or aborted.")


def _timestamp() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")
