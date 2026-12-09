from abc import ABC, abstractmethod
from decimal import Decimal

from app.modules.payment.models import PaymentEvent


class PaymentHardwareInterface(ABC):
    @abstractmethod
    def start_payment(self, amount_due: Decimal) -> None:
        pass

    @abstractmethod
    def abort_payment(self) -> None:
        pass

    @abstractmethod
    def poll_event(self) -> PaymentEvent | None:
        pass
