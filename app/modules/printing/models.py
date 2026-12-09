from dataclasses import dataclass


@dataclass(frozen=True)
class PrintStatus:
    status: str
    progress: int = 0
    message: str = ""
