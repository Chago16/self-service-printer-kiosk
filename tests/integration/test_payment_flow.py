from decimal import Decimal
from pathlib import Path

from app.core.state_machine.states import KioskState
from app.core.transaction.manager import TransactionManager
from app.modules.payment.controller import PaymentController
from app.modules.payment.hardware.mock import MockPaymentHardware
from app.modules.payment.models import PaymentEvent, PaymentEventType
from app.modules.payment.service import PaymentService


def create_payment_controller(amount_due: Decimal = Decimal("10.00")) -> tuple[
    TransactionManager,
    PaymentController,
]:
    transactions = TransactionManager()
    transaction = transactions.create()
    transactions.transition(KioskState.RETRIEVAL)
    transactions.transition(KioskState.PRICE_PROCESSING)
    transaction.document_path = Path("document.pdf")
    transaction.amount_due = amount_due
    controller = PaymentController(
        transactions,
        PaymentService(MockPaymentHardware()),
    )
    return transactions, controller


def test_payment_event_updates_transaction() -> None:
    transactions = TransactionManager()
    transactions.create()
    controller = PaymentController(
        transactions,
        PaymentService(MockPaymentHardware()),
    )
    event = PaymentEvent(status="successful", amount_received=Decimal("10.00"))
    result = controller.handle_event(event)
    assert result.status == "successful"
    assert transactions.require_active().amount_received == Decimal("10.00")


def test_payment_threshold_and_exact_confirmation() -> None:
    transactions, controller = create_payment_controller()

    controller.start()
    controller.insert_cash(Decimal("5.00"))
    assert controller.snapshot().ready_to_confirm is False
    assert controller.snapshot().remaining_amount == Decimal("5.00")

    controller.insert_cash(Decimal("5.00"))
    assert controller.snapshot().ready_to_confirm is True
    assert controller.snapshot().overpaid is False

    confirmation = controller.confirm()
    assert confirmation.event_type is PaymentEventType.PAYMENT_CONFIRMED
    assert transactions.require_active().state is KioskState.PRINTING
    assert transactions.require_active().amount_received == Decimal("10.00")


def test_excess_payment_is_reported_and_preserved_on_confirmation() -> None:
    transactions, controller = create_payment_controller()

    controller.start()
    controller.insert_cash(Decimal("20.00"))

    assert controller.snapshot().ready_to_confirm is True
    assert controller.snapshot().overpaid is True
    assert controller.confirm().amount_received == Decimal("20.00")
    assert transactions.require_active().amount_received == Decimal("20.00")


def test_eject_returns_inserted_amount_and_retry_resets_balance() -> None:
    transactions, controller = create_payment_controller()

    controller.start()
    controller.insert_cash(Decimal("5.00"))
    returned = controller.eject()

    assert returned.event_type is PaymentEventType.EJECTED
    assert returned.returned_amount == Decimal("5.00")
    assert transactions.require_active().state is KioskState.PRICE_PROCESSING
    assert transactions.require_active().amount_received == Decimal("0.00")

    controller.start()
    assert transactions.require_active().state is KioskState.PAYMENT
    assert controller.snapshot().amount_inserted == Decimal("0.00")


def test_cancel_after_eject_resets_transaction() -> None:
    transactions, controller = create_payment_controller()

    controller.start()
    controller.insert_cash(Decimal("5.00"))
    controller.eject()
    cancelled = controller.cancel()

    assert cancelled.event_type is PaymentEventType.SESSION_RESET
    assert transactions.current is None


def test_eject_without_cash_cancels_transaction() -> None:
    transactions, controller = create_payment_controller()

    controller.start()
    cancelled = controller.eject()

    assert cancelled.event_type is PaymentEventType.EJECTED
    assert cancelled.returned_amount == Decimal("0.00")
    assert transactions.current is None
