from decimal import Decimal

from app.core.transaction.manager import TransactionManager
from app.modules.payment.controller import PaymentController
from app.modules.payment.hardware.mock import MockPaymentHardware
from app.modules.payment.models import PaymentEvent
from app.modules.payment.service import PaymentService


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
