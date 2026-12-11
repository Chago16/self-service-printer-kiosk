from abc import ABC, abstractmethod
from decimal import Decimal

from app.core.errors.exceptions import HardwareError
from app.modules.payment.models import PaymentEvent


class PaymentHardwareInterface(ABC):
    @property
    def supports_simulation(self) -> bool:
        return False

    @property
    def supports_cash_return(self) -> bool:
        return False

    @abstractmethod
    def start_payment(self, amount_due: Decimal) -> None:
        """Enable the acceptor for a new payment session."""

    @abstractmethod
    def eject(self) -> None:
        """Return uncommitted cash when the physical eject trigger is used."""

    @abstractmethod
    def abort_payment(self) -> None:
        """Abort and return any uncommitted cash."""

    @abstractmethod
    def confirm_payment(self) -> None:
        """Lock the accepted payment so it cannot be returned."""

    @abstractmethod
    def reset_session(self) -> None:
        """Clear device state after cancellation or completion."""

    @abstractmethod
    def poll_event(self) -> PaymentEvent | None:
        """Return one pending cash-insertion or physical-eject event."""

    def simulate_cash_insertion(self, denomination: Decimal) -> PaymentEvent:
        raise HardwareError("Cash insertion simulation is not available for this payment adapter.")
