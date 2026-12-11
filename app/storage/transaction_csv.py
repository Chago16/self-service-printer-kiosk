import csv
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from uuid import UUID


class TransactionCsvLogger:
    COLUMNS = (
        "Transaction ID",
        "Date",
        "Time",
        "Document Name",
        "Total Pages",
        "Print Mode",
        "Total Amount (PHP)",
        "Amount Paid (PHP)",
        "Change (PHP)",
    )

    def __init__(self, path: Path) -> None:
        self.path = path

    def append_transaction(
        self,
        transaction_id: UUID,
        document_name: str,
        total_pages: int,
        print_mode: str,
        total_amount: Decimal,
        amount_paid: Decimal,
        change_returned: Decimal,
    ) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        needs_header = not self.path.exists() or self.path.stat().st_size == 0
        encoding = "utf-8-sig" if needs_header else "utf-8"
        timestamp = datetime.now().astimezone()

        with self.path.open("a", encoding=encoding, newline="") as stream:
            writer = csv.writer(stream)
            if needs_header:
                writer.writerow(self.COLUMNS)
            writer.writerow(
                (
                    str(transaction_id),
                    timestamp.date().isoformat(),
                    timestamp.strftime("%H:%M:%S"),
                    document_name,
                    total_pages,
                    print_mode,
                    f"{total_amount:.2f}",
                    f"{amount_paid:.2f}",
                    f"{change_returned:.2f}",
                )
            )
