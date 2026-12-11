from abc import ABC, abstractmethod
from pathlib import Path

from app.modules.printing.models import PrintOptions, PrintStatus


class PrinterHardwareInterface(ABC):
    @abstractmethod
    def check_ready(self) -> None:
        pass

    @abstractmethod
    def submit(self, document: Path, options: PrintOptions | None = None) -> PrintStatus:
        pass

    @abstractmethod
    def get_status(self, job_token: str) -> PrintStatus:
        pass

    @abstractmethod
    def cancel(self) -> None:
        pass
