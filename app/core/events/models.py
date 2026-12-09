from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class KioskEvent:
    name: str
    payload: dict[str, Any] | None = None

