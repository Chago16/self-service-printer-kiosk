import pytest

from app.core.errors.exceptions import InvalidTransitionError
from app.core.state_machine.states import KioskState
from app.core.state_machine.transitions import require_transition
from app.core.transaction.manager import TransactionManager


def test_selection_can_reach_retrieval() -> None:
    require_transition(KioskState.SELECTION, KioskState.RETRIEVAL)


def test_invalid_transition_is_rejected() -> None:
    with pytest.raises(InvalidTransitionError):
        require_transition(KioskState.SELECTION, KioskState.PAYMENT)
