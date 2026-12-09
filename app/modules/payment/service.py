from decimal import Decimal

from app.modules.payment.hardware.interface import PaymentHardwareInterface
from app.modules.payment.models import PaymentEvent


class PaymentService:
    def __init__(self, hardware: PaymentHardwareInterface) -> None:
        self.hardware = hardware

    def start(self, amount_due: Decimal) -> None:
        self.hardware.start_payment(amount_due)

    def process_event(self, event: PaymentEvent) -> PaymentEvent:
        return event
