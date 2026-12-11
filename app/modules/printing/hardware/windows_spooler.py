import ctypes
import logging
import os
from collections.abc import Callable
from ctypes import wintypes
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class SpoolerJob:
    document_name: str | None
    status: int
    pages_printed: int
    total_pages: int


@dataclass(frozen=True)
class SpoolerSnapshot:
    printer_status: int
    jobs: tuple[SpoolerJob, ...]


class _SystemTime(ctypes.Structure):
    _fields_ = [
        ("year", wintypes.WORD),
        ("month", wintypes.WORD),
        ("day_of_week", wintypes.WORD),
        ("day", wintypes.WORD),
        ("hour", wintypes.WORD),
        ("minute", wintypes.WORD),
        ("second", wintypes.WORD),
        ("milliseconds", wintypes.WORD),
    ]


class _JobInfo1(ctypes.Structure):
    _fields_ = [
        ("job_id", wintypes.DWORD),
        ("printer_name", wintypes.LPWSTR),
        ("machine_name", wintypes.LPWSTR),
        ("user_name", wintypes.LPWSTR),
        ("document_name", wintypes.LPWSTR),
        ("datatype", wintypes.LPWSTR),
        ("status_text", wintypes.LPWSTR),
        ("status", wintypes.DWORD),
        ("priority", wintypes.DWORD),
        ("position", wintypes.DWORD),
        ("total_pages", wintypes.DWORD),
        ("pages_printed", wintypes.DWORD),
        ("submitted", _SystemTime),
    ]


def read_printer_snapshot(printer_name: str) -> SpoolerSnapshot:
    if os.name != "nt":
        raise OSError("Windows printer status is unavailable on this operating system.")

    winspool = ctypes.WinDLL("winspool.drv", use_last_error=True)
    open_printer = winspool.OpenPrinterW
    open_printer.argtypes = [
        wintypes.LPWSTR,
        ctypes.POINTER(wintypes.HANDLE),
        ctypes.c_void_p,
    ]
    open_printer.restype = wintypes.BOOL
    close_printer = winspool.ClosePrinter
    close_printer.argtypes = [wintypes.HANDLE]
    close_printer.restype = wintypes.BOOL
    get_printer = winspool.GetPrinterW
    get_printer.argtypes = [
        wintypes.HANDLE,
        wintypes.DWORD,
        ctypes.c_void_p,
        wintypes.DWORD,
        ctypes.POINTER(wintypes.DWORD),
    ]
    get_printer.restype = wintypes.BOOL
    enum_jobs = winspool.EnumJobsW
    enum_jobs.argtypes = [
        wintypes.HANDLE,
        wintypes.DWORD,
        wintypes.DWORD,
        wintypes.DWORD,
        ctypes.c_void_p,
        wintypes.DWORD,
        ctypes.POINTER(wintypes.DWORD),
        ctypes.POINTER(wintypes.DWORD),
    ]
    enum_jobs.restype = wintypes.BOOL

    handle = wintypes.HANDLE()
    if not open_printer(printer_name, ctypes.byref(handle), None):
        raise _last_error("Could not open the Windows printer queue")

    try:
        needed = wintypes.DWORD()
        result = get_printer(
            handle,
            6,
            None,
            0,
            ctypes.byref(needed),
        )
        if not result and ctypes.get_last_error() != 122:
            raise _last_error("Could not read Windows printer status")
        if needed.value < ctypes.sizeof(wintypes.DWORD):
            raise OSError("Windows returned an invalid printer status buffer size.")

        printer_buffer = ctypes.create_string_buffer(needed.value)
        if not get_printer(
            handle,
            6,
            printer_buffer,
            needed.value,
            ctypes.byref(needed),
        ):
            raise _last_error("Could not read Windows printer status")
        printer_status = ctypes.cast(
            printer_buffer,
            ctypes.POINTER(wintypes.DWORD),
        ).contents.value

        jobs = _read_jobs(enum_jobs, handle)
        return SpoolerSnapshot(printer_status=printer_status, jobs=jobs)
    finally:
        if not close_printer(handle):
            error = _last_error("Could not close the Windows printer queue")
            logger.warning("%s", error)


def _read_jobs(
    enum_jobs: Callable[..., int],
    handle: wintypes.HANDLE,
) -> tuple[SpoolerJob, ...]:
    needed = wintypes.DWORD()
    returned = wintypes.DWORD()
    result = enum_jobs(
        handle,
        0,
        0xFFFFFFFF,
        1,
        None,
        0,
        ctypes.byref(needed),
        ctypes.byref(returned),
    )
    if not result and ctypes.get_last_error() != 122:
        raise _last_error("Could not read Windows print jobs")
    if needed.value == 0:
        return ()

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
        raise _last_error("Could not read Windows print jobs")

    job_array = ctypes.cast(
        buffer,
        ctypes.POINTER(_JobInfo1 * returned.value),
    ).contents
    return tuple(
        SpoolerJob(
            document_name=job.document_name,
            status=job.status,
            pages_printed=job.pages_printed,
            total_pages=job.total_pages,
        )
        for job in job_array
    )


def _last_error(action: str) -> OSError:
    error_code = ctypes.get_last_error()
    return OSError(error_code, f"{action}: {ctypes.FormatError(error_code).strip()}")
