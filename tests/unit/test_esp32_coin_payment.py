from decimal import Decimal
from unittest.mock import patch

import pytest
import serial

from app.config.settings import KioskSettings
from app.core.errors.exceptions import HardwareError
from app.core.state_machine.states import KioskState
from app.core.transaction.manager import TransactionManager
from app.modules.payment.controller import PaymentController
from app.modules.payment.hardware.esp32_coin import Esp32CoinPaymentHardware
from app.modules.payment.hardware.factory import create_payment_hardware
from app.modules.payment.models import PaymentEventType
from app.modules.payment.service import PaymentService


class FakeSerial:
    def __init__(self) -> None:
        self.incoming = bytearray()
        self.closed = False

    @property
    def in_waiting(self) -> int:
        return len(self.incoming)

    def read(self, size: int) -> bytes:
        data = bytes(self.incoming[:size])
        del self.incoming[:size]
        return data

    def close(self) -> None:
        self.closed = True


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


def test_coin_lines_update_payment_from_the_serial_reader() -> None:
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
    assert connection.closed


def test_coin_reader_waits_for_a_complete_line() -> None:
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
    assert connection.closed


@pytest.mark.parametrize("cancel_method", ["eject", "cancel"])
def test_nonrefundable_coin_payment_never_claims_cash_return(cancel_method: str) -> None:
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
    assert connection.closed


def test_missing_esp32_does_not_open_until_payment_starts() -> None:
    hardware = Esp32CoinPaymentHardware()
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        side_effect=serial.SerialException("port unavailable"),
    ) as open_serial:
        open_serial.assert_not_called()
        with pytest.raises(HardwareError, match="Could not open the ESP32 coin selector"):
            hardware.start_payment(Decimal("5.00"))

    open_serial.assert_called_once()


def test_invalid_coin_value_is_reported() -> None:
    connection = FakeSerial()
    hardware = Esp32CoinPaymentHardware()
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        return_value=connection,
    ):
        hardware.start_payment(Decimal("5.00"))

    connection.incoming.extend(b"COIN:not-a-number\n")
    with pytest.raises(HardwareError, match="invalid coin value"):
        hardware.poll_event()

    hardware.reset_session()
