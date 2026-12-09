from pathlib import Path

from app.core.transaction.manager import TransactionManager
from app.modules.printing.models import PrintOptions, PrintStatus
from app.modules.printing.service import PrintingService


class PrintingController:
    def __init__(self, transactions: TransactionManager, service: PrintingService) -> None:
        self.transactions = transactions
        self.service = service

    def print_document(
        self,
        document: Path,
        options: PrintOptions | None = None,
    ) -> PrintStatus:
        transaction = self.transactions.require_active()
        status = self.service.submit(document, options)
        transaction.print_status = status.status
        return status
