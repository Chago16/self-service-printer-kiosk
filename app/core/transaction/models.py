from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path
from uuid import UUID

from app.core.state_machine.states import KioskState


@dataclass
class Transaction:
    session_id: UUID
    state: KioskState = KioskState.SELECTION
    document_path: Path | None = None
    document_name: str | None = None
    amount_due: Decimal = Decimal("0.00")
    amount_received: Decimal = Decimal("0.00")
    payment_status: str = "not_started"
    print_status: str = "not_started"
    artifacts: dict[str, object] = field(default_factory=dict)
