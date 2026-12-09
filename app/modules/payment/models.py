from dataclasses import dataclass
from decimal import Decimal
from enum import Enum


class PaymentEventType(str, Enum):
    STATUS = "status"
    SESSION_STARTED = "session_started"
    CASH_INSERTED = "cash_inserted"
    EJECTED = "ejected"
    PAYMENT_CONFIRMED = "payment_confirmed"
    SESSION_RESET = "session_reset"


@dataclass(frozen=True)
class PaymentEvent:
    status: str
    amount_received: Decimal = Decimal("0.00")
    message: str = ""
    event_type: PaymentEventType = PaymentEventType.STATUS
    amount: Decimal = Decimal("0.00")
    returned_amount: Decimal = Decimal("0.00")


@dataclass(frozen=True)
class PaymentSnapshot:
    required_amount: Decimal
    amount_inserted: Decimal
    remaining_amount: Decimal
    status: str
    ready_to_confirm: bool
    overpaid: bool
