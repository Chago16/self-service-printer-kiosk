from abc import ABC, abstractmethod
from pathlib import Path

from app.modules.printing.models import PrintStatus


class PrinterHardwareInterface(ABC):
    @abstractmethod
    def submit(self, document: Path) -> PrintStatus:
        pass

    @abstractmethod
    def cancel(self) -> None:
        pass
