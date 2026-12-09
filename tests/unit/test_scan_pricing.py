import json
import tempfile
from pathlib import Path
from unittest.mock import patch

import pymupdf as fitz

from app.config.settings import KioskSettings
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
        bridge = KioskBridge(KioskSettings(temp_directory=tmp_path))
        scan_results: list[str] = []
        bridge.scanCompleted.connect(scan_results.append)
        bridge._on_scan_completed(ScannedDocument(pdf_path, temporary_directory))

        result = json.loads(scan_results[0])
        summary = result["summary"]
        invalid = json.loads(bridge.renderDocumentPreviewPage("wrong-token", 0))
        rendered = json.loads(bridge.renderDocumentPreviewPage(summary["token"], 0))
        closed = json.loads(bridge.closePricingSummary(summary["token"]))
        bridge.stop()

    assert result["error"] is None
    assert summary["source"] == "scan"
    assert summary["page_count"] == 1
    assert summary["summary"]["grand_total"] == "2.00"
    assert invalid["error"] == "This preview is no longer active."
    assert rendered["error"] is None
    assert rendered["image"]
    assert closed["closed"] is True
    assert not Path(temporary_directory.name).exists()
