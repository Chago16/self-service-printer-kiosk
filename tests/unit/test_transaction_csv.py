import csv
from datetime import date, time
from decimal import Decimal
from pathlib import Path
from uuid import uuid4

from app.storage.transaction_csv import TransactionCsvLogger


def test_transaction_csv_appends_excel_compatible_rows_without_overwriting(
    tmp_path: Path,
) -> None:
    csv_path = tmp_path / "transactions" / "transactions.csv"
    first_id = uuid4()
    second_id = uuid4()

    TransactionCsvLogger(csv_path).append_transaction(
        transaction_id=first_id,
        document_name='receipt, "final".pdf',
        total_pages=2,
        print_mode="Grayscale",
        total_amount=Decimal("10.50"),
        amount_paid=Decimal("15.00"),
        change_returned=Decimal("0.00"),
    )
    TransactionCsvLogger(csv_path).append_transaction(
        transaction_id=second_id,
        document_name="second.pdf",
        total_pages=1,
        print_mode="Colored",
        total_amount=Decimal("5.00"),
        amount_paid=Decimal("5.00"),
        change_returned=Decimal("0.00"),
    )

    contents = csv_path.read_bytes()
    assert contents.startswith(b"\xef\xbb\xbf")
    assert contents.count(b"\xef\xbb\xbf") == 1
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))

    assert len(rows) == 2
    assert rows[0]["Transaction ID"] == str(first_id)
    assert date.fromisoformat(rows[0]["Date"]).isoformat() == rows[0]["Date"]
    assert time.fromisoformat(rows[0]["Time"]).isoformat() == rows[0]["Time"]
    assert rows[0]["Document Name"] == 'receipt, "final".pdf'
    assert rows[0]["Print Mode"] == "Grayscale"
    assert rows[0]["Total Amount (PHP)"] == "10.50"
    assert rows[0]["Amount Paid (PHP)"] == "15.00"
    assert rows[0]["Change (PHP)"] == "0.00"
    assert rows[1]["Transaction ID"] == str(second_id)
    assert rows[1]["Document Name"] == "second.pdf"
    assert rows[1]["Change (PHP)"] == "0.00"
