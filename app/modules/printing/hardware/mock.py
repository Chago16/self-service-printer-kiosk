from pathlib import Path

from app.modules.printing.hardware.interface import PrinterHardwareInterface
from app.modules.printing.models import PrintOptions, PrintStatus


class MockPrinterHardware(PrinterHardwareInterface):
    def check_ready(self) -> None:
        return

    def submit(
        self,
        document: Path,
        options: PrintOptions | None = None,
    ) -> PrintStatus:
        if not document.is_file():
            return PrintStatus(status="failed", issue_code="print_failed")
        return PrintStatus(status="completed", progress=100, message="Mock print completed")

    def get_status(self, job_token: str) -> PrintStatus:
        return PrintStatus(
            status="completed",
            progress=100,
            message="Mock print completed",
            job_token=job_token,
        )

    def cancel(self) -> None:
        return
