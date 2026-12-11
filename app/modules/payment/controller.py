from decimal import Decimal

from app.core.errors.exceptions import HardwareError
from app.core.state_machine.states import KioskState
from app.core.transaction.manager import TransactionManager
from app.modules.payment.models import PaymentEvent, PaymentEventType, PaymentSnapshot
from app.modules.payment.service import PaymentService


class PaymentController:
    def __init__(self, transactions: TransactionManager, service: PaymentService) -> None:
        self.transactions = transactions
        self.service = service

    def start(self) -> PaymentEvent:
        transaction = self.transactions.require_active()
        if transaction.state is not KioskState.PRICE_PROCESSING:
            raise ValueError("A priced document is required before payment can start.")
        if transaction.amount_due <= 0:
            raise ValueError("The required payment amount must be greater than zero.")

        transaction.amount_received = Decimal("0.00")
        transaction.payment_status = "collecting"
        try:
            self.service.start(transaction.amount_due)
        except (HardwareError, ValueError):
            transaction.payment_status = "failed"
            self.service.reset()
            raise

        self.transactions.transition(KioskState.PAYMENT)
        return PaymentEvent(
            status="collecting",
            message="Insert cash or use the physical eject trigger.",
            event_type=PaymentEventType.SESSION_STARTED,
        )

    def handle_event(self, event: PaymentEvent) -> PaymentEvent:
        if event.event_type is PaymentEventType.CASH_INSERTED:
            transaction = self.transactions.require_active()
            if transaction.state is not KioskState.PAYMENT:
                raise ValueError("There is no active payment session.")
            if event.amount <= 0:
                raise ValueError("Inserted cash must have a positive denomination.")

            transaction.amount_received += event.amount
            transaction.payment_status = (
                "ready" if transaction.amount_received >= transaction.amount_due else "collecting"
            )
            return PaymentEvent(
                status=transaction.payment_status,
                amount_received=transaction.amount_received,
                message=event.message,
                event_type=PaymentEventType.CASH_INSERTED,
                amount=event.amount,
            )

        if event.event_type is PaymentEventType.EJECTED:
            return self.eject(hardware_triggered=True)

        transaction = self.transactions.require_active()
        transaction.amount_received = event.amount_received
        transaction.payment_status = event.status
        return self.service.process_event(event)

    def insert_cash(self, denomination: Decimal) -> PaymentEvent:
        transaction = self.transactions.require_active()
        if transaction.state is not KioskState.PAYMENT:
            raise ValueError("There is no active payment session.")
        event = self.service.simulate_cash_insertion(denomination)
        return self.handle_event(event)

    def poll_events(self) -> list[PaymentEvent]:
        events = []
        while (event := self.service.poll_event()) is not None:
            events.append(self.handle_event(event))
        return events

    def eject(self, hardware_triggered: bool = False) -> PaymentEvent:
        transaction = self.transactions.require_active()
        if transaction.state is not KioskState.PAYMENT:
            raise ValueError("There is no active payment session.")

        if not self.service.supports_cash_return:
            accepted_amount = transaction.amount_received
            self.service.abort()
            transaction.amount_received = Decimal("0.00")
            transaction.payment_status = "cancelled"
            self.transactions.transition(KioskState.PRICE_PROCESSING)
            self.transactions.reset()
            return PaymentEvent(
                status="cancelled",
                message=self._cancellation_message(accepted_amount),
                event_type=PaymentEventType.EJECTED,
            )

        returned_amount = transaction.amount_received
        if hardware_triggered:
            self.service.reset()
        else:
            self.service.eject()
        transaction.amount_received = Decimal("0.00")
        transaction.payment_status = "ejected" if returned_amount > 0 else "cancelled"
        self.transactions.transition(KioskState.PRICE_PROCESSING)

        event = PaymentEvent(
            status=transaction.payment_status,
            message=(
                f"Returning ₱{returned_amount:.2f}."
                if returned_amount > 0
                else "Payment cancelled. No cash was inserted."
            ),
            event_type=PaymentEventType.EJECTED,
            returned_amount=returned_amount,
        )
        if returned_amount == 0:
            self.transactions.reset()
        return event

    def cancel(self) -> PaymentEvent:
        transaction = self.transactions.require_active()
        if transaction.state not in {KioskState.PAYMENT, KioskState.PRICE_PROCESSING}:
            raise ValueError("This transaction cannot be cancelled from its current state.")

        accepted_amount = transaction.amount_received
        self.service.abort()
        if transaction.state is KioskState.PAYMENT:
            self.transactions.transition(KioskState.PRICE_PROCESSING)
        transaction.amount_received = Decimal("0.00")
        transaction.payment_status = "cancelled"
        self.transactions.reset()
        returned_amount = (
            accepted_amount if self.service.supports_cash_return else Decimal("0.00")
        )
        return PaymentEvent(
            status="cancelled",
            message=(
                f"Returning ₱{returned_amount:.2f}."
                if returned_amount > 0
                else self._cancellation_message(accepted_amount)
            ),
            event_type=PaymentEventType.SESSION_RESET,
            returned_amount=returned_amount,
        )

    def _cancellation_message(self, accepted_amount: Decimal) -> str:
        if accepted_amount > 0:
            return f"Payment cancelled. ₱{accepted_amount:.2f} in accepted coins cannot be refunded."
        return "Transaction cancelled. No cash was inserted."

    def confirm(self) -> PaymentEvent:
        transaction = self.transactions.require_active()
        if transaction.state is not KioskState.PAYMENT:
            raise ValueError("There is no active payment session.")
        if transaction.amount_received < transaction.amount_due:
            raise ValueError("Insert the required amount before confirming payment.")

        self.service.confirm()
        transaction.payment_status = "confirmed"
        self.transactions.transition(KioskState.PRINTING)
        return PaymentEvent(
            status="confirmed",
            amount_received=transaction.amount_received,
            message="Payment confirmed. It can no longer be returned.",
            event_type=PaymentEventType.PAYMENT_CONFIRMED,
        )

    def snapshot(self) -> PaymentSnapshot:
        transaction = self.transactions.require_active()
        remaining_amount = max(
            Decimal("0.00"),
            transaction.amount_due - transaction.amount_received,
        )
        return PaymentSnapshot(
            required_amount=transaction.amount_due,
            amount_inserted=transaction.amount_received,
            remaining_amount=remaining_amount,
            status=transaction.payment_status,
            ready_to_confirm=transaction.amount_received >= transaction.amount_due,
            overpaid=transaction.amount_received > transaction.amount_due,
        )
