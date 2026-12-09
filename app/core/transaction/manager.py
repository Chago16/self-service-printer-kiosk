from uuid import uuid4

from app.core.state_machine.states import KioskState
from app.core.state_machine.transitions import require_transition
from app.core.transaction.models import Transaction


class TransactionManager:
    def __init__(self) -> None:
        self.current: Transaction | None = None

    def create(self) -> Transaction:
        self.current = Transaction(session_id=uuid4())
        return self.current

    def require_active(self) -> Transaction:
        if self.current is None:
            raise RuntimeError("No active transaction")
        return self.current

    def transition(self, target: KioskState) -> None:
        transaction = self.require_active()
        require_transition(transaction.state, target)
        transaction.state = target

    def reset(self) -> None:
        self.current = None
