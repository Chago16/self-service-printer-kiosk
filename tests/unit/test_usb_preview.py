import base64
from pathlib import Path

import pymupdf as fitz
import pytest

from app.hardware.usb.interface import USBHardwareInterface
from app.modules.retrieval.usb.preview import DocumentPreviewError, USBDocumentPreviewService
from app.modules.retrieval.usb.service import USBRetrievalService


class StubUSBHardware(USBHardwareInterface):
    def __init__(self, devices: list[Path]) -> None:
        self.devices = devices

    def list_devices(self) -> list[Path]:
        return self.devices

    def get_volume_label(self, root: Path) -> str:
        return ""


class StubDocumentPreviewService(USBDocumentPreviewService):
    def _convert_to_pdf(self, source: Path, destination: Path) -> None:
        create_pdf(destination)


def create_pdf(path: Path) -> None:
    document = fitz.open()
    document.new_page().insert_text((72, 72), "Preview test")
    document.save(path)
    document.close()


def test_pdf_preview_renders_a_page(tmp_path: Path) -> None:
    usb_root = tmp_path / "usb"
    usb_root.mkdir()
    pdf_path = usb_root / "preview.pdf"
    create_pdf(pdf_path)
    service = USBDocumentPreviewService(
        USBRetrievalService(StubUSBHardware([usb_root])),
        max_document_bytes=1024 * 1024,
    )

    preview = service.open(pdf_path)
    try:
        rendered_page = base64.b64decode(preview.render_page(0))

        assert preview.page_count == 1
        assert rendered_page.startswith(b"\x89PNG\r\n\x1a\n")
        with pytest.raises(IndexError, match="out of range"):
            preview.render_page(1)
    finally:
        preview.close()


def test_pdf_preview_caches_recently_rendered_pages(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    pdf_path = tmp_path / "preview.pdf"
    create_pdf(pdf_path)
    preview = USBDocumentPreviewService(
        USBRetrievalService(StubUSBHardware([tmp_path])),
        max_document_bytes=1024 * 1024,
    ).open(pdf_path)
    original_get_pixmap = fitz.Page.get_pixmap
    render_count = 0

    def count_render(*args: object, **kwargs: object) -> fitz.Pixmap:
        nonlocal render_count
        render_count += 1
        return original_get_pixmap(*args, **kwargs)

    monkeypatch.setattr(fitz.Page, "get_pixmap", count_render)
    try:
        first_render = preview.render_page(0)
        second_render = preview.render_page(0)

        assert first_render == second_render
        assert render_count == 1
    finally:
        preview.close()

    assert preview._rendered_pages == {}


@pytest.mark.parametrize("extension", [".doc", ".docx"])
def test_word_preview_converts_to_pdf_and_cleans_temporary_files(
    tmp_path: Path,
    extension: str,
) -> None:
    usb_root = tmp_path / "usb"
    usb_root.mkdir()
    word_path = usb_root / f"report{extension}"
    word_path.touch()
    service = StubDocumentPreviewService(
        USBRetrievalService(StubUSBHardware([usb_root])),
        max_document_bytes=1024 * 1024,
    )

    preview = service.open(word_path)
    temporary_path = Path(preview.temporary_directory.name)
    try:
        assert preview.page_count == 1
        assert base64.b64decode(preview.render_page(0)).startswith(b"\x89PNG\r\n\x1a\n")
    finally:
        preview.close()

    assert not temporary_path.exists()


def test_preview_rejects_other_document_formats(tmp_path: Path) -> None:
    usb_root = tmp_path / "usb"
    usb_root.mkdir()
    text_path = usb_root / "notes.txt"
    text_path.touch()
    service = USBDocumentPreviewService(
        USBRetrievalService(StubUSBHardware([usb_root])),
        max_document_bytes=1024 * 1024,
    )

    with pytest.raises(DocumentPreviewError, match="PDF, DOC, and DOCX"):
        service.open(text_path)
