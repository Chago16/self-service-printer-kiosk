from app.core.state_machine.states import KioskState
from app.core.transaction.manager import TransactionManager


def test_transaction_starts_in_selection() -> None:
    transactions = TransactionManager()
    transaction = transactions.create()
    assert transaction.state is KioskState.SELECTION


def test_transaction_reset_removes_session() -> None:
    transactions = TransactionManager()
    transactions.create()
    transactions.reset()
    assert transactions.current is None
