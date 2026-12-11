from pathlib import Path

from app.core.transaction.manager import TransactionManager
from app.modules.printing.models import PrintOptions, PrintStatus
from app.modules.printing.service import PrintingService


class PrintingController:
    def __init__(self, transactions: TransactionManager, service: PrintingService) -> None:
        self.transactions = transactions
        self.service = service

    def check_ready(self) -> None:
        self.service.check_ready()

    def print_document(
        self,
        document: Path,
        options: PrintOptions | None = None,
    ) -> PrintStatus:
        transaction = self.transactions.require_active()
        if transaction.print_status != "not_started":
            raise RuntimeError("The print job has already been submitted.")
        status = self.service.submit(document, options)
        transaction.print_status = status.status
        transaction.print_job_token = status.job_token
        return status

    def get_status(self, job_token: str) -> PrintStatus:
        return self.service.get_status(job_token)
