import json
import tempfile
from pathlib import Path
from unittest.mock import patch

import pymupdf as fitz

from app.config.settings import KioskSettings
from app.modules.retrieval.usb.preview import PDFPreviewSession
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
        bridge._preview_session = PDFPreviewSession(pdf_path, temporary_directory)
        bridge._preview_token = "scan-token"
        bridge._preview_source = "scan"

        invalid = json.loads(bridge.openScannedPricingSummary("wrong-token"))
        result = json.loads(bridge.openScannedPricingSummary("scan-token"))
        rendered = json.loads(bridge.renderDocumentPreviewPage("scan-token", 0))
        closed = json.loads(bridge.closePricingSummary("scan-token"))
        bridge.stop()

    assert invalid["error"] == "The scanned document is no longer available."
    assert result["source"] == "scan"
    assert result["page_count"] == 1
    assert result["summary"]["grand_total"] == "2.00"
    assert rendered["error"] is None
    assert rendered["image"]
    assert closed["closed"] is True
    assert not Path(temporary_directory.name).exists()
