from abc import ABC, abstractmethod
from pathlib import Path


class ScannerHardwareInterface(ABC):
    @abstractmethod
    def scan(self, destination: Path) -> Path:
        pass
