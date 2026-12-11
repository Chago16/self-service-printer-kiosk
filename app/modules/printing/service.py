from pathlib import Path

from app.modules.printing.hardware.interface import PrinterHardwareInterface
from app.modules.printing.models import PrintOptions, PrintStatus


class PrintingService:
    def __init__(self, hardware: PrinterHardwareInterface) -> None:
        self.hardware = hardware

    def check_ready(self) -> None:
        self.hardware.check_ready()

    def submit(
        self,
        document: Path,
        options: PrintOptions | None = None,
    ) -> PrintStatus:
        return self.hardware.submit(document, options)

    def get_status(self, job_token: str) -> PrintStatus:
        return self.hardware.get_status(job_token)
