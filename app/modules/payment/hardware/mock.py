from decimal import Decimal

from app.modules.payment.hardware.interface import PaymentHardwareInterface
from app.modules.payment.models import PaymentEvent


class MockPaymentHardware(PaymentHardwareInterface):
    def start_payment(self, amount_due: Decimal) -> None:
        return

    def abort_payment(self) -> None:
        return

    def poll_event(self) -> PaymentEvent | None:
        return None
