from decimal import Decimal

from app.modules.payment.hardware.interface import PaymentHardwareInterface
from app.modules.payment.models import PaymentEvent


class PaymentService:
    def __init__(self, hardware: PaymentHardwareInterface) -> None:
        self.hardware = hardware

    @property
    def supports_cash_return(self) -> bool:
        return self.hardware.supports_cash_return

    def start(self, amount_due: Decimal) -> None:
        self.hardware.start_payment(amount_due)

    def eject(self) -> None:
        self.hardware.eject()
        self.hardware.reset_session()

    def abort(self) -> None:
        self.hardware.abort_payment()
        self.hardware.reset_session()

    def confirm(self) -> None:
        self.hardware.confirm_payment()

    def reset(self) -> None:
        self.hardware.reset_session()

    def simulate_cash_insertion(self, denomination: Decimal) -> PaymentEvent:
        return self.hardware.simulate_cash_insertion(denomination)

    def poll_event(self) -> PaymentEvent | None:
        return self.hardware.poll_event()

    def process_event(self, event: PaymentEvent) -> PaymentEvent:
        return event
