from pathlib import Path

import pymupdf as fitz
from PySide6.QtCore import QRect
from PySide6.QtGui import QPageLayout

from app.modules.printing.hardware import windows
from app.modules.printing.models import PrintOptions


class FakePrinter:
    class PrinterMode:
        HighResolution = "high-resolution"

    class ColorMode:
        Color = "color"
        GrayScale = "grayscale"

    def __init__(self, mode: str) -> None:
        self.mode = mode
        self.new_pages = 0

    def setPrinterName(self, name: str) -> None:
        self.name = name

    def setDocName(self, name: str) -> None:
        self.document_name = name

    def setPageOrientation(self, orientation: QPageLayout.Orientation) -> None:
        self.orientation = orientation

    def setColorMode(self, color_mode: str) -> None:
        self.color_mode = color_mode

    def isValid(self) -> bool:
        return True

    def newPage(self) -> bool:
        self.new_pages += 1
        return True


class FakePrinterInfo:
    @staticmethod
    def availablePrinters() -> list["FakePrinterInfo"]:
        return [FakePrinterInfo()]

    @staticmethod
    def defaultPrinter() -> "FakePrinterInfo":
        return FakePrinterInfo()

    def printerName(self) -> str:
        return "Epson"


class FakePainter:
    instance: "FakePainter | None" = None

    def __init__(self) -> None:
        self.drawn_images = 0
        self.active = False
        FakePainter.instance = self

    def begin(self, printer: FakePrinter) -> bool:
        self.printer = printer
        self.active = True
        return True

    def viewport(self) -> QRect:
        return QRect(0, 0, 600, 800)

    def drawImage(self, target: QRect, image: object) -> None:
        self.drawn_images += 1

    def end(self) -> bool:
        self.active = False
        return True

    def isActive(self) -> bool:
        return self.active


def test_windows_printer_uses_default_queue_and_selected_print_options(
    tmp_path: Path,
    monkeypatch,
) -> None:
    document_path = tmp_path / "document.pdf"
    with fitz.open() as document:
        document.new_page()
        document.new_page()
        document.save(document_path)

    monkeypatch.setattr(windows, "QPrinter", FakePrinter)
    monkeypatch.setattr(windows, "QPrinterInfo", FakePrinterInfo)
    monkeypatch.setattr(windows, "QPainter", FakePainter)

    result = windows.WindowsPrinterHardware().submit(
        document_path,
        PrintOptions(page_numbers=(2,), orientation="landscape", color_mode="grayscale"),
    )

    printer = FakePainter.instance.printer
    assert result.status == "submitted"
    assert "Epson" in result.message
    assert printer.name == "Epson"
    assert printer.orientation is QPageLayout.Orientation.Landscape
    assert printer.color_mode == FakePrinter.ColorMode.GrayScale
    assert printer.new_pages == 0
    assert FakePainter.instance.drawn_images == 1
