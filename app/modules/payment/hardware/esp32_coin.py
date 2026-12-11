import logging
from collections import deque
from decimal import Decimal

import serial

from app.core.errors.exceptions import HardwareError
from app.modules.payment.hardware.interface import PaymentHardwareInterface
from app.modules.payment.models import PaymentEvent, PaymentEventType

logger = logging.getLogger(__name__)


class Esp32CoinPaymentHardware(PaymentHardwareInterface):
    def __init__(self, port: str = "COM3", baudrate: int = 115200) -> None:
        self.port = port
        self.baudrate = baudrate
        self._serial: serial.Serial | None = None
        self._amount_due = Decimal("0.00")
        self._amount_received = Decimal("0.00")
        self._active = False
        self._locked = False
        self._buffer = bytearray()
        self._pending_events: deque[PaymentEvent] = deque()

    @property
    def supports_cash_return(self) -> bool:
        return False

    def start_payment(self, amount_due: Decimal) -> None:
        if amount_due <= 0:
            raise ValueError("The required payment amount must be greater than zero.")

        self.reset_session()
        try:
            self._serial = serial.Serial(self.port, self.baudrate, timeout=0)
        except (serial.SerialException, OSError) as error:
            raise HardwareError(
                f"Could not open the ESP32 coin selector on {self.port} "
                f"at {self.baudrate} baud. Check the connection and port setting."
            ) from error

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
        if self._amount_received < self._amount_due:
            raise ValueError("The required amount has not been inserted.")

        self._close_serial()
        self._locked = True
        self._active = False

    def reset_session(self) -> None:
        self._active = False
        self._locked = False
        self._amount_due = Decimal("0.00")
        self._amount_received = Decimal("0.00")
        self._buffer.clear()
        self._pending_events.clear()
        self._close_serial()

    def poll_event(self) -> PaymentEvent | None:
        if self._pending_events:
            return self._pending_events.popleft()
        if not self._active or self._serial is None:
            return None

        try:
            available = self._serial.in_waiting
            if available:
                self._buffer.extend(self._serial.read(available))
        except (serial.SerialException, OSError) as error:
            raise HardwareError(f"Could not read from the ESP32 coin selector on {self.port}.") from error

        while b"\n" in self._buffer:
            line, _, remainder = self._buffer.partition(b"\n")
            self._buffer = bytearray(remainder)
            self._process_line(line.decode("utf-8", errors="ignore").strip())

        if self._pending_events:
            return self._pending_events.popleft()
        return None

    def _process_line(self, line: str) -> None:
        if not line:
            return
        if not line.startswith("COIN:"):
            logger.info("ESP32 coin selector: %s", line)
            return

        value_text = line.partition(":")[2].strip()
        try:
            value = int(value_text)
        except ValueError as error:
            raise HardwareError(f"The ESP32 sent an invalid coin value: {value_text!r}.") from error
        if value <= 0:
            raise HardwareError(f"The ESP32 sent a non-positive coin value: {value}.")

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

    def _close_serial(self) -> None:
        connection = self._serial
        self._serial = None
        if connection is None:
            return
        try:
            connection.close()
        except (serial.SerialException, OSError) as error:
            raise HardwareError(f"Could not close the ESP32 coin selector on {self.port}.") from error

    def _ensure_unlocked(self) -> None:
        if self._locked:
            raise ValueError("Confirmed payment cannot be ejected or aborted.")
