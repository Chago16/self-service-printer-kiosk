from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class PaymentEvent:
    status: str
    amount_received: Decimal = Decimal("0.00")
    message: str = ""
