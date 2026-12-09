from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class RetrievedDocument:
    path: Path
    name: str
    source: str
