import base64
import subprocess
from pathlib import Path

import pymupdf as fitz
import pytest

from app.core.errors.exceptions import HardwareError
from app.hardware.scanner.interface import ScannerHardwareInterface
from app.hardware.scanner.windows import WindowsWIAScanner
from app.modules.retrieval.scan.service import ScanRetrievalService
from app.modules.retrieval.usb.preview import PDFPreviewSession


class StubScanner(ScannerHardwareInterface):
    def __init__(self, fail: bool = False) -> None:
        self.fail = fail
        self.destination: Path | None = None

    def scan(self, destination: Path) -> Path:
        self.destination = destination
        if self.fail:
            raise HardwareError("Scanner is unavailable.")

        with fitz.open() as document:
            page = document.new_page(width=200, height=300)
            page.get_pixmap().save(destination)
        return destination


def test_scan_document_creates_previewable_pdf_and_cleans_up() -> None:
    scanner = StubScanner()
    scanned_document = ScanRetrievalService(scanner).scan_document()
    temporary_directory = Path(scanned_document.temporary_directory.name)

    preview = PDFPreviewSession(
        scanned_document.pdf_path,
        scanned_document.temporary_directory,
    )
    try:
        assert preview.page_count == 1
        assert base64.b64decode(preview.render_page(0)).startswith(b"\x89PNG\r\n\x1a\n")
    finally:
        preview.close()

    assert scanner.destination is not None
    assert not temporary_directory.exists()


def test_scan_failure_cleans_up_temporary_directory() -> None:
    scanner = StubScanner(fail=True)

    with pytest.raises(HardwareError, match="Scanner is unavailable"):
        ScanRetrievalService(scanner).scan_document()

    assert scanner.destination is not None
    assert not scanner.destination.parent.exists()


def test_windows_scanner_uses_wia_and_reports_failed_scans(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(WindowsWIAScanner, "_find_powershell", staticmethod(lambda: Path("powershell.exe")))
    monkeypatch.setattr(
        "app.hardware.scanner.windows.subprocess.run",
        lambda *args, **kwargs: subprocess.CompletedProcess(args[0], 1, "", "No scanner found."),
    )

    with pytest.raises(HardwareError, match="No scanner found"):
        WindowsWIAScanner().scan(tmp_path / "scan.jpg")
