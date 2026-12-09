from pathlib import Path

from app.modules.printing.hardware.interface import PrinterHardwareInterface
from app.modules.printing.models import PrintOptions, PrintStatus


class MockPrinterHardware(PrinterHardwareInterface):
    def submit(
        self,
        document: Path,
        options: PrintOptions | None = None,
    ) -> PrintStatus:
        if not document.is_file():
            return PrintStatus(status="failed", message="Document not found")
        return PrintStatus(status="completed", progress=100, message="Mock print completed")

    def cancel(self) -> None:
        return
