from pathlib import Path

import pymupdf as fitz
import pytest
from PySide6.QtCore import QRect
from PySide6.QtGui import QPageLayout

from app.core.errors.exceptions import PrinterIssueError
from app.modules.printing.hardware import windows
from app.modules.printing.hardware.windows_spooler import (
    SpoolerJob,
    SpoolerSnapshot,
)
from app.modules.printing.models import PrintOptions


class FakePrinter:
    class PrinterMode:
        HighResolution = "high-resolution"

    class ColorMode:
        Color = "color"
        GrayScale = "grayscale"

    class PrinterState:
        Idle = "idle"
        Error = "error"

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

    def printerState(self) -> str:
        return self.PrinterState.Idle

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
    monkeypatch.setattr(
        windows,
        "read_printer_snapshot",
        lambda printer_name: SpoolerSnapshot(printer_status=0, jobs=()),
    )

    result = windows.WindowsPrinterHardware().submit(
        document_path,
        PrintOptions(page_numbers=(2,), orientation="landscape", color_mode="grayscale"),
    )

    printer = FakePainter.instance.printer
    assert result.status == "submitted"
    assert "Windows print queue" in result.message
    assert printer.name == "Epson"
    assert "Kiosk" in printer.document_name
    assert printer.orientation is QPageLayout.Orientation.Landscape
    assert printer.color_mode == FakePrinter.ColorMode.GrayScale
    assert printer.new_pages == 0
    assert FakePainter.instance.drawn_images == 1


@pytest.mark.parametrize(
    ("printer_status", "issue_code"),
    [
        (windows.PRINTER_STATUS_PAPER_OUT, "paper_out"),
        (windows.PRINTER_STATUS_PAPER_JAM, "paper_jam"),
        (windows.PRINTER_STATUS_OFFLINE, "offline"),
        (windows.PRINTER_STATUS_DOOR_OPEN, "cover_open"),
        (windows.PRINTER_STATUS_NO_TONER, "toner_out"),
        (windows.PRINTER_STATUS_TONER_LOW, "toner_low"),
    ],
)
def test_windows_printer_maps_reported_status_flags(
    printer_status: int,
    issue_code: str,
) -> None:
    assert windows.printer_issue_from_status(printer_status) == issue_code


def test_windows_printer_preflight_raises_for_reported_hardware_issue(
    monkeypatch,
) -> None:
    monkeypatch.setattr(windows, "QPrinterInfo", FakePrinterInfo)
    monkeypatch.setattr(
        windows,
        "read_printer_snapshot",
        lambda printer_name: SpoolerSnapshot(
            printer_status=windows.PRINTER_STATUS_PAPER_JAM,
            jobs=(),
        ),
    )

    with pytest.raises(PrinterIssueError) as error:
        windows.WindowsPrinterHardware().check_ready()

    assert error.value.issue_code == "paper_jam"


def test_windows_print_job_is_complete_only_when_spooler_reports_printed(
    monkeypatch,
) -> None:
    hardware = windows.WindowsPrinterHardware()
    tracked_document = "Kiosk transaction-123 | document.pdf"
    hardware._tracked_jobs["transaction-123"] = windows._TrackedJob(
        printer_name="Epson",
        document_name=tracked_document,
        submitted_at=0,
    )
    monkeypatch.setattr(
        windows,
        "read_printer_snapshot",
        lambda printer_name: SpoolerSnapshot(
            printer_status=0,
            jobs=(SpoolerJob(tracked_document, status=0, pages_printed=1, total_pages=1),),
        ),
    )

    pending = hardware.get_status("transaction-123")

    assert pending.status == "submitted"
    monkeypatch.setattr(
        windows,
        "read_printer_snapshot",
        lambda printer_name: SpoolerSnapshot(
            printer_status=0,
            jobs=(
                SpoolerJob(
                    tracked_document,
                    status=windows.JOB_STATUS_PRINTED,
                    pages_printed=1,
                    total_pages=1,
                ),
            ),
        ),
    )

    completed = hardware.get_status("transaction-123")

    assert completed.status == "completed"


def test_missing_spooler_job_is_not_mistaken_for_print_completion(monkeypatch) -> None:
    hardware = windows.WindowsPrinterHardware()
    hardware._tracked_jobs["transaction-123"] = windows._TrackedJob(
        printer_name="Epson",
        document_name="Kiosk transaction-123 | document.pdf",
        submitted_at=-1,
    )
    monkeypatch.setattr(
        windows,
        "read_printer_snapshot",
        lambda printer_name: SpoolerSnapshot(printer_status=0, jobs=()),
    )

    status = hardware.get_status("transaction-123")

    assert status.status == "attention_required"
    assert status.issue_code == "print_failed"
