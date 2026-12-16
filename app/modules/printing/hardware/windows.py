
import ctypes
import time
from ctypes import wintypes
from dataclasses import dataclass
from pathlib import Path
from uuid import uuid4

import pymupdf as fitz
from PySide6.QtCore import QRect, Qt
from PySide6.QtGui import QImage, QPageLayout, QPainter
from PySide6.QtPrintSupport import QPrinter, QPrinterInfo

from app.core.errors.exceptions import HardwareError, PrinterIssueError
from app.modules.printing.hardware.interface import PrinterHardwareInterface
from app.modules.printing.hardware.windows_spooler import read_printer_snapshot
from app.modules.printing.models import PrintOptions, PrintStatus


PRINTER_STATUS_PAPER_JAM = 0x00000008
PRINTER_STATUS_PAPER_OUT = 0x00000010
PRINTER_STATUS_PAUSED = 0x00000001
PRINTER_STATUS_MANUAL_FEED = 0x00000020
PRINTER_STATUS_PAPER_PROBLEM = 0x00000040
PRINTER_STATUS_OFFLINE = 0x00000080
PRINTER_STATUS_ERROR = 0x00000002
PRINTER_STATUS_OUTPUT_BIN_FULL = 0x00000800
PRINTER_STATUS_NOT_AVAILABLE = 0x00001000
PRINTER_STATUS_TONER_LOW = 0x00020000
PRINTER_STATUS_NO_TONER = 0x00040000
PRINTER_STATUS_USER_INTERVENTION = 0x00100000
PRINTER_STATUS_OUT_OF_MEMORY = 0x00200000
PRINTER_STATUS_DOOR_OPEN = 0x00400000
PRINTER_STATUS_SERVER_UNKNOWN = 0x00800000

JOB_STATUS_ERROR = 0x00000002
JOB_STATUS_PAUSED = 0x00000001
JOB_STATUS_OFFLINE = 0x00000020
JOB_STATUS_PAPEROUT = 0x00000040
JOB_STATUS_PRINTED = 0x00000080
JOB_STATUS_DELETED = 0x00000100
JOB_STATUS_BLOCKED_DEVQ = 0x00000200
JOB_STATUS_USER_INTERVENTION = 0x00000400

JOB_MONITOR_TIMEOUT_SECONDS = 180
JOB_APPEAR_TIMEOUT_SECONDS = 20
JOB_DISAPPEAR_TIMEOUT_SECONDS = 5


@dataclass
class _TrackedJob:
    printer_name: str
    document_name: str
    submitted_at: float
    last_seen_at: float | None = None


def printer_issue_from_status(status: int) -> str | None:
    checks = (
        (PRINTER_STATUS_PAPER_JAM, "paper_jam"),
        (PRINTER_STATUS_PAPER_OUT, "paper_out"),
        (PRINTER_STATUS_DOOR_OPEN, "cover_open"),
        (
            PRINTER_STATUS_OFFLINE | PRINTER_STATUS_NOT_AVAILABLE,
            "offline",
        ),
        (PRINTER_STATUS_SERVER_UNKNOWN, "not_responding"),
        (PRINTER_STATUS_NO_TONER, "toner_out"),
        (PRINTER_STATUS_TONER_LOW, "toner_low"),
        (
            PRINTER_STATUS_PAPER_PROBLEM
            | PRINTER_STATUS_OUTPUT_BIN_FULL
            | PRINTER_STATUS_PAUSED
            | PRINTER_STATUS_MANUAL_FEED
            | PRINTER_STATUS_USER_INTERVENTION
            | PRINTER_STATUS_OUT_OF_MEMORY
            | PRINTER_STATUS_ERROR,
            "general",
        ),
    )

    for flags, issue_code in checks:
        if status & flags:
            return issue_code

    return None


def job_issue_from_status(status: int) -> str | None:
    checks = (
        (JOB_STATUS_PAPEROUT, "paper_out"),
        (JOB_STATUS_OFFLINE, "offline"),
        (
            JOB_STATUS_PAUSED
            | JOB_STATUS_BLOCKED_DEVQ
            | JOB_STATUS_USER_INTERVENTION
            | JOB_STATUS_ERROR,
            "general",
        ),
        (JOB_STATUS_DELETED, "print_failed"),
    )

    for flags, issue_code in checks:
        if status & flags:
            return issue_code

    return None


class WindowsPrinterHardware(PrinterHardwareInterface):

    def __init__(self, printer_name: str | None = None) -> None:
        self.printer_name = printer_name
        self._tracked_jobs: dict[str, _TrackedJob] = {}

    def check_ready(self) -> None:
        self._raise_for_printer_status(self._target_printer_name())

    def submit(
        self,
        document: Path,
        options: PrintOptions | None = None,
    ) -> PrintStatus:

        if not document.is_file():
            return PrintStatus(
                status="failed",
                message="Document not found.",
            )

        print_options = options or PrintOptions()

        if print_options.orientation not in {"portrait", "landscape"}:
            raise HardwareError(
                "The print layout must be Portrait or Landscape."
            )

        if print_options.color_mode not in {"color", "grayscale"}:
            raise HardwareError(
                "The print color mode must be Color or Grayscale."
            )

        try:
            pdf = fitz.open(document)
        except (OSError, RuntimeError) as error:
            raise HardwareError(
                f"Unable to open the document for printing: {error}"
            ) from error

        with pdf:
            if pdf.needs_pass:
                raise HardwareError(
                    "Password-protected documents cannot be printed."
                )

            if pdf.page_count < 1:
                raise HardwareError("The document has no pages to print.")

            page_numbers = (
                print_options.page_numbers
                or tuple(range(1, pdf.page_count + 1))
            )

            if len(set(page_numbers)) != len(page_numbers) or any(
                page < 1 or page > pdf.page_count
                for page in page_numbers
            ):
                raise HardwareError(
                    "The selected print pages are outside this document."
                )

            target_printer = self._target_printer_name()
            self._raise_for_printer_status(target_printer)

            job_token = print_options.job_token or uuid4().hex
            tracked_document_name = (
                f"Kiosk {job_token} | {document.name}"
            )

            printer = QPrinter(
                QPrinter.PrinterMode.HighResolution
            )
            printer.setPrinterName(target_printer)
            printer.setDocName(tracked_document_name)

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
                raise PrinterIssueError(
                    "offline",
                    f"The Windows print queue for {target_printer} is unavailable.",
                )

            painter = QPainter()

            try:
                painter_started = painter.begin(printer)

            except (OSError, RuntimeError, ValueError) as error:
                raise PrinterIssueError(
                    "print_failed",
                    f"Unable to start a print job on {target_printer}: {error}",
                ) from error

            if not painter_started:
                raise PrinterIssueError(
                    "print_failed",
                    f"Unable to start a print job on {target_printer}.",
                )

            self._tracked_jobs[job_token] = _TrackedJob(
                printer_name=target_printer,
                document_name=tracked_document_name,
                submitted_at=time.monotonic(),
            )

            try:
                for index, page_number in enumerate(page_numbers):

                    if index and not printer.newPage():
                        raise PrinterIssueError(
                            "print_failed",
                            "The printer could not start the next page.",
                        )

                    page = pdf.load_page(page_number - 1)

                    pixmap = page.get_pixmap(
                        dpi=300,
                        colorspace=fitz.csRGB,
                        alpha=False,
                    )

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
                        viewport.x()
                        + (viewport.width() - size.width()) // 2,
                        viewport.y()
                        + (viewport.height() - size.height()) // 2,
                        size.width(),
                        size.height(),
                    )

                    painter.drawImage(target, image)

                if not painter.end():
                    raise PrinterIssueError(
                        "print_failed",
                        f"The print job could not be sent to {target_printer}.",
                    )

                # Do not treat a temporary Qt printer state as proof
                # that a successfully submitted spooler job failed.

            except PrinterIssueError:
                self._tracked_jobs.pop(job_token, None)
                raise

            except (OSError, RuntimeError, TypeError, ValueError) as error:
                self._tracked_jobs.pop(job_token, None)
                raise PrinterIssueError(
                    "print_failed",
                    f"The print job failed on {target_printer}: {error}",
                ) from error

            finally:
                if painter.isActive():
                    painter.end()

        return self.get_status(job_token)

    def get_status(self, job_token: str) -> PrintStatus:

        tracked_job = self._tracked_jobs.get(job_token)

        if tracked_job is None:
            return PrintStatus(
                status="attention_required",
                issue_code="not_responding",
                message="The print job is no longer being tracked.",
                job_token=job_token,
            )

        try:
            snapshot = read_printer_snapshot(
                tracked_job.printer_name
            )

        except OSError as error:
            raise PrinterIssueError(
                _spooler_error_code(error),
                f"Could not read the Windows print queue: {error}",
            ) from error

        now = time.monotonic()

        job = next(
            (
                item
                for item in snapshot.jobs
                if item.document_name
                and job_token in item.document_name
            ),
            None,
        )

        if job is not None:
            tracked_job.last_seen_at = now

            if job.status & JOB_STATUS_PRINTED:
                self._tracked_jobs.pop(job_token, None)

                return PrintStatus(
                    status="completed",
                    progress=100,
                    message="The printer reported the job as printed.",
                    job_token=job_token,
                )

            issue_code = job_issue_from_status(job.status)

            if issue_code:
                return PrintStatus(
                    status="attention_required",
                    progress=_job_progress(
                        job.pages_printed,
                        job.total_pages,
                    ),
                    issue_code=issue_code,
                    message="Windows reported a problem with the print job.",
                    job_token=job_token,
                )

            issue_code = printer_issue_from_status(
                snapshot.printer_status
            )

            if issue_code:
                return PrintStatus(
                    status="attention_required",
                    progress=_job_progress(
                        job.pages_printed,
                        job.total_pages,
                    ),
                    issue_code=issue_code,
                    message="The printer requires attention.",
                    job_token=job_token,
                )

            return PrintStatus(
                status="submitted",
                progress=_job_progress(
                    job.pages_printed,
                    job.total_pages,
                ),
                message="The printer is processing your document.",
                job_token=job_token,
            )

        issue_code = printer_issue_from_status(
            snapshot.printer_status
        )

        if issue_code:
            return PrintStatus(
                status="attention_required",
                issue_code=issue_code,
                message="The printer requires attention.",
                job_token=job_token,
            )

        # The Windows active queue does not prove whether a missing
        # job printed successfully or was removed/cancelled.
        # Avoid falsely reporting completion.

        if tracked_job.last_seen_at is not None:
            missing_duration = now - tracked_job.last_seen_at

            if missing_duration >= JOB_DISAPPEAR_TIMEOUT_SECONDS:
                self._tracked_jobs.pop(job_token, None)

                return PrintStatus(
                    status="attention_required",
                    issue_code="not_responding",
                    message=(
                        "The print job disappeared from the Windows queue. "
                        "Its completion could not be verified."
                    ),
                    job_token=job_token,
                )

            return PrintStatus(
                status="submitted",
                progress=99,
                message="Waiting for Windows to update the print job status.",
                job_token=job_token,
            )

        elapsed = now - tracked_job.submitted_at

        if elapsed >= JOB_APPEAR_TIMEOUT_SECONDS:
            self._tracked_jobs.pop(job_token, None)

            return PrintStatus(
                status="attention_required",
                issue_code="not_responding",
                message=(
                    "The print job was submitted but could not be "
                    "located in the Windows print queue."
                ),
                job_token=job_token,
            )

        return PrintStatus(
            status="submitted",
            progress=0,
            message="Waiting for Windows to register the print job.",
            job_token=job_token,
        )

    def cancel(self) -> None:
        """
        Cancel tracked jobs belonging to this kiosk.

        Uses the Windows spooler API and matches the kiosk's
        unique document name before cancelling a job.
        """

        for job_token, tracked_job in list(
            self._tracked_jobs.items()
        ):
            try:
                _cancel_windows_spooler_job(
                    tracked_job.printer_name,
                    tracked_job.document_name,
                )

            except OSError as error:
                raise PrinterIssueError(
                    _spooler_error_code(error),
                    f"Unable to cancel the print job: {error}",
                ) from error

            finally:
                self._tracked_jobs.pop(job_token, None)

    def _target_printer_name(self) -> str:
        available = {
            info.printerName()
            for info in QPrinterInfo.availablePrinters()
        }

        if self.printer_name:
            if self.printer_name not in available:
                raise PrinterIssueError(
                    "offline",
                    f"The configured printer is unavailable: {self.printer_name}",
                )

            return self.printer_name

        default_printer = (
            QPrinterInfo.defaultPrinter().printerName()
        )

        if not default_printer or default_printer not in available:
            raise PrinterIssueError(
                "offline",
                "No default Windows printer is available.",
            )

        return default_printer

    @staticmethod
    def _raise_for_printer_status(printer_name: str) -> None:
        try:
            snapshot = read_printer_snapshot(printer_name)

        except OSError as error:
            raise PrinterIssueError(
                _spooler_error_code(error),
                f"Could not read Windows printer status: {error}",
            ) from error

        issue_code = printer_issue_from_status(
            snapshot.printer_status
        )

        if issue_code:
            raise PrinterIssueError(
                issue_code,
                f"Windows printer status is 0x{snapshot.printer_status:08x}.",
            )


class _JOB_INFO_1W(ctypes.Structure):
    _fields_ = [
        ("JobId", wintypes.DWORD),
        ("pPrinterName", wintypes.LPWSTR),
        ("pMachineName", wintypes.LPWSTR),
        ("pUserName", wintypes.LPWSTR),
        ("pDocument", wintypes.LPWSTR),
        ("pDatatype", wintypes.LPWSTR),
        ("pStatus", wintypes.LPWSTR),
        ("Status", wintypes.DWORD),
        ("Priority", wintypes.DWORD),
        ("Position", wintypes.DWORD),
        ("TotalPages", wintypes.DWORD),
        ("PagesPrinted", wintypes.DWORD),
        ("Submitted", wintypes.BYTE * 16),
    ]


def _cancel_windows_spooler_job(
    printer_name: str,
    document_name: str,
) -> None:
    winspool = ctypes.WinDLL("winspool.drv", use_last_error=True)

    handle = wintypes.HANDLE()

    open_printer = winspool.OpenPrinterW
    open_printer.argtypes = [
        wintypes.LPWSTR,
        ctypes.POINTER(wintypes.HANDLE),
        wintypes.LPVOID,
    ]
    open_printer.restype = wintypes.BOOL

    if not open_printer(printer_name, ctypes.byref(handle), None):
        raise ctypes.WinError(ctypes.get_last_error())

    try:
        needed = wintypes.DWORD()
        returned = wintypes.DWORD()

        enum_jobs = winspool.EnumJobsW
        enum_jobs.argtypes = [
            wintypes.HANDLE,
            wintypes.DWORD,
            wintypes.DWORD,
            wintypes.DWORD,
            wintypes.LPBYTE,
            wintypes.DWORD,
            ctypes.POINTER(wintypes.DWORD),
            ctypes.POINTER(wintypes.DWORD),
        ]
        enum_jobs.restype = wintypes.BOOL

        enum_jobs(
            handle,
            0,
            0xFFFFFFFF,
            1,
            None,
            0,
            ctypes.byref(needed),
            ctypes.byref(returned),
        )

        if needed.value == 0:
            return

        buffer = ctypes.create_string_buffer(needed.value)

        if not enum_jobs(
            handle,
            0,
            0xFFFFFFFF,
            1,
            buffer,
            needed.value,
            ctypes.byref(needed),
            ctypes.byref(returned),
        ):
            raise ctypes.WinError(ctypes.get_last_error())

        jobs = ctypes.cast(
            buffer,
            ctypes.POINTER(_JOB_INFO_1W),
        )

        set_job = winspool.SetJobW
        set_job.argtypes = [
            wintypes.HANDLE,
            wintypes.DWORD,
            wintypes.DWORD,
            wintypes.LPBYTE,
            wintypes.DWORD,
        ]
        set_job.restype = wintypes.BOOL

        for index in range(returned.value):
            job = jobs[index]

            if job.pDocument == document_name:
                # JOB_CONTROL_CANCEL = 3
                if not set_job(
                    handle,
                    job.JobId,
                    0,
                    None,
                    3,
                ):
                    raise ctypes.WinError(ctypes.get_last_error())

                return

    finally:
        winspool.ClosePrinter(handle)


def _job_progress(
    pages_printed: int,
    total_pages: int,
) -> int:
    if total_pages < 1:
        return 0

    return min(
        99,
        max(
            0,
            round(pages_printed * 100 / total_pages),
        ),
    )


def _spooler_error_code(error: OSError) -> str:
    if error.errno in {2, 1801}:
        return "offline"

    return "not_responding"
