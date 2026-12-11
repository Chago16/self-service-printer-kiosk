import json
import tempfile
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

import pymupdf as fitz

from app.config.settings import KioskSettings
from app.modules.printing.models import PrintOptions, PrintStatus
from app.modules.retrieval.scan.service import ScannedDocument
from app.ui.web_bridge import KioskBridge


def test_scanned_document_uses_pricing_summary_and_cleans_up(tmp_path: Path) -> None:
    temporary_directory = tempfile.TemporaryDirectory(dir=tmp_path)
    pdf_path = Path(temporary_directory.name) / "scan.pdf"
    with fitz.open() as document:
        document.new_page().insert_text((72, 72), "Scanned document")
        document.save(pdf_path)

    with (
        patch("app.ui.web_bridge.BluetoothRetrievalService.start"),
        patch("app.ui.web_bridge.BluetoothRetrievalService.stop"),
    ):
        bridge = KioskBridge(
            KioskSettings(temp_directory=tmp_path, payment_adapter="mock")
        )
        scan_results: list[str] = []
        bridge.scanCompleted.connect(scan_results.append)
        bridge._on_scan_completed(ScannedDocument(pdf_path, temporary_directory))

        result = json.loads(scan_results[0])
        summary = result["summary"]
        options = json.loads(
            bridge.updatePricingSummaryOptions(
                summary["token"],
                "current",
                "",
                1,
                "landscape",
                "grayscale",
            )
        )
        selected_pages = bridge._selected_print_pages
        selected_orientation = bridge._print_orientation
        selected_color_mode = bridge._print_color_mode
        transaction = bridge.transactions.require_active()
        original_cost = transaction.original_printing_cost
        rounding_adjustment = transaction.rounding_adjustment
        final_payable = transaction.amount_due
        transaction.document_path = pdf_path
        with patch.object(bridge.payment.service, "start"):
            bridge.payment.start()
        transaction.amount_received = transaction.amount_due
        with patch.object(bridge.payment.service, "confirm"):
            payment = json.loads(bridge.confirmPayment())
        with patch.object(
            bridge.printing,
            "print_document",
            return_value=PrintStatus(
                status="submitted",
                message="Checking printer status.",
                job_token="scan-test-job",
            ),
        ) as print_document:
            submitted = json.loads(bridge.printDocument())
            with patch.object(
                bridge.printing,
                "get_status",
                return_value=PrintStatus(status="completed", message="Printed."),
            ):
                assert submitted["status"] == "submitted"
                print_result = json.loads(bridge.printJobStatus())
        invalid = json.loads(bridge.renderDocumentPreviewPage("wrong-token", 0))
        rendered = json.loads(bridge.renderDocumentPreviewPage(summary["token"], 0))
        closed = json.loads(bridge.closePricingSummary(summary["token"]))
        bridge.stop()

    assert result["error"] is None
    assert summary["source"] == "scan"
    assert summary["page_count"] == 1
    assert summary["summary"]["grand_total"] == "2.00"
    assert options["error"] is None
    assert selected_pages == (1,)
    assert selected_orientation == "landscape"
    assert selected_color_mode == "grayscale"
    assert original_cost == Decimal("2.00")
    assert rounding_adjustment == Decimal("0.00")
    assert final_payable == Decimal("2.00")
    assert payment["selected_pages"] == [1]
    assert payment["color_mode"] == "grayscale"
    assert print_result["completed"] is True
    print_document.assert_called_once_with(
        pdf_path,
        PrintOptions(
            page_numbers=(1,),
            orientation="landscape",
            color_mode="grayscale",
            job_token=str(transaction.session_id),
        ),
    )
    assert invalid["error"] == "This preview is no longer active."
    assert rendered["error"] is None
    assert rendered["image"]
    assert closed["closed"] is True
    assert not Path(temporary_directory.name).exists()
