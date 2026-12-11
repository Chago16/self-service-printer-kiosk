from decimal import Decimal

from app.modules.payment.hardware.interface import PaymentHardwareInterface
from app.modules.payment.models import PaymentEvent, PaymentEventType

_SUPPORTED_DENOMINATIONS = frozenset(
    Decimal(value) for value in ("1", "5", "10", "20", "50", "100", "200", "500", "1000")
)


class MockPaymentHardware(PaymentHardwareInterface):
    def __init__(self) -> None:
        self._amount_due = Decimal("0.00")
        self._amount_received = Decimal("0.00")
        self._active = False
        self._locked = False

    @property
    def supports_cash_return(self) -> bool:
        return True

    def start_payment(self, amount_due: Decimal) -> None:
        if amount_due <= 0:
            raise ValueError("The required payment amount must be greater than zero.")
        self.reset_session()
        self._amount_due = amount_due
        self._active = True

    def abort_payment(self) -> None:
        self._ensure_unlocked()
        self._active = False

    def eject(self) -> None:
        self._ensure_unlocked()
        self._active = False

    def confirm_payment(self) -> None:
        if not self._active:
            raise ValueError("There is no active payment session.")
        if self._amount_received < self._amount_due:
            raise ValueError("The required amount has not been inserted.")
        self._locked = True
        self._active = False

    def reset_session(self) -> None:
        self._amount_due = Decimal("0.00")
        self._amount_received = Decimal("0.00")
        self._active = False
        self._locked = False

    def poll_event(self) -> PaymentEvent | None:
        return None

    def simulate_cash_insertion(self, denomination: Decimal) -> PaymentEvent:
        if not self._active or self._locked:
            raise ValueError("There is no active payment session.")
        if denomination not in _SUPPORTED_DENOMINATIONS:
            raise ValueError("Choose a supported peso denomination.")

        self._amount_received += denomination
        ready = self._amount_received >= self._amount_due
        return PaymentEvent(
            status="ready" if ready else "collecting",
            amount_received=self._amount_received,
            message="Required amount reached." if ready else "Cash accepted.",
            event_type=PaymentEventType.CASH_INSERTED,
            amount=denomination,
        )

    def _ensure_unlocked(self) -> None:
        if self._locked:
            raise ValueError("Confirmed payment cannot be ejected or aborted.")
