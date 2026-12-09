import tempfile
from dataclasses import dataclass
from pathlib import Path

import pymupdf as fitz

from app.core.errors.exceptions import HardwareError
from app.hardware.scanner.interface import ScannerHardwareInterface


@dataclass
class ScannedDocument:
    pdf_path: Path
    temporary_directory: tempfile.TemporaryDirectory[str]


class ScanRetrievalService:
    def __init__(self, scanner: ScannerHardwareInterface) -> None:
        self.scanner = scanner

    def scan_document(self) -> ScannedDocument:
        temporary_directory = tempfile.TemporaryDirectory(prefix="kiosk-scan-")
        directory = Path(temporary_directory.name)
        image_path = directory / "scan.jpg"
        pdf_path = directory / "scan.pdf"

        try:
            self.scanner.scan(image_path)
            self._create_pdf(image_path, pdf_path)
        except (HardwareError, OSError, RuntimeError, ValueError):
            temporary_directory.cleanup()
            raise

        return ScannedDocument(pdf_path, temporary_directory)

    @staticmethod
    def _create_pdf(image_path: Path, pdf_path: Path) -> None:
        try:
            image = fitz.Pixmap(str(image_path))
            image_width, image_height = image.width, image.height
            image = None

            if image_width <= 0 or image_height <= 0:
                raise ValueError("The scanner returned an empty image.")

            page_width, page_height = (842, 595) if image_width > image_height else (595, 842)
            scale = min(page_width / image_width, page_height / image_height)
            width = image_width * scale
            height = image_height * scale
            image_rect = fitz.Rect(
                (page_width - width) / 2,
                (page_height - height) / 2,
                (page_width + width) / 2,
                (page_height + height) / 2,
            )

            with fitz.open() as document:
                page = document.new_page(width=page_width, height=page_height)
                page.insert_image(image_rect, filename=str(image_path))
                document.save(pdf_path)
        except (fitz.FileDataError, OSError, RuntimeError, ValueError) as error:
            raise HardwareError(f"Could not prepare the scanned document: {error}") from error
