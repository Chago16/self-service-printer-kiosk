class KioskError(Exception):
    """Base exception for kiosk operations."""


class HardwareError(KioskError):
    """Raised when a hardware operation fails."""


class PrinterIssueError(HardwareError):
    def __init__(self, issue_code: str, detail: str) -> None:
        super().__init__(detail)
        self.issue_code = issue_code


class InvalidTransitionError(KioskError):
    """Raised when a transaction moves to an invalid state."""

