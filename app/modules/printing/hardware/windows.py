from pathlib import Path

import pymupdf as fitz
from PySide6.QtCore import QRect, Qt
from PySide6.QtGui import QImage, QPageLayout, QPainter
from PySide6.QtPrintSupport import QPrinter, QPrinterInfo

from app.core.errors.exceptions import HardwareError
from app.modules.printing.hardware.interface import PrinterHardwareInterface
from app.modules.printing.models import PrintOptions, PrintStatus


class WindowsPrinterHardware(PrinterHardwareInterface):
    def __init__(self, printer_name: str | None = None) -> None:
        self.printer_name = printer_name

    def submit(
        self,
        document: Path,
        options: PrintOptions | None = None,
    ) -> PrintStatus:
        if not document.is_file():
            return PrintStatus(status="failed", message="Document not found")

        print_options = options or PrintOptions()
        if print_options.orientation not in {"portrait", "landscape"}:
            raise HardwareError("The print layout must be Portrait or Landscape.")
        if print_options.color_mode not in {"color", "grayscale"}:
            raise HardwareError("The print color mode must be Color or Grayscale.")

        try:
            pdf = fitz.open(document)
        except (OSError, RuntimeError) as error:
            raise HardwareError(f"Unable to open the document for printing: {error}") from error

        with pdf:
            if pdf.needs_pass:
                raise HardwareError("Password-protected documents cannot be printed.")
            if pdf.page_count < 1:
                raise HardwareError("The document has no pages to print.")

            page_numbers = print_options.page_numbers or tuple(range(1, pdf.page_count + 1))
            if len(set(page_numbers)) != len(page_numbers) or any(
                page < 1 or page > pdf.page_count for page in page_numbers
            ):
                raise HardwareError("The selected print pages are outside this document.")

            target_printer = self._target_printer_name()
            printer = QPrinter(QPrinter.PrinterMode.HighResolution)
            printer.setPrinterName(target_printer)
            printer.setDocName(document.name)
            printer.setPageOrientation(
                QPageLayout.Orientation.Landscape
                if print_options.orientation == "landscape"
                else QPageLayout.Orientation.Portrait
            )
            printer.setColorMode(
                QPrinter.ColorMode.GrayScale
                if print_options.color_mode == "grayscale"
                else QPrinter.ColorMode.Color
            )
            if not printer.isValid():
                raise HardwareError(f"The printer is unavailable: {target_printer}")

            painter = QPainter()
            if not painter.begin(printer):
                raise HardwareError(f"Unable to start a print job on {target_printer}.")

            try:
                for index, page_number in enumerate(page_numbers):
                    if index and not printer.newPage():
                        raise HardwareError("The printer could not start the next page.")
                    page = pdf.load_page(page_number - 1)
                    pixmap = page.get_pixmap(dpi=300, colorspace=fitz.csRGB, alpha=False)
                    image = QImage(
                        pixmap.samples,
                        pixmap.width,
                        pixmap.height,
                        pixmap.stride,
                        QImage.Format.Format_RGB888,
                    ).copy()
                    viewport = painter.viewport()
                    size = image.size().scaled(
                        viewport.size(),
                        Qt.AspectRatioMode.KeepAspectRatio,
                    )
                    target = QRect(
                        viewport.x() + (viewport.width() - size.width()) // 2,
                        viewport.y() + (viewport.height() - size.height()) // 2,
                        size.width(),
                        size.height(),
                    )
                    painter.drawImage(target, image)
                if not painter.end():
                    raise HardwareError(f"The print job could not be sent to {target_printer}.")
            finally:
                if painter.isActive():
                    painter.end()

        return PrintStatus(
            status="submitted",
            progress=100,
            message=f"Print job sent to {target_printer}.",
        )

    def _target_printer_name(self) -> str:
        available = {info.printerName() for info in QPrinterInfo.availablePrinters()}
        if self.printer_name:
            if self.printer_name not in available:
                raise HardwareError(f"The configured printer is unavailable: {self.printer_name}")
            return self.printer_name

        default_printer = QPrinterInfo.defaultPrinter().printerName()
        if not default_printer or default_printer not in available:
            raise HardwareError("No default Windows printer is available.")
        return default_printer

    def cancel(self) -> None:
        return
