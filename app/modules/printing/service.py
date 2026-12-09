from pathlib import Path

from app.modules.printing.hardware.interface import PrinterHardwareInterface
from app.modules.printing.models import PrintStatus


class PrintingService:
    def __init__(self, hardware: PrinterHardwareInterface) -> None:
        self.hardware = hardware

    def submit(self, document: Path) -> PrintStatus:
        return self.hardware.submit(document)
