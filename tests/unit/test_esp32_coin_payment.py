import json
import subprocess
import sys
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import patch

import pytest
import serial

from app.config.settings import KioskSettings
from app.core.errors.exceptions import HardwareError, PrinterIssueError
from app.core.state_machine.states import KioskState
from app.core.transaction.manager import TransactionManager
from app.modules.payment.controller import PaymentController
from app.modules.payment.hardware import esp32_coin
from app.modules.payment.hardware.esp32_coin import (
    PAYMENT_UNAVAILABLE_MESSAGE,
    Esp32CoinPaymentHardware,
)
from app.modules.payment.hardware.factory import create_payment_hardware
from app.modules.payment.models import PaymentEventType
from app.modules.payment.service import PaymentService
from app.ui.web_bridge import KioskBridge


class FakeSerial:
    def __init__(self, respond_ready: bool = True) -> None:
        self.incoming = bytearray(
            b"ESP32: ready\n" if respond_ready else b""
        )
        self.closed = False
        self.disconnected = False
        self.respond_ready = respond_ready

    @property
    def in_waiting(self) -> int:
        if self.disconnected:
            raise serial.SerialException("device disconnected")
        return len(self.incoming)

    def read(self, size: int) -> bytes:
        if self.disconnected:
            raise serial.SerialException("device disconnected")
        data = bytes(self.incoming[:size])
        del self.incoming[:size]
        return data

    def reset_input_buffer(self) -> None:
        self.incoming.clear()

    def close(self) -> None:
        self.closed = True


def _no_serial_ports(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(esp32_coin.list_ports, "comports", list)
    monkeypatch.setattr(
        Esp32CoinPaymentHardware,
        "_run_mpremote_reset",
        staticmethod(lambda port: None),
    )


def test_default_payment_configuration_selects_the_esp32(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("KIOSK_PAYMENT_ADAPTER", raising=False)
    monkeypatch.delenv("KIOSK_COIN_READER_PORT", raising=False)
    monkeypatch.delenv("KIOSK_COIN_READER_BAUDRATE", raising=False)
    settings = KioskSettings(_env_file=None)

    hardware = create_payment_hardware(
        settings.payment_adapter,
        settings.coin_reader_port,
        settings.coin_reader_baudrate,
    )

    assert isinstance(hardware, Esp32CoinPaymentHardware)
    assert hardware.port == "COM3"
    assert hardware.baudrate == 115200


def test_coin_lines_update_payment_from_the_serial_reader(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    hardware = Esp32CoinPaymentHardware("COM7", 115200)

    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        return_value=connection,
    ) as open_serial:
        hardware.start_payment(Decimal("7.00"))

    open_serial.assert_called_once_with("COM7", 115200, timeout=0)
    connection.incoming.extend(b"ESP32: ready\r\nCOIN:2\nCOIN:5\n")

    first = hardware.poll_event()
    second = hardware.poll_event()

    assert first is not None
    assert first.event_type is PaymentEventType.CASH_INSERTED
    assert first.amount == Decimal(2)
    assert first.amount_received == Decimal(2)
    assert first.status == "collecting"
    assert second is not None
    assert second.amount == Decimal(5)
    assert second.amount_received == Decimal(7)
    assert second.status == "ready"
    assert hardware.poll_event() is None

    hardware.confirm_payment()
    assert not connection.closed
    hardware.stop_monitoring()
    assert connection.closed


def test_coin_reader_waits_for_a_complete_line(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    hardware = Esp32CoinPaymentHardware()
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        return_value=connection,
    ):
        hardware.start_payment(Decimal("5.00"))

    connection.incoming.extend(b"COIN:5")
    assert hardware.poll_event() is None

    connection.incoming.extend(b"\r\n")
    event = hardware.poll_event()
    assert event is not None
    assert event.amount == Decimal(5)

    hardware.reset_session()
    assert not connection.closed
    hardware.stop_monitoring()
    assert connection.closed


@pytest.mark.parametrize("cancel_method", ["eject", "cancel"])
def test_nonrefundable_coin_payment_never_claims_cash_return(
    cancel_method: str,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    hardware = Esp32CoinPaymentHardware()
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        return_value=connection,
    ):
        transactions = TransactionManager()
        transaction = transactions.create()
        transactions.transition(KioskState.RETRIEVAL)
        transactions.transition(KioskState.PRICE_PROCESSING)
        transaction.amount_due = Decimal("5.00")
        controller = PaymentController(transactions, PaymentService(hardware))
        controller.start()
        connection.incoming.extend(b"COIN:5\n")
        controller.poll_events()

    cancelled = controller.eject() if cancel_method == "eject" else controller.cancel()

    assert cancelled.returned_amount == Decimal("0.00")
    assert "₱5.00 in accepted coins cannot be refunded" in cancelled.message
    assert transactions.current is None
    assert not connection.closed
    hardware.stop_monitoring()
    assert connection.closed


def test_missing_esp32_does_not_accept_payment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    hardware = Esp32CoinPaymentHardware()
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        side_effect=serial.SerialException("port unavailable"),
    ) as open_serial:
        open_serial.assert_not_called()
        with pytest.raises(HardwareError, match="Payment System Unavailable"):
            hardware.start_payment(Decimal("5.00"))

    open_serial.assert_called_once()


def test_invalid_coin_value_marks_reader_unavailable(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    hardware = Esp32CoinPaymentHardware()
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        return_value=connection,
    ):
        hardware.start_payment(Decimal("5.00"))

    connection.incoming.extend(b"COIN:not-a-number\n")
    with pytest.raises(HardwareError, match="Payment System Unavailable"):
        hardware.poll_event()

    assert not hardware.connected


def test_startup_discovers_connected_usb_serial_port(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    monkeypatch.setattr(
        esp32_coin.list_ports,
        "comports",
        lambda: [
            SimpleNamespace(
                device="COM4",
                vid=0x1A86,
                description="USB-SERIAL CH340",
                manufacturer="WCH.CN",
                hwid="USB VID:PID=1A86:7523",
            )
        ],
    )
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        return_value=connection,
    ) as open_serial:
        hardware = Esp32CoinPaymentHardware("COM3", 115200)
        hardware.start_monitoring()
        hardware.start_monitoring()

    open_serial.assert_called_once_with("COM4", 115200, timeout=0)
    assert hardware.connected
    assert hardware.connection_status["port"] == "COM4"
    hardware.stop_monitoring()
    assert connection.closed


def test_payment_waits_for_firmware_readiness_and_requests_reset(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    hardware = Esp32CoinPaymentHardware("COM7", 115200)

    with patch.object(hardware, "_run_mpremote_reset") as reset, patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial", return_value=connection
    ):
        hardware.start_monitoring()
        reset.assert_called_once_with("COM7")

    assert hardware.connection_status["available"] is True
    assert hardware.connection_status["phase"] == "ready"


def test_coin_reader_stays_unavailable_without_ready_and_stops_resetting(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monotonic = [100.0]
    monkeypatch.setattr(esp32_coin.time, "monotonic", lambda: monotonic[0])
    _no_serial_ports(monkeypatch)
    connections = [FakeSerial(respond_ready=False) for _ in range(3)]
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        side_effect=connections,
    ) as open_serial:
        hardware = Esp32CoinPaymentHardware("COM7", 115200)
        hardware.start_monitoring()
        for _ in range(esp32_coin.MAX_RESET_ATTEMPTS):
            monotonic[0] += esp32_coin.INITIALIZATION_TIMEOUT_SECONDS
            hardware.monitor_connection()
            monotonic[0] += esp32_coin.RECONNECT_INTERVAL_SECONDS
            hardware.monitor_connection()

    assert open_serial.call_count == esp32_coin.MAX_RESET_ATTEMPTS
    assert hardware.connection_status["available"] is False
    assert hardware.connection_status["phase"] == "unavailable"
    with pytest.raises(HardwareError, match="Payment System Unavailable"):
        hardware.start_payment(Decimal("5.00"))


def test_missing_reader_shows_unavailable_then_recovers_on_reconnect(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monotonic = [100.0]
    monkeypatch.setattr(esp32_coin.time, "monotonic", lambda: monotonic[0])
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        side_effect=[
            serial.SerialException("port unavailable"),
            serial.SerialException("port unavailable"),
            connection,
        ],
    ):
        hardware = Esp32CoinPaymentHardware("COM7", 115200)
        hardware.start_monitoring()
        monotonic[0] += esp32_coin.INITIALIZATION_TIMEOUT_SECONDS
        hardware.monitor_connection()
        assert hardware.connection_status["phase"] == "unavailable"

        monotonic[0] += esp32_coin.RECONNECT_INTERVAL_SECONDS
        hardware.monitor_connection()

    assert hardware.connection_status["available"] is True
    hardware.stop_monitoring()


def test_mpremote_reset_uses_the_configured_serial_port() -> None:
    completed = subprocess.CompletedProcess(args=[], returncode=0)
    with patch(
        "app.modules.payment.hardware.esp32_coin.subprocess.run",
        return_value=completed,
    ) as run:
        Esp32CoinPaymentHardware._run_mpremote_reset("COM3")

    assert run.call_args.args[0] == [
        sys.executable,
        "-m",
        "mpremote",
        "connect",
        "COM3",
        "reset",
    ]


def test_frozen_build_invokes_bundled_mpremote_cli(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    received_argv: list[str] = []

    def run_mpremote() -> int:
        received_argv.extend(sys.argv)
        return 0

    with patch("mpremote.main.main", side_effect=run_mpremote):
        Esp32CoinPaymentHardware._run_mpremote_reset("COM7")

    assert received_argv == ["mpremote", "connect", "COM7", "reset"]


def test_reader_reconnects_after_device_disconnect(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    connection = FakeSerial()
    replacement = FakeSerial()
    monotonic = [100.0]
    monkeypatch.setattr(esp32_coin.time, "monotonic", lambda: monotonic[0])
    _no_serial_ports(monkeypatch)
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        side_effect=[connection, replacement],
    ):
        hardware = Esp32CoinPaymentHardware("COM7", 115200)
        hardware.start_monitoring()
        connection.disconnected = True
        hardware.monitor_connection()
        assert not hardware.connected

        monotonic[0] += esp32_coin.RECONNECT_INTERVAL_SECONDS
        hardware.monitor_connection()

    assert hardware.connected
    assert not replacement.closed
    hardware.stop_monitoring()
    assert replacement.closed


def test_reconnect_does_not_duplicate_a_consumed_coin_event(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    connection = FakeSerial()
    replacement = FakeSerial()
    monotonic = [100.0]
    monkeypatch.setattr(esp32_coin.time, "monotonic", lambda: monotonic[0])
    _no_serial_ports(monkeypatch)
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        side_effect=[connection, replacement],
    ):
        hardware = Esp32CoinPaymentHardware("COM7", 115200)
        hardware.start_payment(Decimal("5.00"))
        connection.incoming.extend(b"COIN:5\n")
        event = hardware.poll_event()

        connection.disconnected = True
        with pytest.raises(HardwareError, match="Payment System Unavailable"):
            hardware.poll_event()
        monotonic[0] += esp32_coin.RECONNECT_INTERVAL_SECONDS

        assert hardware.poll_event() is None

    assert event is not None
    assert event.amount == Decimal(5)
    assert hardware._amount_received == Decimal(5)
    hardware.stop_monitoring()


def test_reconnect_discards_unread_coin_data(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    connection = FakeSerial()
    replacement = FakeSerial(respond_ready=False)
    monotonic = [100.0]
    monkeypatch.setattr(esp32_coin.time, "monotonic", lambda: monotonic[0])
    _no_serial_ports(monkeypatch)
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        side_effect=[connection, replacement],
    ):
        hardware = Esp32CoinPaymentHardware("COM7", 115200)
        hardware.start_payment(Decimal("5.00"))
        connection.disconnected = True
        hardware.monitor_connection()
        replacement.incoming.extend(b"COIN:5\nESP32: ready\n")
        monotonic[0] += esp32_coin.RECONNECT_INTERVAL_SECONDS
        hardware.monitor_connection()

        assert hardware.poll_event() is None

    assert hardware._amount_received == Decimal("0.00")
    hardware.stop_monitoring()


def test_confirmation_waits_for_buffered_coin_event(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        return_value=connection,
    ):
        hardware = Esp32CoinPaymentHardware("COM7", 115200)
        hardware.start_payment(Decimal("5.00"))
        connection.incoming.extend(b"COIN:5\n")
        first_event = hardware.poll_event()
        assert first_event is not None
        assert first_event.amount_received == Decimal(5)
        connection.incoming.extend(b"COIN:1\n")

        with pytest.raises(HardwareError, match="Payment status is updating"):
            hardware.confirm_payment()

        event = hardware.poll_event()
        assert event is not None
        assert event.amount_received == Decimal(6)
        hardware.confirm_payment()

    hardware.stop_monitoring()


def test_kiosk_starts_and_stops_coin_reader_with_application(
    tmp_path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    with (
        patch(
            "app.modules.payment.hardware.esp32_coin.serial.Serial",
            return_value=connection,
        ),
        patch("app.ui.web_bridge.BluetoothRetrievalService.start"),
        patch("app.ui.web_bridge.BluetoothRetrievalService.stop"),
    ):
        bridge = KioskBridge(
            KioskSettings(
                temp_directory=tmp_path,
                payment_adapter="esp32",
                coin_reader_port="COM7",
            )
        )

        assert json.loads(bridge.paymentConnectionStatus())["available"] is True
        bridge.stop()

    assert connection.closed


def test_kiosk_blocks_payment_when_coin_reader_is_unavailable(
    tmp_path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    with (
        patch(
            "app.modules.payment.hardware.esp32_coin.serial.Serial",
            side_effect=serial.SerialException("port unavailable"),
        ),
        patch("app.ui.web_bridge.BluetoothRetrievalService.start"),
        patch("app.ui.web_bridge.BluetoothRetrievalService.stop"),
    ):
        bridge = KioskBridge(
            KioskSettings(
                temp_directory=tmp_path,
                payment_adapter="esp32",
                coin_reader_port="COM7",
            )
        )
        transaction = bridge.transactions.create()
        bridge.transactions.transition(KioskState.RETRIEVAL)
        bridge.transactions.transition(KioskState.PRICE_PROCESSING)
        transaction.amount_due = Decimal("5.00")

        result = json.loads(bridge.startPayment())
        assert result["error"] == PAYMENT_UNAVAILABLE_MESSAGE
        assert result["payment_system_available"] is False
        assert transaction.state is KioskState.PRICE_PROCESSING
        bridge.stop()


def test_kiosk_checks_printer_before_accepting_coins(
    tmp_path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    with (
        patch("app.ui.web_bridge.BluetoothRetrievalService.start"),
        patch("app.ui.web_bridge.BluetoothRetrievalService.stop"),
    ):
        bridge = KioskBridge(
            KioskSettings(
                temp_directory=tmp_path,
                payment_adapter="mock",
                printer_adapter="mock",
            )
        )
        transaction = bridge.transactions.create()
        bridge.transactions.transition(KioskState.RETRIEVAL)
        bridge.transactions.transition(KioskState.PRICE_PROCESSING)
        transaction.amount_due = Decimal("5.00")

        with patch.object(
            bridge.printing,
            "check_ready",
            side_effect=PrinterIssueError("paper_out", "Windows status 0x10"),
        ), patch.object(bridge.payment, "start") as start_payment:
            result = json.loads(bridge.startPayment())

        assert result["printer_attention_required"] is True
        assert result["message"] == (
            "The printer is out of paper. Please contact the kiosk attendant."
        )
        assert transaction.state is KioskState.PRICE_PROCESSING
        assert transaction.print_status == "attention_required"
        start_payment.assert_not_called()
        bridge.stop()
