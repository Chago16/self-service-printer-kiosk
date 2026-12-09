from app.core.errors.exceptions import InvalidTransitionError
from app.core.state_machine.states import KioskState


ALLOWED_TRANSITIONS: dict[KioskState, set[KioskState]] = {
    KioskState.SELECTION: {KioskState.RETRIEVAL},
    KioskState.RETRIEVAL: {KioskState.SELECTION, KioskState.PRICE_PROCESSING},
    KioskState.PRICE_PROCESSING: {KioskState.RETRIEVAL, KioskState.PAYMENT},
    KioskState.PAYMENT: {KioskState.PRICE_PROCESSING, KioskState.PRINTING},
    KioskState.PRINTING: {KioskState.PAYMENT, KioskState.COMPLETION},
    KioskState.COMPLETION: {KioskState.SELECTION},
}


def require_transition(current: KioskState, target: KioskState) -> None:
    if target not in ALLOWED_TRANSITIONS[current]:
        raise InvalidTransitionError(f"Cannot transition from {current.value} to {target.value}")
