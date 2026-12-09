from pathlib import Path

from app.core.transaction.manager import TransactionManager
from app.modules.printing.controller import PrintingController
from app.modules.printing.hardware.mock import MockPrinterHardware
from app.modules.printing.models import PrintOptions
from app.modules.printing.service import PrintingService


def test_mock_print_reports_completed(tmp_path: Path) -> None:
    document = tmp_path / "document.pdf"
    document.write_bytes(b"%PDF")
    transactions = TransactionManager()
    transactions.create()
    controller = PrintingController(transactions, PrintingService(MockPrinterHardware()))
    status = controller.print_document(document, PrintOptions(page_numbers=(1,)))
    assert status.status == "completed"
