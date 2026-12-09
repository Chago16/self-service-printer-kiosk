from decimal import Decimal

from app.core.transaction.manager import TransactionManager
from app.modules.payment.models import PaymentEvent
from app.modules.payment.service import PaymentService


class PaymentController:
    def __init__(self, transactions: TransactionManager, service: PaymentService) -> None:
        self.transactions = transactions
        self.service = service

    def start(self, amount_due: Decimal) -> None:
        self.transactions.require_active().amount_due = amount_due
        self.service.start(amount_due)

    def handle_event(self, event: PaymentEvent) -> PaymentEvent:
        transaction = self.transactions.require_active()
        transaction.amount_received = event.amount_received
        transaction.payment_status = event.status
        return self.service.process_event(event)
