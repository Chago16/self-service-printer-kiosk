class KioskError(Exception):
    """Base exception for kiosk operations."""


class HardwareError(KioskError):
    """Raised when a hardware operation fails."""


class InvalidTransitionError(KioskError):
    """Raised when a transaction moves to an invalid state."""

