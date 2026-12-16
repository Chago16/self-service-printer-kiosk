This file is a merged representation of the entire codebase, combined into a single document by Repomix.

# File Summary

## Purpose
This file contains a packed representation of the entire repository's contents.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
app/
  config/
    __init__.py
    hardware.yaml
    kiosk.yaml
    pricing.yaml
    settings.py
  core/
    errors/
      __init__.py
      exceptions.py
      handlers.py
    events/
      __init__.py
      bus.py
      models.py
    state_machine/
      __init__.py
      states.py
      transitions.py
    transaction/
      __init__.py
      cleanup.py
      manager.py
      models.py
    __init__.py
  document_processing/
    image/
      __init__.py
    pdf/
      __init__.py
      analyzer.py
      validator.py
    __init__.py
    models.py
  hardware/
    bluetooth/
      interface.py
    payment/
      interface.py
    printer/
      interface.py
    scanner/
      interface.py
      windows.py
    usb/
      interface.py
      windows.py
    __init__.py
    registry.py
  modules/
    payment/
      hardware/
        __init__.py
        esp32_coin.py
        factory.py
        interface.py
        mock.py
      ui/
        payment.html
        payment.js
      __init__.py
      controller.py
      models.py
      service.py
    pricing/
      ui/
        price_details.html
        price_summary.html
        pricing.js
        summary.js
      __init__.py
      calculator.py
      controller.py
      models.py
      rounding.py
      rules.py
      summary.py
    printing/
      hardware/
        __init__.py
        factory.py
        interface.py
        mock.py
        windows_spooler.py
        windows.py
      ui/
        preview.html
        printing.js
        queue.html
        thank_you.html
      __init__.py
      controller.py
      models.py
      service.py
    retrieval/
      bluetooth/
        ui/
          bluetooth.html
          bluetooth.js
        __init__.py
        obex.py
        service.py
      scan/
        ui/
          scan.html
          scan.js
        __init__.py
        service.py
      usb/
        ui/
          usb.html
          usb.js
        __init__.py
        preview.py
        service.py
      __init__.py
      models.py
      service.py
    selection/
      ui/
        selection.html
        selection.js
      __init__.py
      controller.py
    __init__.py
  services/
    __init__.py
    health_check.py
    idle_monitor.py
    logging.py
    recovery.py
  storage/
    __init__.py
    audit_storage.py
    session_storage.py
    temp_storage.py
    transaction_csv.py
  ui/
    assets/
      css/
        base.css
        components.css
        kiosk-ui.css
        kiosk.css
        screens.css
      fonts/
        Inter-latin-ext.woff2
        Inter-latin.woff2
        OFL.txt
      icons/
        bluetooth-svgrepo-com.svg
        home-svgrepo-com.svg
        printer-svgrepo-com.svg
        usb-svgrepo-com.svg
      js/
        common.js
        inactivity.js
        router.js
        session-cleanup.js
        webchannel.js
    templates/
      index.html
      style-preview.html
    __init__.py
    main_window.py
    navigation.py
    web_bridge.py
  __init__.py
  application.py
  main.py
deploy/
  environment/
    kiosk.env.example
  windows/
    install.ps1
    kiosk_task.xml
    kiosk.spec
    Package.appxmanifest
docs/
  architecture.md
  deployment.md
  hardware-integration.md
  transaction-lifecycle.md
  troubleshooting.md
scripts/
  build_windows.py
  collect_diagnostics.py
  diagnose_kiosk.py
  pc_coin_reader.py
  reset_kiosk.py
tests/
  integration/
    test_document_flow.py
    test_payment_flow.py
    test_print_flow.py
  unit/
    test_bluetooth_print_cleanup.py
    test_bluetooth_retrieval.py
    test_esp32_coin_payment.py
    test_pdf_analyzer.py
    test_pricing.py
    test_scan_pricing.py
    test_scan_retrieval.py
    test_state_transitions.py
    test_transaction_csv.py
    test_transaction_manager.py
    test_usb_preview.py
    test_usb_retrieval.py
    test_usb_windows.py
    test_windows_printer.py
.gitignore
et --hard HEAD@{1}
Kiosk-Certificate.cer
Kiosk.spec
PROJECT_STRUCTURE.md
pyproject.toml
README.md
````

# Files

## File: app/config/__init__.py
````python

````

## File: app/config/pricing.yaml
````yaml
bw_page_price: "2.00"
color_min_page_price: "3.00"
color_max_page_price: "7.00"
````

## File: app/core/errors/__init__.py
````python

````

## File: app/core/errors/handlers.py
````python
import logging


def log_exception(error: Exception) -> None:
    logging.getLogger("kiosk").exception("Unhandled kiosk error: %s", error)
````

## File: app/core/events/__init__.py
````python

````

## File: app/core/events/bus.py
````python
from collections import defaultdict
from collections.abc import Callable

from app.core.events.models import KioskEvent


class EventBus:
    def __init__(self) -> None:
        self._handlers: dict[str, list[Callable[[KioskEvent], None]]] = defaultdict(list)

    def subscribe(self, name: str, handler: Callable[[KioskEvent], None]) -> None:
        self._handlers[name].append(handler)

    def publish(self, event: KioskEvent) -> None:
        for handler in tuple(self._handlers[event.name]):
            handler(event)
````

## File: app/core/events/models.py
````python
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class KioskEvent:
    name: str
    payload: dict[str, Any] | None = None
````

## File: app/core/state_machine/__init__.py
````python

````

## File: app/core/state_machine/states.py
````python
from enum import Enum


class KioskState(str, Enum):
    SELECTION = "selection"
    RETRIEVAL = "retrieval"
    PRICE_PROCESSING = "price_processing"
    PAYMENT = "payment"
    PRINTING = "printing"
    COMPLETION = "completion"
````

## File: app/core/state_machine/transitions.py
````python
from app.core.errors.exceptions import InvalidTransitionError
from app.core.state_machine.states import KioskState


ALLOWED_TRANSITIONS: dict[KioskState, set[KioskState]] = {
    KioskState.SELECTION: {KioskState.RETRIEVAL},
    KioskState.RETRIEVAL: {KioskState.SELECTION, KioskState.PRICE_PROCESSING},
    KioskState.PRICE_PROCESSING: {KioskState.RETRIEVAL, KioskState.PAYMENT},
    KioskState.PAYMENT: {KioskState.PRICE_PROCESSING, KioskState.PRINTING},
    KioskState.PRINTING: {KioskState.PAYMENT, KioskState.COMPLETION},
    KioskState.COMPLETION: {KioskState.SELECTION},
}


def require_transition(current: KioskState, target: KioskState) -> None:
    if target not in ALLOWED_TRANSITIONS[current]:
        raise InvalidTransitionError(f"Cannot transition from {current.value} to {target.value}")
````

## File: app/core/transaction/__init__.py
````python

````

## File: app/core/transaction/cleanup.py
````python
import shutil
from pathlib import Path


def cleanup_directory(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path)
````

## File: app/core/transaction/manager.py
````python
from uuid import uuid4

from app.core.state_machine.states import KioskState
from app.core.state_machine.transitions import require_transition
from app.core.transaction.models import Transaction


class TransactionManager:
    def __init__(self) -> None:
        self.current: Transaction | None = None

    def create(self) -> Transaction:
        self.current = Transaction(session_id=uuid4())
        return self.current

    def require_active(self) -> Transaction:
        if self.current is None:
            raise RuntimeError("No active transaction")
        return self.current

    def transition(self, target: KioskState) -> None:
        transaction = self.require_active()
        require_transition(transaction.state, target)
        transaction.state = target

    def reset(self) -> None:
        self.current = None
````

## File: app/core/__init__.py
````python

````

## File: app/document_processing/image/__init__.py
````python

````

## File: app/document_processing/pdf/__init__.py
````python

````

## File: app/document_processing/pdf/validator.py
````python
from pathlib import Path


def validate_pdf_path(path: Path, max_bytes: int, allowed_extensions: tuple[str, ...]) -> None:
    if not path.is_file():
        raise ValueError("Selected document does not exist.")
    if path.suffix.lower() not in allowed_extensions:
        raise ValueError("Selected document type is not supported.")
    if path.stat().st_size > max_bytes:
        raise ValueError("Selected document is too large.")
````

## File: app/document_processing/__init__.py
````python

````

## File: app/hardware/bluetooth/interface.py
````python
from abc import ABC, abstractmethod


class BluetoothHardwareInterface(ABC):
    @abstractmethod
    async def discover_devices(self) -> list[str]:
        pass
````

## File: app/hardware/printer/interface.py
````python
from app.modules.printing.hardware.interface import PrinterHardwareInterface
````

## File: app/hardware/scanner/windows.py
````python
import os
import shutil
import subprocess
from pathlib import Path

from app.core.errors.exceptions import HardwareError
from app.hardware.scanner.interface import ScannerHardwareInterface

_WIA_JPEG_FORMAT = "{B96B3CAF-0728-11D3-9D7B-0000F81EF32E}"


class WindowsWIAScanner(ScannerHardwareInterface):
    def scan(self, destination: Path) -> Path:
        powershell = self._find_powershell()
        if powershell is None:
            raise HardwareError("Windows PowerShell is required to access the scanner.")

        script = (
            "$ErrorActionPreference = 'Stop'; "
            "$manager = New-Object -ComObject WIA.DeviceManager; "
            "$devices = @($manager.DeviceInfos | Where-Object { $_.Type -eq 1 }); "
            "$device = $devices | Where-Object { $_.Properties.Item('Name').Value -like '*EPSON L3250*' } | Select-Object -First 1; "
            "if ($null -eq $device) { "
            "if ($devices.Count -eq 1) { $device = $devices[0] } "
            "elseif ($devices.Count -eq 0) { throw 'No Windows-compatible scanner was found.' } "
            "else { throw 'More than one scanner was found and the EPSON L3250 was not available.' } "
            "}; "
            "$scanner = $device.Connect(); "
            "$image = $scanner.Items.Item(1).Transfer($env:KIOSK_SCAN_FORMAT); "
            "$image.SaveFile($env:KIOSK_SCAN_OUTPUT)"
        )
        environment = os.environ.copy()
        environment["KIOSK_SCAN_OUTPUT"] = str(destination)
        environment["KIOSK_SCAN_FORMAT"] = _WIA_JPEG_FORMAT

        try:
            result = subprocess.run(
                [
                    str(powershell),
                    "-NoProfile",
                    "-NonInteractive",
                    "-STA",
                    "-Command",
                    script,
                ],
                capture_output=True,
                text=True,
                timeout=180,
                check=False,
                env=environment,
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            raise HardwareError(f"Could not scan the document: {error}") from error

        if result.returncode != 0:
            detail = result.stderr.strip() or result.stdout.strip()
            if not detail:
                detail = "The scanner did not complete the scan."
            raise HardwareError(f"Could not scan the document: {detail}")
        if not destination.is_file() or destination.stat().st_size == 0:
            raise HardwareError("The scanner finished without returning an image.")
        return destination

    @staticmethod
    def _find_powershell() -> Path | None:
        executable = shutil.which("powershell.exe") or shutil.which("powershell")
        if executable is not None:
            return Path(executable)
        system_root = os.environ.get("SystemRoot")
        if system_root is not None:
            candidate = (
                Path(system_root)
                / "System32"
                / "WindowsPowerShell"
                / "v1.0"
                / "powershell.exe"
            )
            if candidate.is_file():
                return candidate
        return None
````

## File: app/hardware/usb/windows.py
````python
import ctypes
import string
import sys
from pathlib import Path

from app.hardware.usb.interface import USBHardwareInterface

DRIVE_REMOVABLE = 2


class WindowsUSBHardware(USBHardwareInterface):
    def list_devices(self) -> list[Path]:
        if sys.platform != "win32":
            raise OSError("USB drive detection is only supported on Windows.")

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        get_logical_drives = kernel32.GetLogicalDrives
        get_logical_drives.argtypes = []
        get_logical_drives.restype = ctypes.c_uint32
        get_drive_type = kernel32.GetDriveTypeW
        get_drive_type.argtypes = [ctypes.c_wchar_p]
        get_drive_type.restype = ctypes.c_uint32

        ctypes.set_last_error(0)
        drive_mask = get_logical_drives()
        if drive_mask == 0:
            error_code = ctypes.get_last_error()
            if error_code:
                raise ctypes.WinError(error_code)
            return []

        drives = []
        for index, letter in enumerate(string.ascii_uppercase):
            if not drive_mask & (1 << index):
                continue
            root = f"{letter}:\\"
            if get_drive_type(root) == DRIVE_REMOVABLE:
                drives.append(Path(root))
        return drives

    def get_volume_label(self, root: Path) -> str:
        if sys.platform != "win32":
            raise OSError("USB drive detection is only supported on Windows.")

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        get_volume_information = kernel32.GetVolumeInformationW
        get_volume_information.argtypes = [
            ctypes.c_wchar_p,
            ctypes.POINTER(ctypes.c_wchar),
            ctypes.c_uint32,
            ctypes.POINTER(ctypes.c_uint32),
            ctypes.POINTER(ctypes.c_uint32),
            ctypes.POINTER(ctypes.c_uint32),
            ctypes.POINTER(ctypes.c_wchar),
            ctypes.c_uint32,
        ]
        get_volume_information.restype = ctypes.c_int

        volume_name = ctypes.create_unicode_buffer(261)
        filesystem_name = ctypes.create_unicode_buffer(261)
        serial_number = ctypes.c_uint32()
        max_component_length = ctypes.c_uint32()
        filesystem_flags = ctypes.c_uint32()
        ctypes.set_last_error(0)
        result = get_volume_information(
            str(root),
            volume_name,
            len(volume_name),
            ctypes.byref(serial_number),
            ctypes.byref(max_component_length),
            ctypes.byref(filesystem_flags),
            filesystem_name,
            len(filesystem_name),
        )
        if not result:
            error_code = ctypes.get_last_error()
            if error_code:
                raise ctypes.WinError(error_code)
            raise OSError(f"Could not read the volume label for {root}.")

        return volume_name.value.strip()
````

## File: app/hardware/__init__.py
````python

````

## File: app/hardware/registry.py
````python
class HardwareRegistry:
    def __init__(self) -> None:
        self._items: dict[str, object] = {}

    def register(self, name: str, implementation: object) -> None:
        self._items[name] = implementation

    def get(self, name: str) -> object:
        return self._items[name]
````

## File: app/modules/payment/hardware/__init__.py
````python

````

## File: app/modules/payment/ui/payment.html
````html
<section id="payment-screen" data-module="payment"></section>
````

## File: app/modules/payment/__init__.py
````python

````

## File: app/modules/pricing/ui/price_details.html
````html
<section id="price-details" data-module="pricing"></section>
````

## File: app/modules/pricing/ui/price_summary.html
````html
<section id="price-summary" data-module="pricing"></section>
````

## File: app/modules/pricing/ui/pricing.js
````javascript
// Pricing UI is mounted by the application UI shell.
````

## File: app/modules/pricing/__init__.py
````python

````

## File: app/modules/pricing/calculator.py
````python
from decimal import Decimal

from app.document_processing.models import PageAnalysis
from app.modules.pricing.models import PricingResult


def calculate_pricing(page_results: list[PageAnalysis]) -> PricingResult:
    total = sum((page.price for page in page_results), Decimal("0.00"))
    return PricingResult(page_results=tuple(page_results), amount_due=total)
````

## File: app/modules/pricing/models.py
````python
from dataclasses import dataclass
from decimal import Decimal

from app.document_processing.models import PageAnalysis


@dataclass(frozen=True)
class PricingResult:
    page_results: tuple[PageAnalysis, ...]
    amount_due: Decimal
````

## File: app/modules/pricing/rounding.py
````python
from decimal import ROUND_HALF_UP, Decimal

HALF_PESO = Decimal("0.50")


def round_to_nearest_half_peso(amount: Decimal) -> Decimal:
    if amount < 0:
        raise ValueError("The payable amount cannot be negative.")
    half_pesos = (amount / HALF_PESO).quantize(Decimal(1), rounding=ROUND_HALF_UP)
    return half_pesos * HALF_PESO
````

## File: app/modules/pricing/rules.py
````python
from decimal import Decimal, ROUND_HALF_UP
from enum import Enum
from math import isfinite


class PrintCategory(str, Enum):
    BW = "B&W"
    COLORED = "Colored"


BW_PAGE_PRICE = Decimal("2.00")
COLOR_MIN_PAGE_PRICE = Decimal("3.00")
COLOR_MAX_PAGE_PRICE = Decimal("7.00")
PRICE_CENT = Decimal("0.01")
PERCENT = Decimal("100")


def classify_color_coverage(coverage_percentage: float) -> PrintCategory:
    if not isfinite(coverage_percentage) or not 0 <= coverage_percentage <= 100:
        raise ValueError("Color coverage must be a finite percentage from 0 to 100.")
    return PrintCategory.BW if coverage_percentage == 0 else PrintCategory.COLORED


def price_for(coverage_percentage: float) -> Decimal:
    category = classify_color_coverage(coverage_percentage)
    if category is PrintCategory.BW:
        return BW_PAGE_PRICE

    coverage = Decimal(str(coverage_percentage))
    interpolated = COLOR_MIN_PAGE_PRICE + (
        coverage / PERCENT
    ) * (COLOR_MAX_PAGE_PRICE - COLOR_MIN_PAGE_PRICE)
    capped = min(max(interpolated, COLOR_MIN_PAGE_PRICE), COLOR_MAX_PAGE_PRICE)
    return capped.quantize(PRICE_CENT, rounding=ROUND_HALF_UP)
````

## File: app/modules/printing/hardware/__init__.py
````python

````

## File: app/modules/printing/hardware/windows_spooler.py
````python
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
````

## File: app/modules/printing/ui/preview.html
````html
<section id="print-preview" data-module="printing"></section>
````

## File: app/modules/printing/ui/queue.html
````html
<section id="print-queue" data-module="printing"></section>
````

## File: app/modules/printing/ui/thank_you.html
````html
<section id="thank-you" data-module="printing"></section>
````

## File: app/modules/printing/__init__.py
````python

````

## File: app/modules/retrieval/bluetooth/ui/bluetooth.html
````html
<section id="bluetooth-screen" data-module="bluetooth"></section>
````

## File: app/modules/retrieval/bluetooth/__init__.py
````python

````

## File: app/modules/retrieval/bluetooth/obex.py
````python
import os
import tempfile
from dataclasses import dataclass
from pathlib import Path, PureWindowsPath
from typing import BinaryIO

from app.config.settings import KioskSettings

_OBEX_SUCCESS = 0xA0
_OBEX_CONTINUE = 0x90
_OBEX_BAD_REQUEST = 0xC0
_OBEX_REQUEST_TOO_LARGE = 0xCD
_OBEX_UNSUPPORTED_MEDIA = 0xCF
_OBEX_NOT_IMPLEMENTED = 0xD1


class _RejectedRequest(Exception):
    def __init__(self, response_code: int, message: str) -> None:
        self.response_code = response_code
        self.message = message


@dataclass
class _PendingFile:
    name: str
    temporary_path: Path
    stream: BinaryIO
    expected_length: int | None
    received_length: int = 0


class OBEXObjectPushSession:
    def __init__(self, settings: KioskSettings) -> None:
        self.settings = settings
        self._connected = False
        self._pending: _PendingFile | None = None
        self.last_error = ""

    def process_packet(self, packet: bytes) -> tuple[bytes, Path | None, bool]:
        if len(packet) < 3 or int.from_bytes(packet[1:3], "big") != len(packet):
            return self._response(_OBEX_BAD_REQUEST), None, False

        opcode = packet[0]
        payload = packet[3:]
        if opcode == 0x80:
            return self._connect(payload), None, False
        if opcode == 0x81:
            self.close()
            return self._response(_OBEX_SUCCESS), None, True
        if opcode == 0xFF:
            self.close()
            return self._response(_OBEX_SUCCESS), None, False
        if opcode in (0x02, 0x82):
            try:
                saved_path = self._put(payload, final=opcode == 0x82)
            except _RejectedRequest as error:
                self.close()
                self.last_error = error.message
                return self._response(error.response_code), None, False
            except OSError:
                self.close()
                self.last_error = "Unable to save the incoming Bluetooth file."
                return self._response(0xD0), None, False
            return (
                self._response(_OBEX_SUCCESS if opcode == 0x82 else _OBEX_CONTINUE),
                saved_path,
                False,
            )
        return self._response(_OBEX_NOT_IMPLEMENTED), None, False

    def close(self) -> None:
        pending = self._pending
        self._pending = None
        if pending is None:
            return
        pending.stream.close()
        pending.temporary_path.unlink(missing_ok=True)

    def _connect(self, payload: bytes) -> bytes:
        if len(payload) < 4:
            return self._response(_OBEX_BAD_REQUEST)
        self._connected = True
        connect_response = b"\x10\x00\xff\xff"
        return self._response(_OBEX_SUCCESS, connect_response)

    def _put(self, payload: bytes, final: bool) -> Path | None:
        if not self._connected:
            raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth transfer was not initialized.")
        headers = self._parse_headers(payload)
        name_header = next((value for identifier, value in headers if identifier == 0x01), None)

        if self._pending is None:
            if name_header is None:
                raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth transfer has no file name.")
            name = self._sanitize_name(name_header)
            if Path(name).suffix.lower() not in {
                extension.lower() for extension in self.settings.supported_extensions
            }:
                raise _RejectedRequest(
                    _OBEX_UNSUPPORTED_MEDIA,
                    "Only supported document types can be received.",
                )
            expected_length = self._header_length(headers)
            if expected_length is not None and expected_length > self.settings.max_document_bytes:
                raise _RejectedRequest(
                    _OBEX_REQUEST_TOO_LARGE,
                    "The Bluetooth file exceeds the kiosk size limit.",
                )
            self._pending = self._create_pending_file(name, expected_length)
        elif name_header is not None and self._sanitize_name(name_header) != self._pending.name:
            raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth file name changed mid-transfer.")

        pending = self._pending
        if pending is None:
            raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth transfer has no active file.")

        packet_length = self._header_length(headers)
        if packet_length is not None:
            if pending.expected_length is not None and packet_length != pending.expected_length:
                raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth file length changed mid-transfer.")
            if packet_length > self.settings.max_document_bytes:
                raise _RejectedRequest(
                    _OBEX_REQUEST_TOO_LARGE,
                    "The Bluetooth file exceeds the kiosk size limit.",
                )
            pending.expected_length = packet_length

        for identifier, value in headers:
            if identifier not in (0x48, 0x49):
                continue
            if pending.received_length + len(value) > self.settings.max_document_bytes:
                raise _RejectedRequest(
                    _OBEX_REQUEST_TOO_LARGE,
                    "The Bluetooth file exceeds the kiosk size limit.",
                )
            pending.stream.write(value)
            pending.received_length += len(value)

        if not final:
            return None
        if pending.received_length == 0 or (
            pending.expected_length is not None
            and pending.received_length != pending.expected_length
        ):
            raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth file length is invalid.")
        return self._finish_pending_file()

    def _parse_headers(self, payload: bytes) -> list[tuple[int, bytes]]:
        headers: list[tuple[int, bytes]] = []
        offset = 0
        while offset < len(payload):
            identifier = payload[offset]
            kind = identifier & 0xC0
            if kind in (0x00, 0x40):
                if offset + 3 > len(payload):
                    raise _RejectedRequest(
                        _OBEX_BAD_REQUEST,
                        "Bluetooth OBEX header is truncated.",
                    )
                header_length = int.from_bytes(payload[offset + 1 : offset + 3], "big")
                if header_length < 3 or offset + header_length > len(payload):
                    raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth OBEX header is malformed.")
                value = payload[offset + 3 : offset + header_length]
            elif kind == 0x80:
                header_length = 2
                if offset + header_length > len(payload):
                    raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth OBEX header is malformed.")
                value = payload[offset + 1 : offset + 2]
            else:
                header_length = 5
                if offset + header_length > len(payload):
                    raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth OBEX header is malformed.")
                value = payload[offset + 1 : offset + 5]
            headers.append((identifier, value))
            offset += header_length
        return headers

    def _header_length(self, headers: list[tuple[int, bytes]]) -> int | None:
        value = next((value for identifier, value in headers if identifier == 0xC3), None)
        return int.from_bytes(value, "big") if value is not None else None

    def _sanitize_name(self, value: bytes) -> str:
        try:
            received_name = value.decode("utf-16-be").rstrip("\x00")
        except UnicodeDecodeError as error:
            raise _RejectedRequest(
                _OBEX_BAD_REQUEST,
                "Bluetooth file name is not valid Unicode.",
            ) from error
        received_name = PureWindowsPath(received_name.replace("/", "\\")).name
        filename = "".join(
            "_" if character in '<>:"/\\|?*' or ord(character) < 32 else character
            for character in received_name
        ).strip(" .")
        if not filename or filename in {".", ".."}:
            raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth file name is invalid.")
        if len(filename) > 180:
            suffix = Path(filename).suffix
            filename = f"{Path(filename).stem[: 180 - len(suffix)]}{suffix}"
        if Path(filename).stem.upper() in {
            "CON",
            "PRN",
            "AUX",
            "NUL",
            *(f"COM{index}" for index in range(1, 10)),
            *(f"LPT{index}" for index in range(1, 10)),
        }:
            filename = f"_{filename}"
        return filename

    def _create_pending_file(self, name: str, expected_length: int | None) -> _PendingFile:
        directory = self.settings.uploads_directory
        directory.mkdir(parents=True, exist_ok=True)
        descriptor, temporary_name = tempfile.mkstemp(
            prefix=".bluetooth-",
            suffix=".part",
            dir=directory,
        )
        try:
            stream = os.fdopen(descriptor, "wb")
        except OSError:
            os.close(descriptor)
            Path(temporary_name).unlink(missing_ok=True)
            raise
        return _PendingFile(name, Path(temporary_name), stream, expected_length)

    def _finish_pending_file(self) -> Path:
        pending = self._pending
        if pending is None:
            raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth transfer has no active file.")
        pending.stream.flush()
        os.fsync(pending.stream.fileno())
        pending.stream.close()
        destination = self._unique_destination(pending)
        pending.temporary_path.unlink()
        self._pending = None
        return destination

    def _unique_destination(self, pending: _PendingFile) -> Path:
        directory = self.settings.uploads_directory
        path = directory / pending.name
        index = 0
        while True:
            try:
                os.link(pending.temporary_path, path)
            except FileExistsError:
                index += 1
                path = directory / (
                    f"{Path(pending.name).stem} ({index}){Path(pending.name).suffix}"
                )
                continue
            return path

    def _response(self, code: int, payload: bytes = b"") -> bytes:
        packet_length = len(payload) + 3
        return bytes((code,)) + packet_length.to_bytes(2, "big") + payload
````

## File: app/modules/retrieval/scan/ui/scan.html
````html
<section id="scan-screen" data-module="scan"></section>
````

## File: app/modules/retrieval/scan/__init__.py
````python

````

## File: app/modules/retrieval/usb/ui/usb.html
````html
<section id="usb-screen" data-module="usb"></section>
````

## File: app/modules/retrieval/usb/__init__.py
````python

````

## File: app/modules/retrieval/__init__.py
````python

````

## File: app/modules/retrieval/models.py
````python
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class RetrievedDocument:
    path: Path
    name: str
    source: str
````

## File: app/modules/retrieval/service.py
````python
from pathlib import Path

from app.modules.retrieval.models import RetrievedDocument


class RetrievalService:
    def usb_document(self, path: Path) -> RetrievedDocument:
        return RetrievedDocument(path=path, name=path.name, source="usb")
````

## File: app/modules/selection/ui/selection.html
````html
<section id="selection-screen" data-module="selection"></section>
````

## File: app/modules/selection/ui/selection.js
````javascript
// Selection module assets are mounted by app/ui/templates/index.html.
````

## File: app/modules/selection/__init__.py
````python

````

## File: app/modules/__init__.py
````python

````

## File: app/services/__init__.py
````python

````

## File: app/services/health_check.py
````python
import logging


def log_startup_health() -> None:
    logging.getLogger("kiosk").info("Kiosk startup health check completed")
````

## File: app/services/recovery.py
````python
from pathlib import Path

from app.storage.session_storage import cleanup_stale_sessions


def recover_application(temp_directory: Path) -> int:
    return cleanup_stale_sessions(temp_directory)
````

## File: app/storage/__init__.py
````python

````

## File: app/storage/audit_storage.py
````python
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def append_audit_event(path: Path, event: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    record = dict(event)
    record.setdefault("timestamp", datetime.now(timezone.utc).isoformat())
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(record, ensure_ascii=True) + "\n")
````

## File: app/storage/session_storage.py
````python
from pathlib import Path


def cleanup_stale_sessions(root: Path) -> int:
    if not root.exists():
        return 0
    from app.core.transaction.cleanup import cleanup_directory

    removed = 0
    for child in root.iterdir():
        if child.is_dir():
            cleanup_directory(child)
            removed += 1
    return removed
````

## File: app/storage/temp_storage.py
````python
from pathlib import Path
from uuid import UUID


def create_temp_directory(root: Path, session_id: UUID) -> Path:
    path = root / str(session_id)
    path.mkdir(parents=True, exist_ok=True)
    return path
````

## File: app/storage/transaction_csv.py
````python
import csv
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from uuid import UUID


class TransactionCsvLogger:
    COLUMNS = (
        "Transaction ID",
        "Date",
        "Time",
        "Document Name",
        "Total Pages",
        "Print Mode",
        "Total Amount (PHP)",
        "Amount Paid (PHP)",
        "Change (PHP)",
    )

    def __init__(self, path: Path) -> None:
        self.path = path

    def append_transaction(
        self,
        transaction_id: UUID,
        document_name: str,
        total_pages: int,
        print_mode: str,
        total_amount: Decimal,
        amount_paid: Decimal,
        change_returned: Decimal,
    ) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        needs_header = not self.path.exists() or self.path.stat().st_size == 0
        encoding = "utf-8-sig" if needs_header else "utf-8"
        timestamp = datetime.now().astimezone()

        with self.path.open("a", encoding=encoding, newline="") as stream:
            writer = csv.writer(stream)
            if needs_header:
                writer.writerow(self.COLUMNS)
            writer.writerow(
                (
                    str(transaction_id),
                    timestamp.date().isoformat(),
                    timestamp.strftime("%H:%M:%S"),
                    document_name,
                    total_pages,
                    print_mode,
                    f"{total_amount:.2f}",
                    f"{amount_paid:.2f}",
                    f"{change_returned:.2f}",
                )
            )
````

## File: app/ui/assets/css/screens.css
````css
/* =========================================================================
   Kiosk source screens: Bluetooth, USB and Scan share ONE layout.

   Every screen is a single white card with three bands:
     header  -> source icon, title, one-line help, Home button
     body    -> status banner, then the content for that source
     footer  -> paging on the left, the main action on the right

   Load AFTER kiosk.css:
     <link rel="stylesheet" href="../assets/css/screens.css?v=screens-v1">
   Typeface, sizes and greens come from base.css (Inter + --kiosk-* tokens).
   IDs are used on purpose so these rules beat the old class rules in
   kiosk.css / components.css without touching them.
   ========================================================================= */

:root {
  --ks-line: #d7e0eb;
  --ks-line-soft: #e6ecf3;
  --ks-surface: #ffffff;
  --ks-band: #f7faf8;
  --ks-text: #172033;
  --ks-muted: #536176;
  --ks-error: #a32020;
  --ks-error-soft: #fff0f0;
  --ks-success: #17613a;
  --ks-radius-card: 18px;
  --ks-radius-control: 12px;
  /* recolors a black SVG file to --kiosk-green-dark (#056331) */
  --ks-icon-green: brightness(0) saturate(100%) invert(50%) sepia(56%) saturate(643%) hue-rotate(95deg) brightness(53%);
}

/* ---------- 1. The card ---------- */
#retrieval,
#scan-retrieval,
#usb-retrieval {
  display: flex;
  flex-direction: column;
  width: min(100% - 48px, 1040px);
  max-width: none;
  height: 100%;
  min-height: 0;
  max-height: 100%;
  margin: 0 auto;
  padding: 0;
  overflow: hidden;
  border: 1px solid var(--ks-line);
  border-radius: var(--ks-radius-card);
  background: var(--ks-surface);
  box-shadow: 0 10px 30px rgba(23, 32, 51, 0.08);
  text-align: left;
}

/* ---------- 2. Header band ---------- */
.screen-header {
  display: flex;
  align-items: center;
  gap: 16px;
  flex: 0 0 auto;
  padding: 16px 24px;
  border-bottom: 1px solid var(--ks-line-soft);
  background: var(--ks-band);
}

.screen-badge {
  display: grid;
  flex: 0 0 56px;
  width: 56px;
  height: 56px;
  place-items: center;
  border-radius: 16px;
  background: var(--kiosk-green-soft);
  border: 1px solid var(--kiosk-green-border);
}

.screen-badge img {
  display: block;
  width: 30px;
  height: 30px;
  max-width: 30px;
  max-height: 30px;
  filter: var(--ks-icon-green);
}

.screen-heading {
  flex: 1 1 auto;
  min-width: 0;
}

.screen-heading h2 {
  margin: 0;
  color: var(--ks-text);
  font-size: var(--font-size-h2);
  line-height: var(--line-height-heading);
}

.screen-heading p {
  max-width: 60ch;
  margin: 4px 0 0;
  color: var(--ks-muted);
  font-size: var(--font-size-body);
  line-height: var(--line-height-body);
}

/* ---------- 3. Buttons (same family everywhere) ---------- */
.screen-button,
.screen-primary-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  min-width: 0;
  min-height: 52px;
  padding: 10px 20px;
  border-radius: var(--ks-radius-control);
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-semibold);
  line-height: 1.2;
  white-space: nowrap;
  transition: background-color 140ms ease, border-color 140ms ease, transform 140ms ease, box-shadow 140ms ease;
}

/* secondary: same look and hover as .secondary-button in kiosk.css */
.screen-button {
  border: 1px solid var(--kiosk-green-border);
  background: #fff;
  color: var(--kiosk-green-dark);
}

.screen-button:hover:not(:disabled) {
  transform: translateY(-1px);
  border-color: var(--kiosk-green);
  background: var(--kiosk-green-soft);
}

.screen-button:active:not(:disabled),
.screen-primary-button:active:not(:disabled) {
  transform: translateY(0) scale(0.98);
}

/* primary: the one action that moves you forward */
.screen-primary-button {
  min-width: 160px;
  border: 1px solid var(--kiosk-green);
  background: var(--kiosk-green);
  color: #fff;
}

.screen-primary-button:hover:not(:disabled) {
  transform: translateY(-1px);
  border-color: var(--kiosk-green-dark);
  background: var(--kiosk-green-dark);
  box-shadow: 0 6px 14px rgba(8, 123, 63, 0.22);
}

.screen-button:focus-visible,
.screen-primary-button:focus-visible,
#usb-search:focus-visible {
  outline: 3px solid var(--kiosk-green-bright);
  outline-offset: 3px;
}

.screen-button:disabled,
.screen-primary-button:disabled {
  cursor: not-allowed;
  opacity: 0.5;
}

.screen-button.hidden,
.screen-primary-button.hidden {
  display: none;
}

.screen-icon {
  display: block;
  flex: 0 0 24px;
  width: 24px;
  height: 24px;
  max-width: 24px;
  max-height: 24px;
  pointer-events: none;
  user-select: none;
  filter: var(--ks-icon-green);
}

.screen-icon-only {
  flex: 0 0 52px;
  width: 52px;
  min-width: 52px;
  padding: 0;
}

.screen-icon-only svg {
  display: block;
  width: 24px;
  height: 24px;
  fill: none;
  stroke: currentColor;
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-width: 2;
}

/* ---------- 4. Body band ---------- */
.screen-body {
  display: flex;
  flex: 1 1 auto;
  flex-direction: column;
  gap: 14px;
  min-height: 0;
  padding: 18px 24px;
  overflow-x: hidden;
  overflow-y: auto;
}

/* ---------- 5. Status banner (one look, four screens) ---------- */
.status-banner,
#bluetooth-status,
#status-message,
#usb-status,
#scan-status {
  display: flex;
  align-items: center;
  gap: 12px;
  flex: 0 0 auto;
  min-height: 48px;
  margin: 0;
  padding: 10px 16px;
  overflow-wrap: anywhere;
  border: 1px solid var(--ks-line-soft);
  border-radius: var(--ks-radius-control);
  background: #f4f7fa;
  color: var(--ks-muted);
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-regular);
  line-height: var(--line-height-body);
}

.status-banner::before,
#bluetooth-status::before,
#status-message::before,
#usb-status::before,
#scan-status::before {
  content: "";
  flex: 0 0 10px;
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: #94a3b8;
}

.status-banner:empty,
#bluetooth-status:empty,
#status-message:empty,
#usb-status:empty,
#scan-status:empty {
  display: none;
}

.status-banner.loading,
#bluetooth-status.loading,
#status-message.loading,
#usb-status.loading,
#scan-status.loading {
  border-color: var(--kiosk-green-border);
  background: var(--kiosk-green-soft);
  color: var(--kiosk-green-dark);
}

.status-banner.loading::before,
#bluetooth-status.loading::before,
#status-message.loading::before,
#usb-status.loading::before,
#scan-status.loading::before {
  background: var(--kiosk-green);
  animation: ks-pulse 1.4s ease-in-out infinite;
}

.status-banner.success,
#bluetooth-status.success,
#status-message.success,
#usb-status.success,
#scan-status.success {
  border-color: #b9dcc6;
  background: #e8f7ed;
  color: var(--ks-success);
  font-weight: var(--font-weight-semibold);
}

.status-banner.success::before,
#bluetooth-status.success::before,
#status-message.success::before,
#usb-status.success::before,
#scan-status.success::before {
  background: var(--ks-success);
}

.status-banner.error,
#bluetooth-status.error,
#status-message.error,
#usb-status.error,
#scan-status.error {
  border-color: #efbcbc;
  background: var(--ks-error-soft);
  color: var(--ks-error);
  font-weight: var(--font-weight-semibold);
}

.status-banner.error::before,
#bluetooth-status.error::before,
#status-message.error::before,
#usb-status.error::before,
#scan-status.error::before {
  background: var(--ks-error);
}

#usb-status.empty {
  border-style: dashed;
  background: #f8fafc;
}

@keyframes ks-pulse {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.35; transform: scale(0.8); }
}

/* ---------- 6. Step cards (Bluetooth + Scan share them) ---------- */
.step-list {
  display: grid;
  gap: 12px;
  margin: 0;
  padding: 0;
  list-style: none;
  counter-reset: step;
}

.step-list.two-up {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.step-list.three-up {
  grid-template-columns: repeat(3, minmax(0, 1fr));
}

.step-list > li {
  display: flex;
  align-items: flex-start;
  gap: 14px;
  min-width: 0;
  padding: 14px 16px;
  border: 1px solid var(--ks-line);
  border-radius: 14px;
  background: #fff;
  color: #334155;
  font-size: var(--font-size-body);
  line-height: var(--line-height-body);
  counter-increment: step;
}

.step-list > li::before {
  content: counter(step);
  display: grid;
  flex: 0 0 32px;
  width: 32px;
  height: 32px;
  place-items: center;
  border-radius: 50%;
  background: var(--kiosk-green);
  color: #fff;
  font-size: var(--font-size-secondary);
  font-weight: var(--font-weight-semibold);
  line-height: 1;
}

.step-list strong {
  color: var(--ks-text);
}

/* ---------- 6b. Scan layout: steps + a picture of the glass ---------- */
.scan-layout {
  display: grid;
  grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr);
  align-items: center;
  gap: 20px;
  flex: 1 1 auto;
  min-height: 0;
}

.scan-guide {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  margin: 0;
  padding: 14px;
  border: 1px solid var(--ks-line);
  border-radius: 14px;
  background: #fff;
}

.scan-guide svg {
  display: block;
  width: 100%;
  max-width: 300px;
  height: auto;
}

.scan-guide figcaption {
  color: var(--ks-muted);
  font-size: var(--font-size-secondary);
  line-height: var(--line-height-small);
  text-align: center;
}

/* ---------- 7. Bluetooth panel ---------- */
#bluetooth-panel {
  display: flex;
  flex-direction: column;
  gap: 14px;
  flex: 0 0 auto;
  margin: 0;
  padding: 0;
  border: 0;
  background: none;
}

.save-location {
  display: flex;
  align-items: baseline;
  flex-wrap: wrap;
  gap: 6px 10px;
  margin: 0;
  color: var(--ks-muted);
  font-size: var(--font-size-secondary);
  line-height: var(--line-height-small);
}

.save-location code {
  padding: 3px 8px;
  border-radius: 8px;
  background: #eef2f6;
  color: #334155;
  font-size: var(--font-size-secondary);
  overflow-wrap: anywhere;
}

/* ---------- 8. USB toolbar ---------- */
.usb-toolbar {
  display: flex;
  align-items: center;
  gap: 10px;
  flex: 0 0 auto;
}

#usb-location {
  display: flex;
  align-items: center;
  flex: 1 1 auto;
  min-width: 0;
  min-height: 52px;
  margin: 0;
  padding: 0 16px;
  overflow: hidden;
  border: 1px solid var(--ks-line-soft);
  border-radius: var(--ks-radius-control);
  background: #f4f7fa;
  color: #334155;
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-semibold);
  text-overflow: ellipsis;
  white-space: nowrap;
}

#usb-search-wrap {
  display: block;
  flex: 0 1 320px;
  min-width: 0;
  margin: 0;
}

#usb-search-wrap > span {
  position: absolute;
  width: 1px;
  height: 1px;
  overflow: hidden;
  clip: rect(0 0 0 0);
  white-space: nowrap;
}

#usb-search {
  width: 100%;
  min-height: 52px;
  padding: 0 16px;
  border: 1px solid #b8c5d3;
  border-radius: var(--ks-radius-control);
  background: #fff;
  color: var(--ks-text);
  font: inherit;
}

#usb-search-wrap.hidden,
#usb-location.hidden {
  display: none;
}

/* ---------- 9. File grid (Bluetooth files + USB drives, folders, files) ---------- */
#document-list,
#usb-document-list {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  align-content: start;
  gap: 12px;
  flex: 1 1 auto;
  min-height: 0;
  margin: 0;
  overflow: hidden;
}

#document-list:empty,
#usb-document-list:empty {
  display: none;
}

#document-list .document-button,
#usb-document-list .usb-entry {
  width: 100%;
  min-height: 76px;
  padding: 12px 14px;
  border: 1px solid var(--ks-line);
  border-radius: 14px;
  background: #fff;
  color: var(--ks-text);
  font-size: var(--font-size-h5);
  font-weight: var(--font-weight-semibold);
  line-height: 1.3;
  overflow-wrap: anywhere;
  text-align: left;
  transition: transform 140ms ease, border-color 140ms ease, background-color 140ms ease, box-shadow 140ms ease;
}

#document-list .document-button:hover,
#usb-document-list .usb-entry:hover {
  transform: translateY(-2px);
  border-color: #70a887;
  background: #f6fbf7;
  box-shadow: 0 7px 16px rgba(8, 123, 63, 0.1);
}

#document-list .document-button:active,
#usb-document-list .usb-entry:active {
  transform: translateY(0) scale(0.99);
}

#document-list .document-button:focus-visible,
#usb-document-list .usb-entry:focus-visible {
  outline: 3px solid var(--kiosk-green-bright);
  outline-offset: 3px;
}

#usb-document-list .usb-drive-entry {
  border-color: #c4decd;
  background: #eff8f2;
}

/* ---------- 10. Footer band ---------- */
.screen-footer {
  display: flex;
  align-items: center;
  gap: 16px;
  flex: 0 0 auto;
  min-height: 80px;
  padding: 14px 24px;
  border-top: 1px solid var(--ks-line-soft);
  background: var(--ks-band);
}

.screen-footer-actions {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-left: auto;
}

.list-pagination {
  display: flex;
  align-items: center;
  gap: 12px;
  margin: 0;
}

.list-pagination.hidden {
  display: none;
}

.list-pagination span {
  min-width: 108px;
  color: var(--ks-muted);
  font-size: var(--font-size-secondary);
  text-align: center;
}

/* ---------- 11. Smaller / shorter displays ---------- */
@media (max-height: 640px) {
  .screen-header { padding: 10px 18px; gap: 12px; }
  .screen-badge { flex-basis: 44px; width: 44px; height: 44px; border-radius: 12px; }
  .screen-badge img { width: 24px; height: 24px; max-width: 24px; max-height: 24px; }
  .screen-heading h2 { font-size: var(--font-size-h3); }
  .screen-heading p { font-size: var(--font-size-secondary); }
  .screen-body { gap: 10px; padding: 12px 18px; }
  .screen-footer { min-height: 64px; padding: 8px 18px; }
  .screen-button, .screen-primary-button { min-height: 46px; padding: 8px 16px; }
  .screen-icon-only { flex-basis: 46px; width: 46px; min-width: 46px; padding: 0; }
  .step-list > li { padding: 10px 12px; gap: 10px; font-size: var(--font-size-secondary); line-height: var(--line-height-small); }
  .step-list > li::before { flex-basis: 28px; width: 28px; height: 28px; }
  #usb-location, #usb-search { min-height: 46px; }
  .scan-guide { padding: 8px; }
  .scan-guide svg { max-width: 190px; }
  .scan-guide figcaption { font-size: var(--font-size-small); }
  #document-list .document-button, #usb-document-list .usb-entry { min-height: 64px; }
}

@media (max-width: 760px) {
  #retrieval, #scan-retrieval, #usb-retrieval { width: calc(100% - 24px); }
  .screen-heading p { display: none; }
  .step-list.two-up, .step-list.three-up { grid-template-columns: 1fr; }
  .scan-layout { grid-template-columns: 1fr; }
  .scan-guide { display: none; }
  #document-list, #usb-document-list { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .usb-toolbar { flex-wrap: wrap; }
  #usb-search-wrap { flex: 1 1 100%; }
  .screen-button .screen-label { display: none; }
  .screen-button.home-button { padding: 0; flex-basis: 52px; width: 52px; }
}

@media (prefers-reduced-motion: reduce) {
  .screen-button, .screen-primary-button,
  #document-list .document-button, #usb-document-list .usb-entry { transition: none; }
  .status-banner.loading::before, #bluetooth-status.loading::before,
  #status-message.loading::before, #usb-status.loading::before,
  #scan-status.loading::before { animation: none; }
}
````

## File: app/ui/assets/fonts/OFL.txt
````
Copyright 2020 The Inter Project Authors (https://github.com/rsms/inter)

This Font Software is licensed under the SIL Open Font License, Version 1.1.
This license is copied below, and is also available with a FAQ at:
https://scripts.sil.org/OFL


-----------------------------------------------------------
SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
-----------------------------------------------------------

PREAMBLE
The goals of the Open Font License (OFL) are to stimulate worldwide
development of collaborative font projects, to support the font creation
efforts of academic and linguistic communities, and to provide a free and
open framework in which fonts may be shared and improved in partnership
with others.

The OFL allows the licensed fonts to be used, studied, modified and
redistributed freely as long as they are not sold by themselves. The
fonts, including any derivative works, can be bundled, embedded, 
redistributed and/or sold with any software provided that any reserved
names are not used by derivative works. The fonts and derivatives,
however, cannot be released under any other type of license. The
requirement for fonts to remain under this license does not apply
to any document created using the fonts or their derivatives.

DEFINITIONS
"Font Software" refers to the set of files released by the Copyright
Holder(s) under this license and clearly marked as such. This may
include source files, build scripts and documentation.

"Reserved Font Name" refers to any names specified as such after the
copyright statement(s).

"Original Version" refers to the collection of Font Software components as
distributed by the Copyright Holder(s).

"Modified Version" refers to any derivative made by adding to, deleting,
or substituting -- in part or in whole -- any of the components of the
Original Version, by changing formats or by porting the Font Software to a
new environment.

"Author" refers to any designer, engineer, programmer, technical
writer or other person who contributed to the Font Software.

PERMISSION & CONDITIONS
Permission is hereby granted, free of charge, to any person obtaining
a copy of the Font Software, to use, study, copy, merge, embed, modify,
redistribute, and sell modified and unmodified copies of the Font
Software, subject to the following conditions:

1) Neither the Font Software nor any of its individual components,
in Original or Modified Versions, may be sold by itself.

2) Original or Modified Versions of the Font Software may be bundled,
redistributed and/or sold with any software, provided that each copy
contains the above copyright notice and this license. These can be
included either as stand-alone text files, human-readable headers or
in the appropriate machine-readable metadata fields within text or
binary files as long as those fields can be easily viewed by the user.

3) No Modified Version of the Font Software may use the Reserved Font
Name(s) unless explicit written permission is granted by the corresponding
Copyright Holder. This restriction only applies to the primary font name as
presented to the users.

4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
Software shall not be used to promote, endorse or advertise any
Modified Version, except to acknowledge the contribution(s) of the
Copyright Holder(s) and the Author(s) or with their explicit written
permission.

5) The Font Software, modified or unmodified, in part or in whole,
must be distributed entirely under this license, and must not be
distributed under any other license. The requirement for fonts to
remain under this license does not apply to any document created
using the Font Software.

TERMINATION
This license becomes null and void if any of the above conditions are
not met.

DISCLAIMER
THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: app/ui/assets/icons/bluetooth-svgrepo-com.svg
````xml
<?xml version="1.0" encoding="utf-8"?><!-- Uploaded to: SVG Repo, www.svgrepo.com, Generator: SVG Repo Mixer Tools -->
<svg width="800px" height="800px" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
<path fill-rule="evenodd" clip-rule="evenodd" d="M11 9.58575V2.4828C11 1.41372 12.2926 0.878314 13.0485 1.63427L17.5657 6.15143C18.0343 6.62006 18.0343 7.37986 17.5657 7.84849L13.4142 12L17.5657 16.1514C18.0343 16.6201 18.0343 17.3799 17.5657 17.8485L13.0485 22.3656C12.2926 23.1216 11 22.5862 11 21.5171V14.4142L9.38073 16.0335C9.36854 16.047 9.35592 16.0604 9.34286 16.0734L7.80812 17.6082C7.41709 17.9992 6.78311 17.9992 6.39208 17.6082C6.00105 17.2171 6.00105 16.5832 6.39208 16.1921L7.92682 14.6574C7.93802 14.6462 7.94941 14.6353 7.96099 14.6248L10.5858 12L8.00934 9.4235C7.9986 9.41364 7.98802 9.40351 7.97761 9.3931L6.39083 7.80632C5.99993 7.41543 5.99993 6.78166 6.39083 6.39076C6.78172 5.99987 7.41549 5.99987 7.80639 6.39076L9.39317 7.97754C9.40362 7.98799 9.41379 7.99862 9.42368 8.0094L11 9.58575ZM13 4.41417V9.58575L15.5858 6.99996L13 4.41417ZM13 19.5857L15.5858 17L13 14.4142V19.5857Z" fill="#0F0F0F"/>
</svg>
````

## File: app/ui/assets/icons/home-svgrepo-com.svg
````xml
<?xml version="1.0" encoding="utf-8"?><!-- Uploaded to: SVG Repo, www.svgrepo.com, Generator: SVG Repo Mixer Tools -->
<svg width="800px" height="800px" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
<path d="M1 6V15H6V11C6 9.89543 6.89543 9 8 9C9.10457 9 10 9.89543 10 11V15H15V6L8 0L1 6Z" fill="#000000"/>
</svg>
````

## File: app/ui/assets/icons/printer-svgrepo-com.svg
````xml
<?xml version="1.0" encoding="utf-8"?><!-- Uploaded to: SVG Repo, www.svgrepo.com, Generator: SVG Repo Mixer Tools -->
<svg width="800px" height="800px" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
<path d="M6 10C5.44772 10 5 10.4477 5 11C5 11.5523 5.44772 12 6 12C6.55229 12 7 11.5523 7 11C7 10.4477 6.55229 10 6 10Z" fill="#0F0F0F"/>
<path fill-rule="evenodd" clip-rule="evenodd" d="M7 1C5.89543 1 5 1.89543 5 3V7H4C2.34315 7 1 8.34315 1 10V17C1 18.6569 2.34315 20 4 20H5V21C5 22.1046 5.89543 23 7 23H17C18.1046 23 19 22.1046 19 21V20H20C21.6569 20 23 18.6569 23 17V10C23 8.34315 21.6569 7 20 7H19V3C19 1.89543 18.1046 1 17 1H7ZM17 7H7V4C7 3.44772 7.44771 3 8 3H16C16.5523 3 17 3.44772 17 4V7ZM7 14C5.89543 14 5 14.8954 5 16V18H4C3.44772 18 3 17.5523 3 17V10C3 9.44772 3.44772 9 4 9H20C20.5523 9 21 9.44772 21 10V17C21 17.5523 20.5523 18 20 18H19V16C19 14.8954 18.1046 14 17 14H7ZM16 16C16.5523 16 17 16.4477 17 17V20C17 20.5523 16.5523 21 16 21H8C7.44772 21 7 20.5523 7 20V17C7 16.4477 7.44771 16 8 16H16Z" fill="#0F0F0F"/>
</svg>
````

## File: app/ui/assets/icons/usb-svgrepo-com.svg
````xml
<?xml version="1.0" encoding="utf-8"?><!-- Uploaded to: SVG Repo, www.svgrepo.com, Generator: SVG Repo Mixer Tools -->
<svg width="800px" height="800px" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
<path d="M11.2526 0.340885L9.0356 2.835C8.63433 3.28643 8.9548 4.00005 9.55879 4.00005H11V17.1315L7.4453 14.7618C7.1671 14.5763 7 14.2641 7 13.9297V12.7325C7.5978 12.3867 8 11.7403 8 11.0001C8 9.89548 7.10457 9.00005 6 9.00005C4.89543 9.00005 4 9.89548 4 11.0001C4 11.7403 4.4022 12.3867 5 12.7325V13.9297C5 14.9328 5.50131 15.8695 6.33591 16.4259L11 19.5352V20.2676C10.4022 20.6134 10 21.2598 10 22.0001C10 23.1046 10.8954 24.0001 12 24.0001C13.1046 24.0001 14 23.1046 14 22.0001C14 21.2598 13.5978 20.6134 13 20.2676V16.5352L17.6641 13.4259C18.4987 12.8695 19 11.9328 19 10.9297V10.0001C19.5523 10.0001 20 9.55234 20 9.00005V7.00005C20 6.44777 19.5523 6.00005 19 6.00005H17C16.4477 6.00005 16 6.44777 16 7.00005V9.00005C16 9.55234 16.4477 10.0001 17 10.0001V10.9297C17 11.2641 16.8329 11.5763 16.5547 11.7618L13 14.1315V4.00005H14.4412C15.0452 4.00005 15.3657 3.28643 14.9644 2.835L12.7474 0.340885C12.3496 -0.10663 11.6504 -0.10663 11.2526 0.340885Z" fill="#0F0F0F"/>
</svg>
````

## File: app/ui/assets/js/session-cleanup.js
````javascript
(() => {
  const dialog = document.querySelector("#session-cleanup-dialog");
  const title = document.querySelector("#session-cleanup-title");
  const instructions = document.querySelector("#session-cleanup-instructions");
  const status = document.querySelector("#session-cleanup-status");
  let pollTimer = null;
  let pollInProgress = false;
  let pendingPromise = null;
  let resolvePending = null;

  function parseResult(result) {
    return typeof result === "string" ? JSON.parse(result) : result;
  }

  function updateStatus(result) {
    const messages = [];
    if (result.usb_removal_required) {
      title.textContent = "Remove your USB drive";
      instructions.textContent =
        "Please unplug all USB drives from the kiosk. This screen will remain until the drives are removed.";
    } else if (result.bluetooth_cleanup_error) {
      title.textContent = "Cleaning up this session";
      instructions.textContent =
        "The kiosk is retrying Bluetooth file cleanup. Please wait or ask a kiosk attendant for help.";
    }
    if (result.bluetooth_cleanup_error) {
      messages.push(
        `Bluetooth files could not be removed: ${result.bluetooth_cleanup_error}`,
      );
    }
    if (result.usb_removal_error) {
      messages.push(
        `Unable to check connected USB drives: ${result.usb_removal_error}`,
      );
    } else if (result.usb_removal_required) {
      messages.push("Remove all USB drives to continue.");
    }
    status.textContent = messages.join(" ");
  }

  function finish() {
    if (pollTimer !== null) {
      window.clearTimeout(pollTimer);
      pollTimer = null;
    }
    dialog.close();
    window.kioskInactivity.resume();
    const resolve = resolvePending;
    pendingPromise = null;
    resolvePending = null;
    if (resolve) {
      resolve(true);
    }
  }

  async function poll() {
    if (!pendingPromise || pollInProgress) {
      return;
    }
    pollInProgress = true;
    try {
      const result = parseResult(
        await window.kioskUI.callBridge("checkPostSessionCleanup"),
      );
      updateStatus(result);
      if (result.ready) {
        finish();
      }
    } catch (error) {
      status.textContent =
        `Unable to verify that the kiosk is ready: ${String(error)}. ` +
        "Please remove all USB drives or ask a kiosk attendant.";
    } finally {
      pollInProgress = false;
      if (pendingPromise && pollTimer === null) {
        pollTimer = window.setTimeout(() => {
          pollTimer = null;
          void poll();
        }, 1000);
      }
    }
  }

  function showIfNeeded(result) {
    const needsCleanup =
      result.usb_removal_required ||
      result.usb_removal_error ||
      result.bluetooth_cleanup_error;
    if (!needsCleanup) {
      return Promise.resolve(false);
    }
    if (pendingPromise) {
      return pendingPromise;
    }

    pendingPromise = new Promise((resolve) => {
      resolvePending = resolve;
    });
    window.kioskInactivity.suspend();
    updateStatus(result);
    dialog.showModal();
    void poll();
    return pendingPromise;
  }

  dialog.addEventListener("cancel", (event) => {
    event.preventDefault();
  });

  window.sessionCleanup = { showIfNeeded };
})();
````

## File: app/ui/assets/js/webchannel.js
````javascript
window.qtReady = new Promise((resolve, reject) => {
  if (typeof QWebChannel === "undefined") {
    reject(new Error("Qt WebChannel is unavailable."));
    return;
  }

  new QWebChannel(qt.webChannelTransport, (channel) => {
    window.kioskBridge = channel.objects.kiosk;
    resolve(window.kioskBridge);
  });
});
````

## File: app/ui/templates/style-preview.html
````html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="stylesheet" href="../assets/css/base.css?v=typography-v3">
  <link rel="stylesheet" href="../assets/css/components.css?v=typography-v3">
  <link rel="stylesheet" href="../assets/css/kiosk.css?v=typography-v3">
  <title>Printer Kiosk — UI Style Preview</title>
  <style>
    html,
    body {
      width: 100%;
      height: 100%;
      margin: 0;
      overflow: hidden;
    }

    body {
      background: #f4f7f5;
    }

    #kiosk-preview-frame {
      position: fixed;
      inset: 0;
      width: 100%;
      height: 100%;
      border: 0;
      background: #f4f7f5;
      pointer-events: none;
    }

    .preview-screen-control {
      position: fixed;
      top: 12px;
      right: clamp(12px, 3vw, 40px);
      z-index: 10;
      display: flex;
      align-items: center;
      gap: 8px;
      padding: 8px 10px;
      border: 1px solid rgba(215, 224, 235, 0.9);
      border-radius: 10px;
      background: rgba(255, 255, 255, 0.96);
      box-shadow: 0 4px 16px rgba(23, 32, 51, 0.16);
      color: #405167;
      font-size: var(--font-size-secondary);
      font-weight: var(--font-weight-medium);
      white-space: nowrap;
    }

    .preview-screen-control select {
      max-width: min(58vw, 280px);
      min-height: 36px;
      padding: 6px 30px 6px 10px;
      border: 1px solid #cbd5e1;
      border-radius: 7px;
      background: #fff;
      color: #172033;
      font-family: var(--font-family-ui);
      font-size: var(--font-size-body);
      font-weight: var(--font-weight-regular);
      line-height: var(--line-height-body);
    }

    .preview-status {
      position: fixed;
      width: 1px;
      height: 1px;
      padding: 0;
      overflow: hidden;
      clip: rect(0, 0, 0, 0);
      white-space: nowrap;
      border: 0;
    }

    @media (max-width: 520px) {
      .preview-screen-control {
        top: 8px;
        right: 8px;
        gap: 5px;
        padding: 5px 7px;
      }

      .preview-screen-control select {
        min-height: 32px;
        padding: 4px 24px 4px 7px;
      }
    }
  </style>
</head>
<body>
  <iframe
    id="kiosk-preview-frame"
    title="Live kiosk interface preview"
  ></iframe>
  <label class="preview-screen-control" for="preview-screen-picker">
    Preview
    <select id="preview-screen-picker" aria-label="Choose a screen or modal to preview">
      <option value="source">Choose a document source</option>
      <option value="bluetooth">Bluetooth documents</option>
      <option value="usb">USB drive browser</option>
      <option value="scan">Scan a document</option>
      <option value="pricing">Page preview and pricing</option>
      <option value="payment">Payment</option>
      <option value="payment-retry">Payment retry</option>
      <option value="printing">Print submission</option>
      <option value="thank-you">Thank-you screen</option>
      <option value="inactivity">Inactivity warning</option>
      <option value="usb-removal">USB removal required</option>
    </select>
  </label>
  <p class="preview-status" id="preview-status" role="status" aria-live="polite"></p>
  <script>
    const previewFrame = document.getElementById("kiosk-preview-frame");
    const screenPicker = document.getElementById("preview-screen-picker");
    const previewStatus = document.getElementById("preview-status");
    const previewStates = {
      source: { screen: "selection" },
      bluetooth: { screen: "retrieval", panel: "bluetooth" },
      usb: { screen: "usb-retrieval" },
      scan: { screen: "scan-retrieval" },
      pricing: { screen: "pricing-summary" },
      payment: { screen: "payment-screen" },
      "payment-retry": { screen: "payment-screen", dialog: "payment-eject-dialog" },
      printing: { screen: "printing-screen" },
      "thank-you": { screen: "thank-you-screen" },
      inactivity: { screen: "selection", dialog: "inactivity-dialog" },
      "usb-removal": { screen: "selection", dialog: "session-cleanup-dialog" },
    };

    function showSelectedScreen() {
      const frameDocument = previewFrame.contentDocument;
      const previewState = previewStates[screenPicker.value];

      if (!frameDocument || !previewState) {
        previewStatus.textContent = "The kiosk preview is not ready.";
        return;
      }

      const selectedScreen = frameDocument.getElementById(previewState.screen);
      if (!selectedScreen) {
        previewStatus.textContent = `Unable to find the "${previewState.screen}" screen in index.html.`;
        return;
      }

      frameDocument.querySelectorAll("dialog").forEach((dialog) => {
        if (dialog.open) {
          dialog.close();
        }
      });

      frameDocument.querySelectorAll("#app > section").forEach((section) => {
        section.classList.toggle("hidden", section !== selectedScreen);
      });

      const bluetoothPanel = frameDocument.getElementById("bluetooth-panel");
      if (bluetoothPanel) {
        bluetoothPanel.classList.toggle("hidden", previewState.panel !== "bluetooth");
      }

      const documentList = frameDocument.getElementById("document-list");
      if (documentList) {
        documentList.classList.toggle("hidden", previewState.panel === "bluetooth");
      }

      const retrievalTitle = frameDocument.getElementById("retrieval-title");
      if (retrievalTitle) {
        retrievalTitle.textContent = previewState.panel === "bluetooth"
          ? "Bluetooth Transfer"
          : "USB Documents";
      }

      if (previewState.dialog) {
        const dialog = frameDocument.getElementById(previewState.dialog);
        if (dialog && typeof dialog.showModal === "function") {
          if (previewState.dialog === "payment-eject-dialog") {
            const ejectMessage = frameDocument.getElementById("payment-eject-message");
            if (ejectMessage) {
              ejectMessage.textContent =
                "Your payment was returned. You can retry payment or cancel the transaction.";
            }
          }
          if (previewState.dialog === "session-cleanup-dialog") {
            const cleanupStatus = frameDocument.getElementById("session-cleanup-status");
            if (cleanupStatus) {
              cleanupStatus.textContent = "Remove all USB drives to continue.";
            }
          }
          dialog.showModal();
        }
      }

      previewStatus.textContent = "";
    }

    previewFrame.addEventListener("load", showSelectedScreen);
    screenPicker.addEventListener("change", showSelectedScreen);

    async function loadOriginalMarkup() {
      const response = await fetch(new URL("index.html", window.location.href), {
        cache: "no-store",
      });
      if (!response.ok) {
        previewStatus.textContent = `Unable to load index.html (HTTP ${response.status}).`;
        return;
      }

      const source = await response.text();
      const indexDocument = new DOMParser().parseFromString(source, "text/html");
      indexDocument.querySelectorAll("script").forEach((script) => script.remove());

      const base = indexDocument.createElement("base");
      base.href = new URL(".", window.location.href).href;
      indexDocument.head.prepend(base);
      indexDocument.querySelectorAll('link[rel="stylesheet"][href]').forEach((stylesheet) => {
        const url = new URL(stylesheet.getAttribute("href"), base.href);
        url.searchParams.set("preview", Date.now().toString());
        stylesheet.href = url.href;
      });
      previewFrame.srcdoc = `<!doctype html>\n${indexDocument.documentElement.outerHTML}`;
    }

    loadOriginalMarkup().catch((error) => {
      previewStatus.textContent = `Unable to load index.html: ${String(error)}`;
    });
  </script>
</body>
</html>
````

## File: app/ui/__init__.py
````python

````

## File: app/ui/main_window.py
````python
from PySide6.QtCore import QUrl
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import QMainWindow

from app.config.settings import KioskSettings
from app.ui.web_bridge import KioskBridge


class KioskMainWindow(QMainWindow):
    def __init__(self, settings: KioskSettings) -> None:
        super().__init__()
        self.settings = settings
        self.setWindowTitle("Self-Service Printer Kiosk")

        self.web = QWebEngineView(self)
        self.bridge = KioskBridge(settings)
        self.web.page().setWebChannel(self.bridge.channel)
        self.bridge.attach_to(self.web.page())
        self.setCentralWidget(self.web)

        from pathlib import Path

        index = (Path(__file__).parent / "templates" / "index.html").resolve()
        self.web.setUrl(QUrl.fromLocalFile(str(index)))
````

## File: app/ui/navigation.py
````python
from enum import Enum


class Screen(str, Enum):
    SELECTION = "selection"
    RETRIEVAL = "retrieval"
    PRICING = "pricing"
    PAYMENT = "payment"
    PRINTING = "printing"
    COMPLETION = "completion"
````

## File: app/__init__.py
````python
"""Self-service printer kiosk application."""
````

## File: app/main.py
````python
from app.application import create_application


def main() -> int:
    application = create_application()
    return application.exec()


if __name__ == "__main__":
    raise SystemExit(main())
````

## File: deploy/windows/kiosk_task.xml
````xml
<?xml version="1.0" encoding="UTF-16"?>
<Task xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <Settings>
    <Enabled>true</Enabled>
  </Settings>
  <Actions>
    <Exec>
      <Command>PLACEHOLDER_KIOSK_EXE_PATH</Command>
    </Exec>
  </Actions>
</Task>
````

## File: deploy/windows/kiosk.spec
````
# Generated packaging configuration placeholder:
# run scripts/build_windows.py after installing PyInstaller.
````

## File: deploy/windows/Package.appxmanifest
````
<?xml version="1.0" encoding="utf-8"?>
<Package
  xmlns="http://schemas.microsoft.com/appx/manifest/foundation/windows10"
  xmlns:uap="http://schemas.microsoft.com/appx/manifest/uap/windows10"
  xmlns:desktop="http://schemas.microsoft.com/appx/manifest/desktop/windows10"
  xmlns:rescap="http://schemas.microsoft.com/appx/manifest/foundation/windows10/restrictedcapabilities"
  IgnorableNamespaces="uap desktop rescap">
  <Identity
    Name="SelfServicePrinterKiosk"
    Publisher="@@PUBLISHER@@"
    Version="@@VERSION@@"
    ProcessorArchitecture="@@ARCHITECTURE@@" />
  <Properties>
    <DisplayName>Self-Service Printer Kiosk</DisplayName>
    <PublisherDisplayName>Self-Service Printer Kiosk</PublisherDisplayName>
    <Logo>Assets\StoreLogo.png</Logo>
  </Properties>
  <Dependencies>
    <TargetDeviceFamily
      Name="Windows.Desktop"
      MinVersion="10.0.19041.0"
      MaxVersionTested="10.0.26100.0" />
  </Dependencies>
  <Resources>
    <Resource Language="en-us" />
  </Resources>
  <Applications>
    <Application
      Id="Kiosk"
      Executable="Kiosk.exe"
      EntryPoint="Windows.FullTrustApplication">
      <uap:VisualElements
        DisplayName="Self-Service Printer Kiosk"
        Description="Self-service document printing kiosk"
        BackgroundColor="#245B80"
        Square44x44Logo="Assets\Square44x44Logo.png"
        Square150x150Logo="Assets\Square150x150Logo.png" />
      <Extensions>
        <desktop:Extension
          Category="windows.fullTrustProcess"
          Executable="Kiosk.exe" />
      </Extensions>
    </Application>
  </Applications>
  <Capabilities>
    <rescap:Capability Name="runFullTrust" />
    <DeviceCapability Name="bluetooth.rfcomm">
      <Device Id="any">
        <Function Type="serviceId:00001105-0000-1000-8000-00805f9b34fb" />
      </Device>
    </DeviceCapability>
  </Capabilities>
</Package>
````

## File: docs/architecture.md
````markdown
# Architecture

The kiosk uses PySide6 and Qt WebEngine for a native desktop process with an embedded HTML/CSS/JavaScript interface.

The core module boundaries are selection, retrieval, document processing, pricing, payment, printing, transaction management, storage, services, and hardware abstractions.
````

## File: docs/troubleshooting.md
````markdown
# Troubleshooting

- Application logs are written to `logs/kiosk.log`.
- Run `scripts/reset_kiosk.py` to remove stale session directories.
- Run `scripts/diagnose_kiosk.py` to collect basic runtime details.
````

## File: scripts/collect_diagnostics.py
````python
from app.services.health_check import log_startup_health


log_startup_health()
````

## File: scripts/diagnose_kiosk.py
````python
import platform
import sys


print("Python:", sys.version)
print("Platform:", platform.platform())
````

## File: scripts/pc_coin_reader.py
````python
import serial

PORT = "COM3"  # Update to your ESP32's COM port (e.g., "COM4" or "/dev/ttyUSB0")
BAUD = 115200

with serial.Serial(PORT, BAUD, timeout=1) as ser:
    print(f"Listening on {PORT} at {BAUD} baud...")
    while True:
        line = ser.readline().decode("utf-8", errors="ignore").strip()
        if line.startswith("COIN:"):
            value = int(line.split(":", 1)[1])
            print(f"Received coin value: ₱{value}")
        elif line:
            print(f"ESP32: {line}")
````

## File: scripts/reset_kiosk.py
````python
from app.storage.session_storage import cleanup_stale_sessions
from app.config.settings import load_settings


def main() -> None:
    settings = load_settings()
    print(f"Removed {cleanup_stale_sessions(settings.temp_directory)} stale sessions")


if __name__ == "__main__":
    main()
````

## File: tests/integration/test_document_flow.py
````python
from app.config.settings import KioskSettings
from app.core.transaction.manager import TransactionManager
from app.modules.pricing.controller import PricingController


def test_pricing_controller_requires_existing_pdf(tmp_path) -> None:
    settings = KioskSettings(temp_directory=tmp_path)
    transactions = TransactionManager()
    transactions.create()
    controller = PricingController(settings, transactions)

    missing = tmp_path / "missing.pdf"
    try:
        controller.analyze(missing)
    except ValueError:
        return
    raise AssertionError("Missing document must raise ValueError")
````

## File: tests/unit/test_pdf_analyzer.py
````python
from pathlib import Path

from app.document_processing.pdf.analyzer import analyze_pdf


def test_demo_pdf_can_be_analyzed() -> None:
    project_root = Path(__file__).resolve().parents[2]
    pdf_path = project_root / "Python Kiosk Demo Price Analyzer" / "uploads" / "Appendix.pdf"
    if not pdf_path.is_file():
        return

    results = analyze_pdf(pdf_path)
    assert results
````

## File: tests/unit/test_scan_retrieval.py
````python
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
````

## File: tests/unit/test_state_transitions.py
````python
import pytest

from app.core.errors.exceptions import InvalidTransitionError
from app.core.state_machine.states import KioskState
from app.core.state_machine.transitions import require_transition
from app.core.transaction.manager import TransactionManager


def test_selection_can_reach_retrieval() -> None:
    require_transition(KioskState.SELECTION, KioskState.RETRIEVAL)


def test_invalid_transition_is_rejected() -> None:
    with pytest.raises(InvalidTransitionError):
        require_transition(KioskState.SELECTION, KioskState.PAYMENT)
````

## File: tests/unit/test_transaction_csv.py
````python
import csv
from datetime import date, time
from decimal import Decimal
from pathlib import Path
from uuid import uuid4

from app.storage.transaction_csv import TransactionCsvLogger


def test_transaction_csv_appends_excel_compatible_rows_without_overwriting(
    tmp_path: Path,
) -> None:
    csv_path = tmp_path / "transactions" / "transactions.csv"
    first_id = uuid4()
    second_id = uuid4()

    TransactionCsvLogger(csv_path).append_transaction(
        transaction_id=first_id,
        document_name='receipt, "final".pdf',
        total_pages=2,
        print_mode="Grayscale",
        total_amount=Decimal("10.50"),
        amount_paid=Decimal("15.00"),
        change_returned=Decimal("0.00"),
    )
    TransactionCsvLogger(csv_path).append_transaction(
        transaction_id=second_id,
        document_name="second.pdf",
        total_pages=1,
        print_mode="Colored",
        total_amount=Decimal("5.00"),
        amount_paid=Decimal("5.00"),
        change_returned=Decimal("0.00"),
    )

    contents = csv_path.read_bytes()
    assert contents.startswith(b"\xef\xbb\xbf")
    assert contents.count(b"\xef\xbb\xbf") == 1
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))

    assert len(rows) == 2
    assert rows[0]["Transaction ID"] == str(first_id)
    assert date.fromisoformat(rows[0]["Date"]).isoformat() == rows[0]["Date"]
    assert time.fromisoformat(rows[0]["Time"]).isoformat() == rows[0]["Time"]
    assert rows[0]["Document Name"] == 'receipt, "final".pdf'
    assert rows[0]["Print Mode"] == "Grayscale"
    assert rows[0]["Total Amount (PHP)"] == "10.50"
    assert rows[0]["Amount Paid (PHP)"] == "15.00"
    assert rows[0]["Change (PHP)"] == "0.00"
    assert rows[1]["Transaction ID"] == str(second_id)
    assert rows[1]["Document Name"] == "second.pdf"
    assert rows[1]["Change (PHP)"] == "0.00"
````

## File: tests/unit/test_transaction_manager.py
````python
from app.core.state_machine.states import KioskState
from app.core.transaction.manager import TransactionManager


def test_transaction_starts_in_selection() -> None:
    transactions = TransactionManager()
    transaction = transactions.create()
    assert transaction.state is KioskState.SELECTION


def test_transaction_reset_removes_session() -> None:
    transactions = TransactionManager()
    transactions.create()
    transactions.reset()
    assert transactions.current is None
````

## File: tests/unit/test_usb_windows.py
````python
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

from app.hardware.usb import windows


def test_get_volume_label_reads_windows_volume_name(monkeypatch) -> None:
    monkeypatch.setattr(windows.sys, "platform", "win32")

    def get_volume_information(*arguments):
        arguments[1].value = "KINGSTON"
        return 1

    kernel32 = SimpleNamespace(
        GetVolumeInformationW=Mock(side_effect=get_volume_information)
    )
    monkeypatch.setattr(
        windows.ctypes,
        "WinDLL",
        Mock(return_value=kernel32),
        raising=False,
    )
    monkeypatch.setattr(windows.ctypes, "set_last_error", Mock(), raising=False)

    label = windows.WindowsUSBHardware().get_volume_label(Path("E:\\"))

    assert label == "KINGSTON"
````

## File: .gitignore
````
__pycache__/
*.py[cod]
.pytest_cache/
.ruff_cache/
.venv/
dist/
build/
*.log
*.egg-info/
.env
session_data/
.github/modernize/.runtime/
````

## File: et --hard HEAD@{1}
````
[33m814a7f0[m[33m ([m[1;36mHEAD[m[33m -> [m[1;32mmain[m[33m, [m[1;31morigin/main[m[33m, [m[1;31morigin/HEAD[m[33m)[m HEAD@{0}: reset: moving to HEAD
[33m814a7f0[m[33m ([m[1;36mHEAD[m[33m -> [m[1;32mmain[m[33m, [m[1;31morigin/main[m[33m, [m[1;31morigin/HEAD[m[33m)[m HEAD@{1}: pull --tags origin main: Fast-forward
[33m307d969[m HEAD@{2}: commit: esp 32 setup
[33m8d2801d[m HEAD@{3}: pull --tags origin main: Merge made by the 'ort' strategy.
[33m71bb862[m HEAD@{4}: commit: history transaction / print error handling
[33mcf52734[m HEAD@{5}: pull --tags origin main: Merge made by the 'ort' strategy.
[33m9c36ef5[m HEAD@{6}: commit: tapos na ang laban
[33mf5a858d[m HEAD@{7}: commit: ui revamp
[33m0f7a1d3[m HEAD@{8}: commit: finishing touches and edge cases
[33md7c3ed7[m HEAD@{9}: pull --tags origin main: Merge made by the 'ort' strategy.
[33m2b8aaa6[m HEAD@{10}: commit: UI changes
[33m91072bb[m HEAD@{11}: commit (merge): Merge branch 'main' of https://github.com/Chago16/self-service-printer-kiosk
[33mff70c4b[m HEAD@{12}: commit: pseudo payment module
[33mc1cff8e[m HEAD@{13}: commit: price process for scan routed
[33mba35e48[m HEAD@{14}: pull --tags origin main: Fast-forward
[33me1fad17[m HEAD@{15}: commit: price processing module
[33m13188f0[m HEAD@{16}: commit (merge): resolving merges
[33m3f3b892[m HEAD@{17}: commit: bluetooth module
[33m3d3e289[m HEAD@{18}: commit (initial): Add initial kiosk project structure
````

## File: app/config/kiosk.yaml
````yaml
fullscreen: true
idle_timeout_seconds: 310
supported_extensions:
  - .pdf
max_document_bytes: 52428800
````

## File: app/core/errors/exceptions.py
````python
class KioskError(Exception):
    """Base exception for kiosk operations."""


class HardwareError(KioskError):
    """Raised when a hardware operation fails."""


class PrinterIssueError(HardwareError):
    def __init__(self, issue_code: str, detail: str) -> None:
        super().__init__(detail)
        self.issue_code = issue_code


class InvalidTransitionError(KioskError):
    """Raised when a transaction moves to an invalid state."""
````

## File: app/document_processing/pdf/analyzer.py
````python
from collections.abc import Sequence
from decimal import Decimal
from pathlib import Path

import cv2
import numpy as np
import pymupdf as fitz

from app.document_processing.models import PageAnalysis
from app.modules.pricing.rules import PrintCategory, classify_color_coverage, price_for


class PDFAnalysisError(Exception):
    """Raised when a PDF cannot be opened or analyzed."""


def analyze_pdf(
    pdf_path: Path,
    render_dpi: int = 150,
    min_color_saturation: int = 25,
    min_color_value: int = 40,
) -> list[PageAnalysis]:
    try:
        document = fitz.open(str(pdf_path))
    except (fitz.FileDataError, OSError, RuntimeError, ValueError) as error:
        raise PDFAnalysisError(str(error)) from error

    with document:
        if document.needs_pass:
            raise PDFAnalysisError("Password-protected PDFs are not supported.")
        if document.page_count == 0:
            raise PDFAnalysisError("The PDF contains no pages.")

        results: list[PageAnalysis] = []
        for page_index in range(document.page_count):
            try:
                scale = render_dpi / 72
                pixmap = document[page_index].get_pixmap(
                    matrix=fitz.Matrix(scale, scale),
                    colorspace=fitz.csRGB,
                    alpha=False,
                )
                pixels = np.frombuffer(pixmap.samples, dtype=np.uint8).reshape(
                    pixmap.height, pixmap.width, pixmap.n
                )
                hsv_pixels = cv2.cvtColor(pixels, cv2.COLOR_RGB2HSV)
                colored_pixels = (
                    (hsv_pixels[:, :, 1] > min_color_saturation)
                    & (hsv_pixels[:, :, 2] > min_color_value)
                )
                coverage = float(
                    np.count_nonzero(colored_pixels) * 100 / (pixmap.width * pixmap.height)
                )
            except (RuntimeError, ValueError) as error:
                raise PDFAnalysisError(
                    f"Could not render page {page_index + 1}: {error}"
                ) from error

            category = classify_color_coverage(coverage)
            results.append(
                PageAnalysis(
                    page_number=page_index + 1,
                    color_coverage=coverage,
                    category=category.value,
                    price=price_for(coverage),
                    page_width=document[page_index].rect.width,
                    page_height=document[page_index].rect.height,
                )
            )
        return results
````

## File: app/document_processing/models.py
````python
from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class PageAnalysis:
    page_number: int
    color_coverage: float
    category: str
    price: Decimal
    page_width: float = 0.0
    page_height: float = 0.0
````

## File: app/hardware/scanner/interface.py
````python
from abc import ABC, abstractmethod
from pathlib import Path


class ScannerHardwareInterface(ABC):
    @abstractmethod
    def scan(self, destination: Path) -> Path:
        pass
````

## File: app/hardware/usb/interface.py
````python
from abc import ABC, abstractmethod
from pathlib import Path


class USBHardwareInterface(ABC):
    @abstractmethod
    def list_devices(self) -> list[Path]:
        pass

    @abstractmethod
    def get_volume_label(self, root: Path) -> str:
        pass
````

## File: app/modules/payment/hardware/factory.py
````python
from app.modules.payment.hardware.esp32_coin import Esp32CoinPaymentHardware
from app.modules.payment.hardware.interface import PaymentHardwareInterface
from app.modules.payment.hardware.mock import MockPaymentHardware


def create_payment_hardware(
    adapter: str,
    coin_reader_port: str = "COM3",
    coin_reader_baudrate: int = 115200,
) -> PaymentHardwareInterface:
    if adapter == "esp32":
        return Esp32CoinPaymentHardware(coin_reader_port, coin_reader_baudrate)
    if adapter == "mock":
        return MockPaymentHardware()
    raise ValueError(f"Unknown payment adapter: {adapter}")
````

## File: app/modules/payment/hardware/interface.py
````python
from app.hardware.payment.interface import PaymentHardwareInterface

__all__ = ["PaymentHardwareInterface"]
````

## File: app/modules/payment/models.py
````python
from dataclasses import dataclass
from decimal import Decimal
from enum import Enum


class PaymentEventType(str, Enum):
    STATUS = "status"
    SESSION_STARTED = "session_started"
    CASH_INSERTED = "cash_inserted"
    EJECTED = "ejected"
    PAYMENT_CONFIRMED = "payment_confirmed"
    SESSION_RESET = "session_reset"


@dataclass(frozen=True)
class PaymentEvent:
    status: str
    amount_received: Decimal = Decimal("0.00")
    message: str = ""
    event_type: PaymentEventType = PaymentEventType.STATUS
    amount: Decimal = Decimal("0.00")
    returned_amount: Decimal = Decimal("0.00")


@dataclass(frozen=True)
class PaymentSnapshot:
    required_amount: Decimal
    amount_inserted: Decimal
    remaining_amount: Decimal
    status: str
    ready_to_confirm: bool
    overpaid: bool
````

## File: app/modules/pricing/summary.py
````python
import re
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from decimal import Decimal

from app.document_processing.models import PageAnalysis
from app.modules.pricing.calculator import calculate_pricing
from app.modules.pricing.rounding import round_to_nearest_half_peso
from app.modules.pricing.rules import PrintCategory, classify_color_coverage, price_for

_COLOR_TIERS = (
    ("₱3.00–₱3.99", Decimal("3.00"), Decimal("4.00")),
    ("₱4.00–₱4.99", Decimal("4.00"), Decimal("5.00")),
    ("₱5.00–₱5.99", Decimal("5.00"), Decimal("6.00")),
    ("₱6.00–₱7.00", Decimal("6.00"), Decimal("7.00")),
)


@dataclass(frozen=True)
class PricingPageQuote:
    page_number: int
    color_coverage: float
    detected_category: str
    pricing_category: str
    price: Decimal
    page_width: float
    page_height: float
    active: bool


@dataclass(frozen=True)
class ColorTierSubtotal:
    label: str
    page_count: int
    subtotal: Decimal


@dataclass(frozen=True)
class PricingSummary:
    pages: tuple[PricingPageQuote, ...]
    total_active_pages: int
    black_pages: int
    colored_pages: int
    black_subtotal: Decimal
    color_subtotal: Decimal
    color_tiers: tuple[ColorTierSubtotal, ...]
    original_total: Decimal
    rounding_adjustment: Decimal
    grand_total: Decimal


def parse_page_range(value: str, page_count: int) -> set[int]:
    if page_count < 1:
        raise ValueError("This document has no pages to select.")
    if not value.strip():
        raise ValueError("Enter a page range, for example 1-3, 5.")

    selected: set[int] = set()
    for item in value.split(","):
        match = re.fullmatch(r"\s*(\d+)(?:\s*-\s*(\d+))?\s*", item)
        if match is None:
            raise ValueError("Use page numbers and ranges such as 1-3, 5.")
        start = int(match.group(1))
        end = int(match.group(2) or start)
        if start < 1 or end > page_count:
            raise ValueError(f"Page numbers must be between 1 and {page_count}.")
        if start > end:
            raise ValueError("Page ranges must be in ascending order.")
        selected.update(range(start, end + 1))

    if not selected:
        raise ValueError("Select at least one page.")
    return selected


def build_pricing_summary(
    page_results: Sequence[PageAnalysis],
    selected_page_numbers: Iterable[int],
    color_mode: str,
) -> PricingSummary:
    if color_mode not in {"color", "grayscale"}:
        raise ValueError("Choose Color or Grayscale mode.")
    if not page_results:
        raise ValueError("This document has no pages to price.")

    selected = set(selected_page_numbers)
    if not selected:
        raise ValueError("Select at least one page.")
    available_pages = {page.page_number for page in page_results}
    if selected - available_pages:
        raise ValueError("A selected page is outside this document.")

    page_quotes: list[PricingPageQuote] = []
    active_priced_pages: list[PageAnalysis] = []
    black_subtotal = Decimal("0.00")
    color_subtotal = Decimal("0.00")
    tier_counts = [0] * len(_COLOR_TIERS)
    tier_subtotals = [Decimal("0.00")] * len(_COLOR_TIERS)
    black_pages = 0
    colored_pages = 0

    for page in page_results:
        coverage = 0.0 if color_mode == "grayscale" else page.color_coverage
        category = classify_color_coverage(coverage)
        price = price_for(coverage)
        active = page.page_number in selected
        page_quotes.append(
            PricingPageQuote(
                page_number=page.page_number,
                color_coverage=page.color_coverage,
                detected_category=page.category,
                pricing_category=category.value,
                price=price,
                page_width=page.page_width,
                page_height=page.page_height,
                active=active,
            )
        )

        if not active:
            continue
        active_priced_pages.append(
            PageAnalysis(
                page_number=page.page_number,
                color_coverage=page.color_coverage,
                category=category.value,
                price=price,
                page_width=page.page_width,
                page_height=page.page_height,
            )
        )
        if category is PrintCategory.BW:
            black_pages += 1
            black_subtotal += price
            continue

        colored_pages += 1
        color_subtotal += price
        tier_index = next(
            (
                index
                for index, (_, lower, upper) in enumerate(_COLOR_TIERS)
                if lower <= price < upper or index == len(_COLOR_TIERS) - 1 and price == upper
            ),
            len(_COLOR_TIERS) - 1,
        )
        tier_counts[tier_index] += 1
        tier_subtotals[tier_index] += price

    original_total = calculate_pricing(active_priced_pages).amount_due
    grand_total = round_to_nearest_half_peso(original_total)
    return PricingSummary(
        pages=tuple(page_quotes),
        total_active_pages=len(active_priced_pages),
        black_pages=black_pages,
        colored_pages=colored_pages,
        black_subtotal=black_subtotal,
        color_subtotal=color_subtotal,
        color_tiers=tuple(
            ColorTierSubtotal(label, count, subtotal)
            for (label, _, _), count, subtotal in zip(
                _COLOR_TIERS,
                tier_counts,
                tier_subtotals,
                strict=True,
            )
        ),
        original_total=original_total,
        rounding_adjustment=grand_total - original_total,
        grand_total=grand_total,
    )
````

## File: app/modules/printing/hardware/factory.py
````python
from app.modules.printing.hardware.interface import PrinterHardwareInterface
from app.modules.printing.hardware.mock import MockPrinterHardware
from app.modules.printing.hardware.windows import WindowsPrinterHardware


def create_printer_hardware(
    adapter: str,
    printer_name: str | None = None,
) -> PrinterHardwareInterface:
    if adapter == "mock":
        return MockPrinterHardware()
    if adapter == "windows":
        return WindowsPrinterHardware(printer_name)
    raise ValueError(f"Unknown printer adapter: {adapter}")
````

## File: app/modules/retrieval/scan/service.py
````python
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
````

## File: app/modules/retrieval/usb/service.py
````python
from dataclasses import dataclass
from pathlib import Path

from app.hardware.usb.interface import USBHardwareInterface
from app.hardware.usb.windows import WindowsUSBHardware
from app.modules.retrieval.models import RetrievedDocument

DOCUMENT_EXTENSIONS = frozenset({".doc", ".docx", ".odt", ".pdf", ".rtf", ".txt"})


@dataclass(frozen=True)
class USBDirectoryEntry:
    path: Path
    name: str
    is_directory: bool


class USBRetrievalService:
    def __init__(self, hardware: USBHardwareInterface | None = None) -> None:
        self.hardware = hardware if hardware is not None else WindowsUSBHardware()

    def list_devices(self) -> list[Path]:
        return self.hardware.list_devices()

    def get_volume_label(self, root: Path) -> str:
        return self.hardware.get_volume_label(root)

    def list_entries(self, directory: Path) -> list[USBDirectoryEntry]:
        current_directory, usb_root = self._resolve_usb_path(directory)
        if not current_directory.is_dir():
            raise NotADirectoryError(current_directory)

        entries = []
        for path in current_directory.iterdir():
            resolved_path = path.resolve()
            if not resolved_path.is_relative_to(usb_root):
                continue
            if path.is_dir():
                entries.append(USBDirectoryEntry(path, path.name, True))
            elif path.is_file() and path.suffix.lower() in DOCUMENT_EXTENSIONS:
                entries.append(USBDirectoryEntry(path, path.name, False))

        return sorted(entries, key=lambda entry: (not entry.is_directory, entry.name.casefold()))

    def validate_document(self, path: Path) -> Path:
        document, _ = self._resolve_usb_path(path)
        if not document.is_file():
            raise ValueError("Selected document does not exist.")
        if document.suffix.lower() not in DOCUMENT_EXTENSIONS:
            raise ValueError("Selected document type is not supported.")
        return document

    def retrieve(self, path: Path) -> RetrievedDocument:
        if not path.is_file():
            raise FileNotFoundError(path)
        return RetrievedDocument(path=path, name=path.name, source="usb")

    def _resolve_usb_path(self, path: Path) -> tuple[Path, Path]:
        resolved_path = path.resolve(strict=True)
        for root in self.list_devices():
            resolved_root = root.resolve(strict=True)
            if resolved_path.is_relative_to(resolved_root):
                return resolved_path, resolved_root
        raise ValueError("Selected path is not on a connected USB drive.")
````

## File: app/modules/selection/controller.py
````python
from app.core.state_machine.states import KioskState
from app.core.transaction.manager import TransactionManager


class SelectionController:
    def __init__(self, transactions: TransactionManager) -> None:
        self.transactions = transactions

    def select(self, source: str) -> str:
        if source not in {"usb", "bluetooth", "scan"}:
            raise ValueError("Unsupported retrieval source.")
        self.transactions.create()
        self.transactions.transition(KioskState.RETRIEVAL)
        return source
````

## File: app/services/idle_monitor.py
````python
from PySide6.QtCore import QObject, QTimer, Signal


class IdleMonitor(QObject):
    idle = Signal()

    def __init__(self, timeout_seconds: int) -> None:
        super().__init__()
        self.timer = QTimer(self)
        self.timer.setInterval(timeout_seconds * 1000)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.idle.emit)

    def start(self) -> None:
        self.timer.start()

    def reset(self) -> None:
        self.timer.start()

    def stop(self) -> None:
        self.timer.stop()
````

## File: app/services/logging.py
````python
import logging
import os
import sys
from pathlib import Path


def configure_logging(directory: Path | None = None) -> None:
    if directory is None:
        local_app_data = os.environ.get("LOCALAPPDATA")
        if getattr(sys, "frozen", False) and local_app_data:
            directory = Path(local_app_data) / "SelfServicePrinterKiosk" / "logs"
        else:
            directory = Path("logs")
    directory.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
        handlers=[
            logging.FileHandler(directory / "kiosk.log", encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )
````

## File: app/application.py
````python
from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtWidgets import QApplication

from app.config.settings import load_settings
from app.services.logging import configure_logging
from app.ui.main_window import KioskMainWindow


def create_application() -> QApplication:
    import sys

    configure_logging()
    settings = load_settings()
    app = QApplication(sys.argv)
    app.setApplicationName("Self-Service Printer Kiosk")

    window = KioskMainWindow(settings)
    app.aboutToQuit.connect(window.bridge.stop)
    window.resize(1280, 800)
    if settings.fullscreen:
        window.showFullScreen()
    else:
        window.show()

    app._kiosk_window = window
    return app
````

## File: deploy/windows/install.ps1
````powershell
$ErrorActionPreference = "Stop"

$packagePath = Join-Path $PSScriptRoot "..\..\dist\Kiosk.msix"

if (-not (Test-Path $packagePath)) {
    throw "Kiosk.msix was not found. Run scripts/build_windows.py first."
}

Add-AppxPackage -Path $packagePath
Write-Host "Kiosk package installed. Configure kiosk-account startup to launch the app."
````

## File: tests/integration/test_payment_flow.py
````python
from decimal import Decimal
from pathlib import Path

from app.core.state_machine.states import KioskState
from app.core.transaction.manager import TransactionManager
from app.modules.payment.controller import PaymentController
from app.modules.payment.hardware.mock import MockPaymentHardware
from app.modules.payment.models import PaymentEvent, PaymentEventType
from app.modules.payment.service import PaymentService


def create_payment_controller(amount_due: Decimal = Decimal("10.00")) -> tuple[
    TransactionManager,
    PaymentController,
]:
    transactions = TransactionManager()
    transaction = transactions.create()
    transactions.transition(KioskState.RETRIEVAL)
    transactions.transition(KioskState.PRICE_PROCESSING)
    transaction.document_path = Path("document.pdf")
    transaction.amount_due = amount_due
    controller = PaymentController(
        transactions,
        PaymentService(MockPaymentHardware()),
    )
    return transactions, controller


def test_payment_event_updates_transaction() -> None:
    transactions = TransactionManager()
    transactions.create()
    controller = PaymentController(
        transactions,
        PaymentService(MockPaymentHardware()),
    )
    event = PaymentEvent(status="successful", amount_received=Decimal("10.00"))
    result = controller.handle_event(event)
    assert result.status == "successful"
    assert transactions.require_active().amount_received == Decimal("10.00")


def test_payment_threshold_and_exact_confirmation() -> None:
    transactions, controller = create_payment_controller()

    controller.start()
    controller.insert_cash(Decimal("5.00"))
    assert controller.snapshot().ready_to_confirm is False
    assert controller.snapshot().remaining_amount == Decimal("5.00")

    controller.insert_cash(Decimal("5.00"))
    assert controller.snapshot().ready_to_confirm is True
    assert controller.snapshot().overpaid is False

    confirmation = controller.confirm()
    assert confirmation.event_type is PaymentEventType.PAYMENT_CONFIRMED
    assert transactions.require_active().state is KioskState.PRINTING
    assert transactions.require_active().amount_received == Decimal("10.00")


def test_excess_payment_is_reported_and_preserved_on_confirmation() -> None:
    transactions, controller = create_payment_controller()

    controller.start()
    controller.insert_cash(Decimal("20.00"))

    assert controller.snapshot().ready_to_confirm is True
    assert controller.snapshot().overpaid is True
    assert controller.confirm().amount_received == Decimal("20.00")
    assert transactions.require_active().amount_received == Decimal("20.00")


def test_eject_returns_inserted_amount_and_retry_resets_balance() -> None:
    transactions, controller = create_payment_controller()

    controller.start()
    controller.insert_cash(Decimal("5.00"))
    returned = controller.eject()

    assert returned.event_type is PaymentEventType.EJECTED
    assert returned.returned_amount == Decimal("5.00")
    assert transactions.require_active().state is KioskState.PRICE_PROCESSING
    assert transactions.require_active().amount_received == Decimal("0.00")

    controller.start()
    assert transactions.require_active().state is KioskState.PAYMENT
    assert controller.snapshot().amount_inserted == Decimal("0.00")


def test_cancel_after_eject_resets_transaction() -> None:
    transactions, controller = create_payment_controller()

    controller.start()
    controller.insert_cash(Decimal("5.00"))
    controller.eject()
    cancelled = controller.cancel()

    assert cancelled.event_type is PaymentEventType.SESSION_RESET
    assert transactions.current is None


def test_eject_without_cash_cancels_transaction() -> None:
    transactions, controller = create_payment_controller()

    controller.start()
    cancelled = controller.eject()

    assert cancelled.event_type is PaymentEventType.EJECTED
    assert cancelled.returned_amount == Decimal("0.00")
    assert transactions.current is None
````

## File: tests/integration/test_print_flow.py
````python
from pathlib import Path

from app.core.transaction.manager import TransactionManager
from app.modules.printing.controller import PrintingController
from app.modules.printing.hardware.mock import MockPrinterHardware
from app.modules.printing.models import PrintOptions
from app.modules.printing.service import PrintingService


def test_mock_print_reports_completed(tmp_path: Path) -> None:
    document = tmp_path / "document.pdf"
    document.write_bytes(b"%PDF")
    transactions = TransactionManager()
    transactions.create()
    controller = PrintingController(transactions, PrintingService(MockPrinterHardware()))
    status = controller.print_document(document, PrintOptions(page_numbers=(1,)))
    assert status.status == "completed"
````

## File: tests/unit/test_usb_preview.py
````python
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
````

## File: tests/unit/test_usb_retrieval.py
````python
import json
from pathlib import Path

import pytest

from app.config.settings import KioskSettings
from app.hardware.usb.interface import USBHardwareInterface
from app.modules.retrieval.usb.service import USBRetrievalService
from app.ui.web_bridge import KioskBridge


class StubUSBHardware(USBHardwareInterface):
    def __init__(self, devices: list[Path], volume_label: str = "") -> None:
        self.devices = devices
        self.volume_label = volume_label

    def list_devices(self) -> list[Path]:
        return self.devices

    def get_volume_label(self, root: Path) -> str:
        return self.volume_label


def test_usb_drive_response_includes_volume_label(tmp_path: Path) -> None:
    usb_root = tmp_path / "usb"
    usb_root.mkdir()
    bridge = KioskBridge(
        KioskSettings(temp_directory=tmp_path, payment_adapter="mock")
    )
    bridge.usb = USBRetrievalService(
        StubUSBHardware([usb_root], volume_label="KINGSTON")
    )

    result = json.loads(bridge.listUsbDrives())

    assert result == {
        "drives": [{"path": str(usb_root), "name": "KINGSTON"}],
        "error": None,
    }

def test_list_entries_shows_directories_and_supported_documents(tmp_path: Path) -> None:
    usb_root = tmp_path / "usb"
    usb_root.mkdir()
    (usb_root / "Letters").mkdir()
    (usb_root / "report.PDF").touch()
    (usb_root / "notes.docx").touch()
    (usb_root / "photo.jpg").touch()
    (usb_root / "archive.zip").touch()

    service = USBRetrievalService(StubUSBHardware([usb_root]))

    entries = service.list_entries(usb_root)

    assert [(entry.name, entry.is_directory) for entry in entries] == [
        ("Letters", True),
        ("notes.docx", False),
        ("report.PDF", False),
    ]


def test_list_entries_rejects_paths_outside_connected_usb(tmp_path: Path) -> None:
    usb_root = tmp_path / "usb"
    usb_root.mkdir()
    outside = tmp_path / "private"
    outside.mkdir()
    service = USBRetrievalService(StubUSBHardware([usb_root]))

    with pytest.raises(ValueError, match="not on a connected USB drive"):
        service.list_entries(outside)


def test_list_entries_requires_directory(tmp_path: Path) -> None:
    usb_root = tmp_path / "usb"
    usb_root.mkdir()
    file_path = usb_root / "document.pdf"
    file_path.touch()
    service = USBRetrievalService(StubUSBHardware([usb_root]))

    with pytest.raises(NotADirectoryError):
        service.list_entries(file_path)
````

## File: PROJECT_STRUCTURE.md
````markdown
# Project Structure

This guide explains where to find the main parts of the Self-Service Printer Kiosk project.

## Top-Level Folder

```text
Self Service Printer Kiosk/
├── app/                         Python application source
├── deploy/                      Windows deployment configuration
├── docs/                        Architecture and operation documentation
├── scripts/                     Maintenance and build scripts
├── tests/                       Automated tests
├── Python Kiosk Demo Price Analyzer/
│                                Original PDF price analyzer demo
├── pyproject.toml               Project dependencies and Python settings
├── README.md                    Quick project overview
└── PROJECT_STRUCTURE.md         This navigation guide
```

## Application Entry Point

| Path | Purpose |
|---|---|
| `app/main.py` | Starts the application. |
| `app/application.py` | Creates the Qt application and main kiosk window. |
| `app/ui/main_window.py` | Displays the Qt desktop window and embedded web interface. |
| `app/ui/web_bridge.py` | Connects JavaScript with Python backend objects. |

## Main Application Files

```text
app/
├── main.py
├── application.py
├── config/                      Settings and hardware configuration
├── core/                        State, transaction, events, and errors
├── document_processing/         PDF and image document analysis
├── hardware/                    Shared hardware interfaces
├── modules/                     Main kiosk feature modules
├── services/                    Logging, recovery, idle, and health services
├── storage/                     Temporary files and session cleanup
└── ui/                          Desktop window and web interface
```

## Configuration

The `app/config/` folder contains application settings.

| File | Purpose |
|---|---|
| `app/config/settings.py` | Loads environment and application settings. |
| `app/config/kiosk.yaml` | Fullscreen, timeout, and document rules. |
| `app/config/pricing.yaml` | Printing and color-price configuration. |
| `app/config/hardware.yaml` | Enables devices and selects hardware adapters. |

## Core Application Logic

The `app/core/` folder contains behavior shared by every kiosk module.

| Folder | Purpose |
|---|---|
| `app/core/state_machine/` | Controls allowed kiosk workflow transitions. |
| `app/core/transaction/` | Stores the active customer's session data. |
| `app/core/events/` | Provides application event communication. |
| `app/core/errors/` | Defines and handles application errors. |

Typical workflow:

```text
Selection
  -> Document Retrieval
  -> Price Processing
  -> Payment
  -> Printing
  -> Completion
```

## Document Processing

The `app/document_processing/` folder contains file-analysis code.

- `pdf/analyzer.py` validates and analyzes PDF pages.
- `pdf/validator.py` checks file type, existence, and maximum size.
- `models.py` defines the data returned for each analyzed page.
- `image/` is reserved for future image processing features.

This folder is used by the pricing module and should not contain kiosk screen or hardware code.

## Feature Modules

The `app/modules/` folder contains the main product features.

### Selection

`app/modules/selection/`

Handles the initial USB, Bluetooth, and scan choices.

### Retrieval

`app/modules/retrieval/`

Contains document retrieval implementations:

| Folder | Purpose |
|---|---|
| `usb/` | Lists and retrieves files from USB storage. |
| `bluetooth/` | Windows Bluetooth OPP receiver, OBEX handling, and kiosk UI. |
| `scan/` | Placeholder for scanner communication. |

`models.py` defines a retrieved document. `service.py` contains shared retrieval behavior.

### Pricing

`app/modules/pricing/`

Contains:

- `rules.py` - B&W and color page pricing rules
- `calculator.py` - Calculates the final document price
- `models.py` - Pricing result data
- `controller.py` - Connects document analysis to transaction data
- `ui/` - Price summary and detailed breakdown resources

The demo pricing and PDF code patterns are implemented here and under `app/document_processing/`.

### Payment

`app/modules/payment/`

Contains:

- `controller.py` - Updates payment transaction state
- `service.py` - Processes payment business rules
- `models.py` - Payment event data
- `hardware/interface.py` - Required payment-device methods
- `hardware/mock.py` - Safe placeholder payment implementation
- `hardware/factory.py` - Creates the selected payment implementation
- `ui/` - Payment screen resources

Real payment device protocol code should be added through a concrete implementation of the hardware interface.

### Printing

`app/modules/printing/`

Contains:

- `controller.py` - Updates print status in the transaction
- `service.py` - Submits print jobs
- `models.py` - Print status data
- `hardware/interface.py` - Required printer methods
- `hardware/mock.py` - Safe placeholder printer implementation
- `hardware/factory.py` - Creates the selected printer implementation
- `ui/` - Preview, queue, and thank-you screen resources

Real printer SDK or protocol code should be added behind the printer interface.

## Hardware Abstraction

The `app/hardware/` folder contains common hardware contracts:

| Folder | Purpose |
|---|---|
| `usb/interface.py` | USB hardware contract |
| `bluetooth/interface.py` | Bluetooth hardware contract |
| `scanner/interface.py` | Scanner hardware contract |
| `payment/interface.py` | Payment hardware contract |
| `printer/interface.py` | Printer hardware contract |
| `registry.py` | Stores registered hardware implementations |

Concrete vendor implementations should remain isolated from UI and business modules.

## Frontend Files

The `app/ui/` folder contains the embedded kiosk interface.

```text
app/ui/
├── main_window.py
├── web_bridge.py
├── navigation.py
├── templates/
│   └── index.html
└── assets/
    ├── css/
    │   ├── base.css
    │   ├── components.css
    │   └── kiosk.css
    └── js/
        ├── common.js
        ├── webchannel.js
        └── router.js
```

- `templates/index.html` is the main kiosk web page.
- `assets/css/` controls layout and touch-friendly kiosk styling.
- `assets/js/` controls frontend navigation and Qt WebChannel communication.

## Storage and Services

| Folder | Purpose |
|---|---|
| `app/storage/` | Creates and cleans transaction temporary directories and audit files. |
| `app/services/logging.py` | Configures application logs. |
| `app/services/idle_monitor.py` | Tracks kiosk inactivity. |
| `app/services/recovery.py` | Cleans stale session data during recovery. |
| `app/services/health_check.py` | Performs startup health reporting. |

Logs are normally written under `logs/kiosk.log`.

## Tests

The `tests/` folder separates test types.

| Folder | Purpose |
|---|---|
| `tests/unit/` | Tests individual functions and classes. |
| `tests/integration/` | Tests document, payment, and printing workflows. |
| `tests/hardware/` | Reserved for real or simulated device tests. |
| `tests/fixtures/` | Reserved for PDF, image, and hardware test data. |

Run tests after installing development dependencies:

```powershell
python -m pip install -e ".[dev]"
python -m pytest
```

## Scripts

The `scripts/` folder contains maintenance utilities.

| File | Purpose |
|---|---|
| `build_windows.py` | Builds a Windows executable with PyInstaller. |
| `diagnose_kiosk.py` | Prints basic runtime information. |
| `collect_diagnostics.py` | Records a startup health event. |
| `reset_kiosk.py` | Removes stale session directories. |

## Deployment

The `deploy/` folder contains Windows deployment files.

- `scripts/build_windows.py` builds the PyInstaller desktop app and packages it as an MSIX with Bluetooth RFCOMM capability.
- `deploy/windows/Package.appxmanifest` declares the MSIX identity, full-trust desktop process, and Bluetooth OPP capability.
- `deploy/windows/install.ps1` installs a signed MSIX package.
- `deploy/windows/kiosk_task.xml` is a starting Windows Task Scheduler template.
- `deploy/environment/kiosk.env.example` shows environment setting examples.

## Documentation

The `docs/` folder contains operational documentation:

- `architecture.md` - Application architecture summary
- `hardware-integration.md` - Hardware adapter guidance
- `transaction-lifecycle.md` - Transaction workflow
- `deployment.md` - Windows deployment guidance
- `troubleshooting.md` - Common troubleshooting steps

## Original Demo

`Python Kiosk Demo Price Analyzer/` is the original reference project. It contains:

- `main.py` - Original demo menu and flow
- `pdf_analyzer.py` - Original PDF page analysis
- `pricing.py` - Original B&W and color pricing rules
- `requirements.txt` - Demo-only dependencies
- `uploads/` - Sample PDF documents

The demo is a reference source; the modular implementation should be maintained in `app/`.
````

## File: app/core/transaction/models.py
````python
from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path
from uuid import UUID

from app.core.state_machine.states import KioskState


@dataclass
class Transaction:
    session_id: UUID
    state: KioskState = KioskState.SELECTION
    document_path: Path | None = None
    document_name: str | None = None
    original_printing_cost: Decimal = Decimal("0.00")
    rounding_adjustment: Decimal = Decimal("0.00")
    amount_due: Decimal = Decimal("0.00")
    amount_received: Decimal = Decimal("0.00")
    payment_status: str = "not_started"
    print_status: str = "not_started"
    print_job_token: str | None = None
    printer_issue_code: str | None = None
    printer_issue_logged: bool = False
    sale_recorded: bool = False
    csv_recorded: bool = False
    artifacts: dict[str, object] = field(default_factory=dict)
````

## File: app/hardware/payment/interface.py
````python
from abc import ABC, abstractmethod
from decimal import Decimal

from app.core.errors.exceptions import HardwareError
from app.modules.payment.models import PaymentEvent


class PaymentHardwareInterface(ABC):
    @property
    def supports_simulation(self) -> bool:
        return False

    @property
    def supports_cash_return(self) -> bool:
        return False

    @abstractmethod
    def start_payment(self, amount_due: Decimal) -> None:
        """Enable the acceptor for a new payment session."""

    @abstractmethod
    def eject(self) -> None:
        """Return uncommitted cash when the physical eject trigger is used."""

    @abstractmethod
    def abort_payment(self) -> None:
        """Abort and return any uncommitted cash."""

    @abstractmethod
    def confirm_payment(self) -> None:
        """Lock the accepted payment so it cannot be returned."""

    @abstractmethod
    def reset_session(self) -> None:
        """Clear device state after cancellation or completion."""

    @abstractmethod
    def poll_event(self) -> PaymentEvent | None:
        """Return one pending cash-insertion or physical-eject event."""

    def simulate_cash_insertion(self, denomination: Decimal) -> PaymentEvent:
        raise HardwareError("Cash insertion simulation is not available for this payment adapter.")
````

## File: app/modules/payment/hardware/esp32_coin.py
````python
import logging
import subprocess
import sys
import time
from collections import deque
from datetime import datetime
from decimal import Decimal

import serial
from serial.tools import list_ports

from app.core.errors.exceptions import HardwareError
from app.modules.payment.hardware.interface import PaymentHardwareInterface
from app.modules.payment.models import PaymentEvent, PaymentEventType

logger = logging.getLogger(__name__)

PAYMENT_UNAVAILABLE_MESSAGE = "Payment System Unavailable. Please contact the kiosk attendant."
RECONNECT_INTERVAL_SECONDS = 3
INITIALIZATION_TIMEOUT_SECONDS = 10
MAX_RESET_ATTEMPTS = 3
MPREMOTE_TIMEOUT_SECONDS = 15
_USB_SERIAL_VIDS = frozenset({0x0403, 0x067B, 0x10C4, 0x1A86, 0x303A})
_USB_SERIAL_DESCRIPTORS = (
    "USB-SERIAL",
    "CH340",
    "CP210",
    "ESP32",
    "ESPRESSIF",
    "FTDI",
    "SILICON LABS",
)


class Esp32CoinPaymentHardware(PaymentHardwareInterface):
    def __init__(self, port: str = "COM3", baudrate: int = 115200) -> None:
        self.configured_port = port
        self.port = port
        self.baudrate = baudrate
        self._serial: serial.Serial | None = None
        self._amount_due = Decimal("0.00")
        self._amount_received = Decimal("0.00")
        self._active = False
        self._locked = False
        self._buffer = bytearray()
        self._pending_events: deque[PaymentEvent] = deque()
        self._next_connection_attempt = 0.0
        self._connection_error: str | None = None
        self._ready = False
        self._phase = "initializing"
        self._initialization_deadline = 0.0
        self._connection_search_deadline = 0.0
        self._reset_attempts = 0

    @property
    def supports_cash_return(self) -> bool:
        return False

    @property
    def connected(self) -> bool:
        return self._serial is not None and self._ready

    @property
    def connection_status(self) -> dict[str, object]:
        if self.connected:
            phase = "ready"
            message = "Payment system ready."
        elif self._phase == "preparing":
            phase = "preparing"
            message = "Preparing coin detection..."
        elif self._phase == "unavailable":
            phase = "unavailable"
            message = PAYMENT_UNAVAILABLE_MESSAGE
        elif self._phase == "initializing":
            phase = "initializing"
            message = "Initializing payment system..."
        else:
            phase = "connecting"
            message = "Connecting to ESP32..."
        return {
            "available": self.connected,
            "port": self.port if self.connected else None,
            "phase": phase,
            "message": message,
        }

    def start_monitoring(self) -> None:
        self._phase = "connecting"
        self._connection_search_deadline = (
            time.monotonic() + INITIALIZATION_TIMEOUT_SECONDS
        )
        self.monitor_connection()

    def stop_monitoring(self) -> None:
        self.reset_session()
        self._close_serial()
        self._ready = False
        self._phase = "unavailable"
        logger.info("ESP32 coin reader monitoring stopped")

    def monitor_connection(self) -> None:
        if self._serial is not None:
            self._read_available()
            if (
                self._serial is not None
                and not self._ready
                and time.monotonic() >= self._initialization_deadline
            ):
                self._handle_initialization_timeout()
            return
        now = time.monotonic()
        if (
            self._phase == "connecting"
            and self._connection_search_deadline
            and now >= self._connection_search_deadline
        ):
            self._phase = "unavailable"
        if now >= self._next_connection_attempt:
            self._connect()

    def start_payment(self, amount_due: Decimal) -> None:
        if amount_due <= 0:
            raise ValueError("The required payment amount must be greater than zero.")

        self.monitor_connection()
        if not self.connected:
            raise HardwareError(PAYMENT_UNAVAILABLE_MESSAGE)

        self.reset_session()
        self._amount_due = amount_due
        self._active = True

    def eject(self) -> None:
        self._ensure_unlocked()
        self.reset_session()

    def abort_payment(self) -> None:
        self._ensure_unlocked()
        self.reset_session()

    def confirm_payment(self) -> None:
        if not self._active:
            raise ValueError("There is no active payment session.")
        if self._serial is None:
            raise HardwareError(PAYMENT_UNAVAILABLE_MESSAGE)
        if self._amount_received < self._amount_due:
            raise ValueError("The required amount has not been inserted.")
        try:
            bytes_waiting = self._serial.in_waiting
        except (serial.SerialException, OSError, ValueError) as error:
            self._handle_connection_error(error)
            raise HardwareError(PAYMENT_UNAVAILABLE_MESSAGE) from error
        if bytes_waiting or self._buffer or self._pending_events:
            raise HardwareError("Payment status is updating. Please wait and try again.")

        self._locked = True
        self._active = False
        self._buffer.clear()
        self._pending_events.clear()

    def reset_session(self) -> None:
        self._active = False
        self._locked = False
        self._amount_due = Decimal("0.00")
        self._amount_received = Decimal("0.00")
        self._buffer.clear()
        self._pending_events.clear()

    def poll_event(self) -> PaymentEvent | None:
        self.monitor_connection()
        if self._pending_events:
            return self._pending_events.popleft()
        if self._serial is None:
            raise HardwareError(PAYMENT_UNAVAILABLE_MESSAGE)
        return None

    def _connect(self) -> None:
        errors: list[str] = []
        try:
            candidates = self._candidate_ports()
        except (serial.SerialException, OSError, ValueError) as error:
            candidates = []
            errors.append(f"Could not enumerate serial ports: {error}")
            logger.warning("Could not enumerate ESP32 serial ports: %s", error)
        self._next_connection_attempt = time.monotonic() + RECONNECT_INTERVAL_SECONDS
        for port in candidates:
            if self._reset_attempts >= MAX_RESET_ATTEMPTS:
                self._phase = "unavailable"
                logger.error(
                    "ESP32 initialization stopped after %s reset attempts at=%s",
                    self._reset_attempts,
                    _timestamp(),
                )
                return
            logger.info(
                "Attempting ESP32 coin reader connection on %s at %s baud at=%s",
                port,
                self.baudrate,
                _timestamp(),
            )
            try:
                self._run_mpremote_reset(port)
            except (
                HardwareError,
                OSError,
                subprocess.SubprocessError,
                ValueError,
            ) as error:
                errors.append(f"{port}: {error}")
                self._connection_error = str(error)
                logger.error(
                    "ESP32 mpremote reset failed on %s at=%s: %s",
                    port,
                    _timestamp(),
                    error,
                )
                continue
            try:
                connection = serial.Serial(port, self.baudrate, timeout=0)
            except (serial.SerialException, OSError, ValueError) as error:
                errors.append(f"{port}: {error}")
                continue

            self._serial = connection
            self.port = port
            self._connection_error = None
            self._phase = "preparing"
            self._reset_attempts += 1
            self._initialization_deadline = (
                time.monotonic() + INITIALIZATION_TIMEOUT_SECONDS
            )
            self._buffer.clear()
            logger.info(
                "ESP32 mpremote reset completed on %s attempt=%s at=%s",
                port,
                self._reset_attempts,
                _timestamp(),
            )
            self._next_connection_attempt = 0.0
            logger.info(
                "ESP32 coin reader serial port opened on %s; waiting for firmware READY at=%s",
                port,
                _timestamp(),
            )
            self._read_available()
            return

        if not candidates:
            errors.append("No configured or supported USB serial port was found.")
        self._connection_error = "; ".join(errors)
        if self._reset_attempts >= MAX_RESET_ATTEMPTS:
            self._phase = "unavailable"
            self._next_connection_attempt = float("inf")
        elif (
            self._connection_search_deadline
            and time.monotonic() >= self._connection_search_deadline
        ):
            self._phase = "unavailable"
        else:
            self._phase = "connecting"
        logger.warning(
            "ESP32 coin reader unavailable at=%s; retrying in %s seconds: %s",
            _timestamp(),
            RECONNECT_INTERVAL_SECONDS,
            self._connection_error,
        )

    @staticmethod
    def _run_mpremote_reset(port: str) -> None:
        command = ["mpremote", "connect", port, "reset"]
        if getattr(sys, "frozen", False):
            from mpremote.main import main as mpremote_main

            previous_argv = sys.argv
            sys.argv = command
            try:
                result = mpremote_main()
            except SystemExit as error:
                result = error.code
            finally:
                sys.argv = previous_argv
            if result not in (None, 0):
                raise HardwareError(
                    f"mpremote reset returned exit code {result}."
                )
            return

        completed = subprocess.run(
            [sys.executable, "-m", *command],
            capture_output=True,
            check=False,
            text=True,
            timeout=MPREMOTE_TIMEOUT_SECONDS,
        )
        if completed.returncode:
            detail = (completed.stderr or completed.stdout).strip()
            raise HardwareError(
                f"mpremote reset returned exit code {completed.returncode}: "
                f"{detail or 'no details provided'}"
            )

    def _candidate_ports(self) -> list[str]:
        ports = list(list_ports.comports())
        available = {item.device.casefold(): item for item in ports}
        candidates: list[str] = []
        configured = self.configured_port.strip()
        for preferred in (self.port, configured):
            if (
                preferred
                and preferred.casefold() != "auto"
                and (not ports or preferred.casefold() in available)
            ):
                candidates.append(preferred)

        for item in ports:
            if self._is_supported_usb_serial(item):
                candidates.append(item.device)

        if not candidates and configured and configured.casefold() != "auto":
            candidates.append(configured)
        return list(dict.fromkeys(candidates))

    @staticmethod
    def _is_supported_usb_serial(port: object) -> bool:
        vendor_id = getattr(port, "vid", None)
        if vendor_id in _USB_SERIAL_VIDS:
            return True
        descriptors = " ".join(
            str(getattr(port, attribute, "") or "")
            for attribute in ("description", "manufacturer", "hwid")
        ).upper()
        return any(marker in descriptors for marker in _USB_SERIAL_DESCRIPTORS)

    def _read_available(self) -> None:
        connection = self._serial
        if connection is None:
            return
        try:
            available = connection.in_waiting
            if available:
                self._buffer.extend(connection.read(available))
        except (serial.SerialException, OSError, ValueError) as error:
            self._handle_connection_error(error)
            return

        while b"\n" in self._buffer:
            line, _, remainder = self._buffer.partition(b"\n")
            self._buffer = bytearray(remainder)
            try:
                self._process_line(line.decode("utf-8", errors="ignore").strip())
            except HardwareError as error:
                self._handle_connection_error(error)
                return

    def _process_line(self, line: str) -> None:
        if not line:
            return
        if line.casefold() in {"ready", "esp32: ready"}:
            self._ready = True
            self._phase = "ready"
            self._reset_attempts = 0
            self._next_connection_attempt = 0.0
            logger.info(
                "ESP32 coin reader reported READY on %s at=%s",
                self.port,
                _timestamp(),
            )
            return
        if not line.startswith("COIN:"):
            logger.info("ESP32 coin selector: %s", line)
            return

        if not self._ready:
            logger.warning("Ignoring ESP32 coin event before READY confirmation")
            return
        value_text = line.partition(":")[2].strip()
        try:
            value = int(value_text)
        except ValueError as error:
            raise HardwareError(
                f"The ESP32 sent an invalid coin value: {value_text!r}."
            ) from error
        if value <= 0:
            raise HardwareError(f"The ESP32 sent a non-positive coin value: {value}.")
        if not self._active:
            logger.warning("Ignoring ESP32 coin event outside an active payment session")
            return

        denomination = Decimal(value)
        self._amount_received += denomination
        ready = self._amount_received >= self._amount_due
        self._pending_events.append(
            PaymentEvent(
                status="ready" if ready else "collecting",
                amount_received=self._amount_received,
                message="Required amount reached." if ready else "Coin accepted.",
                event_type=PaymentEventType.CASH_INSERTED,
                amount=denomination,
            )
        )

    def _handle_connection_error(self, error: Exception) -> None:
        port = self.port
        was_ready = self._ready
        self._close_serial()
        self._ready = False
        self._buffer.clear()
        self._connection_error = str(error)
        self._next_connection_attempt = time.monotonic() + RECONNECT_INTERVAL_SECONDS
        self._phase = "connecting"
        if was_ready:
            self._reset_attempts = 0
        logger.error(
            "ESP32 coin reader disconnected on %s at=%s; retrying in %s seconds: %s",
            port,
            _timestamp(),
            RECONNECT_INTERVAL_SECONDS,
            error,
        )

    def _handle_initialization_timeout(self) -> None:
        port = self.port
        self._close_serial()
        self._ready = False
        self._buffer.clear()
        if self._reset_attempts >= MAX_RESET_ATTEMPTS:
            self._phase = "unavailable"
            self._next_connection_attempt = float("inf")
        else:
            self._phase = "connecting"
            self._next_connection_attempt = (
                time.monotonic() + RECONNECT_INTERVAL_SECONDS
            )
        logger.error(
            "ESP32 initialization timed out waiting for READY on %s "
            "attempt=%s at=%s",
            port,
            self._reset_attempts,
            _timestamp(),
        )

    def _close_serial(self) -> None:
        connection = self._serial
        self._serial = None
        if connection is None:
            return
        try:
            connection.close()
        except (serial.SerialException, OSError, ValueError):
            logger.exception("Could not close ESP32 coin reader on %s", self.port)

    def _ensure_unlocked(self) -> None:
        if self._locked:
            raise ValueError("Confirmed payment cannot be ejected or aborted.")


def _timestamp() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")
````

## File: app/modules/payment/hardware/mock.py
````python
from decimal import Decimal

from app.modules.payment.hardware.interface import PaymentHardwareInterface
from app.modules.payment.models import PaymentEvent, PaymentEventType

_SUPPORTED_DENOMINATIONS = frozenset(
    Decimal(value) for value in ("1", "5", "10", "20", "50", "100", "200", "500", "1000")
)


class MockPaymentHardware(PaymentHardwareInterface):
    def __init__(self) -> None:
        self._amount_due = Decimal("0.00")
        self._amount_received = Decimal("0.00")
        self._active = False
        self._locked = False

    @property
    def supports_cash_return(self) -> bool:
        return True

    def start_payment(self, amount_due: Decimal) -> None:
        if amount_due <= 0:
            raise ValueError("The required payment amount must be greater than zero.")
        self.reset_session()
        self._amount_due = amount_due
        self._active = True

    def abort_payment(self) -> None:
        self._ensure_unlocked()
        self._active = False

    def eject(self) -> None:
        self._ensure_unlocked()
        self._active = False

    def confirm_payment(self) -> None:
        if not self._active:
            raise ValueError("There is no active payment session.")
        if self._amount_received < self._amount_due:
            raise ValueError("The required amount has not been inserted.")
        self._locked = True
        self._active = False

    def reset_session(self) -> None:
        self._amount_due = Decimal("0.00")
        self._amount_received = Decimal("0.00")
        self._active = False
        self._locked = False

    def poll_event(self) -> PaymentEvent | None:
        return None

    def simulate_cash_insertion(self, denomination: Decimal) -> PaymentEvent:
        if not self._active or self._locked:
            raise ValueError("There is no active payment session.")
        if denomination not in _SUPPORTED_DENOMINATIONS:
            raise ValueError("Choose a supported peso denomination.")

        self._amount_received += denomination
        ready = self._amount_received >= self._amount_due
        return PaymentEvent(
            status="ready" if ready else "collecting",
            amount_received=self._amount_received,
            message="Required amount reached." if ready else "Cash accepted.",
            event_type=PaymentEventType.CASH_INSERTED,
            amount=denomination,
        )

    def _ensure_unlocked(self) -> None:
        if self._locked:
            raise ValueError("Confirmed payment cannot be ejected or aborted.")
````

## File: app/modules/payment/controller.py
````python
from decimal import Decimal

from app.core.errors.exceptions import HardwareError
from app.core.state_machine.states import KioskState
from app.core.transaction.manager import TransactionManager
from app.modules.payment.models import PaymentEvent, PaymentEventType, PaymentSnapshot
from app.modules.payment.service import PaymentService


class PaymentController:
    def __init__(self, transactions: TransactionManager, service: PaymentService) -> None:
        self.transactions = transactions
        self.service = service

    def start(self) -> PaymentEvent:
        transaction = self.transactions.require_active()
        if transaction.state is not KioskState.PRICE_PROCESSING:
            raise ValueError("A priced document is required before payment can start.")
        if transaction.amount_due <= 0:
            raise ValueError("The required payment amount must be greater than zero.")

        transaction.amount_received = Decimal("0.00")
        transaction.payment_status = "collecting"
        try:
            self.service.start(transaction.amount_due)
        except (HardwareError, ValueError):
            transaction.payment_status = "failed"
            self.service.reset()
            raise

        self.transactions.transition(KioskState.PAYMENT)
        return PaymentEvent(
            status="collecting",
            message="Insert cash or use the physical eject trigger.",
            event_type=PaymentEventType.SESSION_STARTED,
        )

    def handle_event(self, event: PaymentEvent) -> PaymentEvent:
        if event.event_type is PaymentEventType.CASH_INSERTED:
            transaction = self.transactions.require_active()
            if transaction.state is not KioskState.PAYMENT:
                raise ValueError("There is no active payment session.")
            if event.amount <= 0:
                raise ValueError("Inserted cash must have a positive denomination.")

            transaction.amount_received += event.amount
            transaction.payment_status = (
                "ready" if transaction.amount_received >= transaction.amount_due else "collecting"
            )
            return PaymentEvent(
                status=transaction.payment_status,
                amount_received=transaction.amount_received,
                message=event.message,
                event_type=PaymentEventType.CASH_INSERTED,
                amount=event.amount,
            )

        if event.event_type is PaymentEventType.EJECTED:
            return self.eject(hardware_triggered=True)

        transaction = self.transactions.require_active()
        transaction.amount_received = event.amount_received
        transaction.payment_status = event.status
        return self.service.process_event(event)

    def insert_cash(self, denomination: Decimal) -> PaymentEvent:
        transaction = self.transactions.require_active()
        if transaction.state is not KioskState.PAYMENT:
            raise ValueError("There is no active payment session.")
        event = self.service.simulate_cash_insertion(denomination)
        return self.handle_event(event)

    def poll_events(self) -> list[PaymentEvent]:
        events = []
        while (event := self.service.poll_event()) is not None:
            events.append(self.handle_event(event))
        return events

    def eject(self, hardware_triggered: bool = False) -> PaymentEvent:
        transaction = self.transactions.require_active()
        if transaction.state is not KioskState.PAYMENT:
            raise ValueError("There is no active payment session.")

        if not self.service.supports_cash_return:
            accepted_amount = transaction.amount_received
            self.service.abort()
            transaction.amount_received = Decimal("0.00")
            transaction.payment_status = "cancelled"
            self.transactions.transition(KioskState.PRICE_PROCESSING)
            self.transactions.reset()
            return PaymentEvent(
                status="cancelled",
                message=self._cancellation_message(accepted_amount),
                event_type=PaymentEventType.EJECTED,
            )

        returned_amount = transaction.amount_received
        if hardware_triggered:
            self.service.reset()
        else:
            self.service.eject()
        transaction.amount_received = Decimal("0.00")
        transaction.payment_status = "ejected" if returned_amount > 0 else "cancelled"
        self.transactions.transition(KioskState.PRICE_PROCESSING)

        event = PaymentEvent(
            status=transaction.payment_status,
            message=(
                f"Returning ₱{returned_amount:.2f}."
                if returned_amount > 0
                else "Payment cancelled. No cash was inserted."
            ),
            event_type=PaymentEventType.EJECTED,
            returned_amount=returned_amount,
        )
        if returned_amount == 0:
            self.transactions.reset()
        return event

    def cancel(self) -> PaymentEvent:
        transaction = self.transactions.require_active()
        if transaction.state not in {KioskState.PAYMENT, KioskState.PRICE_PROCESSING}:
            raise ValueError("This transaction cannot be cancelled from its current state.")

        accepted_amount = transaction.amount_received
        self.service.abort()
        if transaction.state is KioskState.PAYMENT:
            self.transactions.transition(KioskState.PRICE_PROCESSING)
        transaction.amount_received = Decimal("0.00")
        transaction.payment_status = "cancelled"
        self.transactions.reset()
        returned_amount = (
            accepted_amount if self.service.supports_cash_return else Decimal("0.00")
        )
        return PaymentEvent(
            status="cancelled",
            message=(
                f"Returning ₱{returned_amount:.2f}."
                if returned_amount > 0
                else self._cancellation_message(accepted_amount)
            ),
            event_type=PaymentEventType.SESSION_RESET,
            returned_amount=returned_amount,
        )

    def _cancellation_message(self, accepted_amount: Decimal) -> str:
        if accepted_amount > 0:
            return f"Payment cancelled. ₱{accepted_amount:.2f} in accepted coins cannot be refunded."
        return "Transaction cancelled. No cash was inserted."

    def confirm(self) -> PaymentEvent:
        transaction = self.transactions.require_active()
        if transaction.state is not KioskState.PAYMENT:
            raise ValueError("There is no active payment session.")
        if transaction.amount_received < transaction.amount_due:
            raise ValueError("Insert the required amount before confirming payment.")

        self.service.confirm()
        transaction.payment_status = "confirmed"
        self.transactions.transition(KioskState.PRINTING)
        return PaymentEvent(
            status="confirmed",
            amount_received=transaction.amount_received,
            message="Payment confirmed. It can no longer be returned.",
            event_type=PaymentEventType.PAYMENT_CONFIRMED,
        )

    def snapshot(self) -> PaymentSnapshot:
        transaction = self.transactions.require_active()
        remaining_amount = max(
            Decimal("0.00"),
            transaction.amount_due - transaction.amount_received,
        )
        return PaymentSnapshot(
            required_amount=transaction.amount_due,
            amount_inserted=transaction.amount_received,
            remaining_amount=remaining_amount,
            status=transaction.payment_status,
            ready_to_confirm=transaction.amount_received >= transaction.amount_due,
            overpaid=transaction.amount_received > transaction.amount_due,
        )
````

## File: app/modules/payment/service.py
````python
from decimal import Decimal

from app.modules.payment.hardware.interface import PaymentHardwareInterface
from app.modules.payment.models import PaymentEvent


class PaymentService:
    def __init__(self, hardware: PaymentHardwareInterface) -> None:
        self.hardware = hardware

    @property
    def supports_cash_return(self) -> bool:
        return self.hardware.supports_cash_return

    def start(self, amount_due: Decimal) -> None:
        self.hardware.start_payment(amount_due)

    def eject(self) -> None:
        self.hardware.eject()
        self.hardware.reset_session()

    def abort(self) -> None:
        self.hardware.abort_payment()
        self.hardware.reset_session()

    def confirm(self) -> None:
        self.hardware.confirm_payment()

    def reset(self) -> None:
        self.hardware.reset_session()

    def simulate_cash_insertion(self, denomination: Decimal) -> PaymentEvent:
        return self.hardware.simulate_cash_insertion(denomination)

    def poll_event(self) -> PaymentEvent | None:
        return self.hardware.poll_event()

    def process_event(self, event: PaymentEvent) -> PaymentEvent:
        return event
````

## File: app/modules/pricing/controller.py
````python
from collections.abc import Sequence
from pathlib import Path

from app.config.settings import KioskSettings
from app.core.transaction.manager import TransactionManager
from app.document_processing.models import PageAnalysis
from app.document_processing.pdf.analyzer import analyze_pdf
from app.document_processing.pdf.validator import validate_pdf_path
from app.modules.pricing.calculator import calculate_pricing
from app.modules.pricing.models import PricingResult
from app.modules.pricing.rounding import round_to_nearest_half_peso
from app.modules.pricing.summary import PricingSummary, build_pricing_summary


class PricingController:
    def __init__(self, settings: KioskSettings, transactions: TransactionManager) -> None:
        self.settings = settings
        self.transactions = transactions

    def analyze(self, path: Path, document_path: Path | None = None) -> PricingResult:
        validate_pdf_path(path, self.settings.max_document_bytes, self.settings.supported_extensions)
        pages = analyze_pdf(
            path,
            render_dpi=self.settings.render_dpi,
            min_color_saturation=self.settings.min_color_saturation,
            min_color_value=self.settings.min_color_value,
        )
        result = calculate_pricing(pages)
        transaction = self.transactions.require_active()
        transaction.document_path = document_path or path
        transaction.document_name = transaction.document_path.name
        payable_amount = round_to_nearest_half_peso(result.amount_due)
        transaction.original_printing_cost = result.amount_due
        transaction.rounding_adjustment = payable_amount - result.amount_due
        transaction.amount_due = payable_amount
        return result

    def quote(
        self,
        pages: Sequence[PageAnalysis],
        selected_page_numbers: set[int],
        color_mode: str,
    ) -> PricingSummary:
        summary = build_pricing_summary(pages, selected_page_numbers, color_mode)
        transaction = self.transactions.require_active()
        transaction.original_printing_cost = summary.original_total
        transaction.rounding_adjustment = summary.rounding_adjustment
        transaction.amount_due = summary.grand_total
        return summary
````

## File: app/modules/printing/hardware/windows.py
````python
import time
from dataclasses import dataclass
from pathlib import Path
from uuid import uuid4

import pymupdf as fitz
from PySide6.QtCore import QRect, Qt
from PySide6.QtGui import QImage, QPageLayout, QPainter
from PySide6.QtPrintSupport import QPrinter, QPrinterInfo

from app.core.errors.exceptions import HardwareError, PrinterIssueError
from app.modules.printing.hardware.interface import PrinterHardwareInterface
from app.modules.printing.hardware.windows_spooler import (
    read_printer_snapshot,
)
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
    for flag, issue_code in (
        (PRINTER_STATUS_PAPER_JAM, "paper_jam"),
        (PRINTER_STATUS_PAPER_OUT, "paper_out"),
        (PRINTER_STATUS_DOOR_OPEN, "cover_open"),
        (PRINTER_STATUS_OFFLINE | PRINTER_STATUS_NOT_AVAILABLE, "offline"),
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
    ):
        if status & flag:
            return issue_code
    return None


def job_issue_from_status(status: int) -> str | None:
    for flag, issue_code in (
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
    ):
        if status & flag:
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
            self._raise_for_printer_status(target_printer)
            job_token = print_options.job_token or uuid4().hex
            tracked_document_name = f"Kiosk {job_token} | {document.name}"
            printer = QPrinter(QPrinter.PrinterMode.HighResolution)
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
                    raise PrinterIssueError(
                        "print_failed",
                        f"The print job could not be sent to {target_printer}.",
                    )
                if printer.printerState() == QPrinter.PrinterState.Error:
                    raise PrinterIssueError(
                        "print_failed",
                        f"The Windows print queue reported an error for {target_printer}.",
                    )
            except PrinterIssueError:
                raise
            except (OSError, RuntimeError, TypeError, ValueError) as error:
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
            )

        try:
            snapshot = read_printer_snapshot(tracked_job.printer_name)
        except OSError as error:
            raise PrinterIssueError(
                _spooler_error_code(error),
                f"Could not read the Windows print queue: {error}",
            ) from error
        job = next(
            (
                item
                for item in snapshot.jobs
                if item.document_name and job_token in item.document_name
            ),
            None,
        )
        if job is not None:
            tracked_job.last_seen_at = time.monotonic()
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
                    progress=_job_progress(job.pages_printed, job.total_pages),
                    issue_code=issue_code,
                )
            issue_code = printer_issue_from_status(snapshot.printer_status)
            if issue_code:
                return PrintStatus(
                    status="attention_required",
                    progress=_job_progress(job.pages_printed, job.total_pages),
                    issue_code=issue_code,
                )
            return PrintStatus(
                status="submitted",
                progress=_job_progress(job.pages_printed, job.total_pages),
                message="The printer is processing your document.",
                job_token=job_token,
            )

        issue_code = printer_issue_from_status(snapshot.printer_status)
        if issue_code:
            return PrintStatus(
                status="attention_required",
                issue_code=issue_code,
            )
        now = time.monotonic()
        missing_timeout = (
            JOB_DISAPPEAR_TIMEOUT_SECONDS
            if tracked_job.last_seen_at is not None
            else JOB_APPEAR_TIMEOUT_SECONDS
        )
        missing_since = (
            tracked_job.last_seen_at
            if tracked_job.last_seen_at is not None
            else tracked_job.submitted_at
        )
        if (
            now - tracked_job.submitted_at >= JOB_MONITOR_TIMEOUT_SECONDS
            or now - missing_since >= missing_timeout
        ):
            return PrintStatus(
                status="attention_required",
                issue_code="print_failed",
            )
        return PrintStatus(
            status="submitted",
            message="Waiting for the Windows print queue to report job status.",
            job_token=job_token,
        )

    def _target_printer_name(self) -> str:
        available = {info.printerName() for info in QPrinterInfo.availablePrinters()}
        if self.printer_name:
            if self.printer_name not in available:
                raise PrinterIssueError(
                    "offline",
                    f"The configured printer is unavailable: {self.printer_name}",
                )
            return self.printer_name

        default_printer = QPrinterInfo.defaultPrinter().printerName()
        if not default_printer or default_printer not in available:
            raise PrinterIssueError("offline", "No default Windows printer is available.")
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
        issue_code = printer_issue_from_status(snapshot.printer_status)
        if issue_code:
            raise PrinterIssueError(
                issue_code,
                f"Windows printer status is 0x{snapshot.printer_status:08x}.",
            )

    def cancel(self) -> None:
        return


def _job_progress(pages_printed: int, total_pages: int) -> int:
    if total_pages < 1:
        return 0
    return min(99, max(0, round(pages_printed * 100 / total_pages)))


def _spooler_error_code(error: OSError) -> str:
    if error.errno in {2, 1801}:
        return "offline"
    return "not_responding"
````

## File: app/modules/printing/models.py
````python
from dataclasses import dataclass


@dataclass(frozen=True)
class PrintOptions:
    page_numbers: tuple[int, ...] = ()
    orientation: str = "portrait"
    color_mode: str = "color"
    job_token: str | None = None


@dataclass(frozen=True)
class PrintStatus:
    status: str
    progress: int = 0
    message: str = ""
    job_token: str | None = None
    issue_code: str | None = None
````

## File: app/modules/retrieval/usb/preview.py
````python
import base64
import os
import shutil
import subprocess
import tempfile
from collections import OrderedDict
from pathlib import Path

import pymupdf as fitz

from app.modules.retrieval.usb.service import USBRetrievalService

PREVIEWABLE_EXTENSIONS = frozenset({".doc", ".docx", ".pdf"})
PREVIEW_DPI = 96
MAX_CACHED_PREVIEW_PAGES = 8


class DocumentPreviewError(ValueError):
    pass


class PDFPreviewSession:
    def __init__(
        self,
        pdf_path: Path,
        temporary_directory: tempfile.TemporaryDirectory[str] | None = None,
    ) -> None:
        self.pdf_path = Path(pdf_path)
        try:
            self.document = fitz.open(str(self.pdf_path))
        except (fitz.FileDataError, OSError, RuntimeError, ValueError) as error:
            raise DocumentPreviewError(f"Could not open document preview: {error}") from error

        if self.document.needs_pass:
            self.document.close()
            raise DocumentPreviewError("Password-protected documents cannot be previewed.")
        if self.document.page_count == 0:
            self.document.close()
            raise DocumentPreviewError("This document contains no pages.")

        self.temporary_directory = temporary_directory
        self._rendered_pages: OrderedDict[int, str] = OrderedDict()

    @property
    def page_count(self) -> int:
        return self.document.page_count

    def render_page(self, page_index: int) -> str:
        if not 0 <= page_index < self.page_count:
            raise IndexError("Preview page is out of range.")

        cached_image = self._rendered_pages.get(page_index)
        if cached_image is not None:
            self._rendered_pages.move_to_end(page_index)
            return cached_image

        try:
            page = self.document.load_page(page_index)
            pixmap = page.get_pixmap(
                matrix=fitz.Matrix(PREVIEW_DPI / 72, PREVIEW_DPI / 72),
                colorspace=fitz.csRGB,
                alpha=False,
            )
            image = base64.b64encode(pixmap.tobytes("png")).decode("ascii")
        except (RuntimeError, ValueError) as error:
            raise DocumentPreviewError(f"Could not render page {page_index + 1}: {error}") from error

        self._rendered_pages[page_index] = image
        if len(self._rendered_pages) > MAX_CACHED_PREVIEW_PAGES:
            self._rendered_pages.popitem(last=False)
        return image

    def close(self) -> None:
        self.document.close()
        self._rendered_pages.clear()
        if self.temporary_directory is not None:
            self.temporary_directory.cleanup()
            self.temporary_directory = None


class USBDocumentPreviewService:
    def __init__(
        self,
        usb: USBRetrievalService,
        max_document_bytes: int,
    ) -> None:
        self.usb = usb
        self.max_document_bytes = max_document_bytes

    def open(self, path: Path) -> PDFPreviewSession:
        document = self.usb.validate_document(path)
        if document.suffix.lower() not in PREVIEWABLE_EXTENSIONS:
            raise DocumentPreviewError("Preview is available for PDF, DOC, and DOCX files.")
        if document.stat().st_size > self.max_document_bytes:
            raise DocumentPreviewError("This document is too large to preview.")

        temporary_directory = None
        pdf_path = document
        if document.suffix.lower() in {".doc", ".docx"}:
            temporary_directory = tempfile.TemporaryDirectory(prefix="kiosk-preview-")
            pdf_path = Path(temporary_directory.name) / f"{document.stem}.pdf"
            try:
                self._convert_to_pdf(document, pdf_path)
            except (OSError, DocumentPreviewError) as error:
                temporary_directory.cleanup()
                raise DocumentPreviewError(str(error)) from error

        try:
            return PDFPreviewSession(pdf_path, temporary_directory)
        except DocumentPreviewError:
            if temporary_directory is not None:
                temporary_directory.cleanup()
            raise

    def _convert_to_pdf(self, source: Path, destination: Path) -> None:
        libreoffice = self._find_libreoffice()
        word = self._find_word()
        errors = []

        if libreoffice is not None:
            try:
                self._convert_with_libreoffice(libreoffice, source, destination)
                return
            except DocumentPreviewError as error:
                errors.append(str(error))

        if word is not None:
            try:
                self._convert_with_word(source, destination)
                return
            except DocumentPreviewError as error:
                errors.append(str(error))

        if errors:
            raise DocumentPreviewError("Could not convert this document: " + "; ".join(errors))
        raise DocumentPreviewError(
            "Previewing DOC and DOCX files requires LibreOffice or Microsoft Word."
        )

    def _convert_with_libreoffice(
        self,
        executable: Path,
        source: Path,
        destination: Path,
    ) -> None:
        profile = destination.parent / "libreoffice-profile"
        try:
            result = subprocess.run(
                [
                    str(executable),
                    f"-env:UserInstallation={profile.as_uri()}",
                    "--headless",
                    "--convert-to",
                    "pdf",
                    "--outdir",
                    str(destination.parent),
                    str(source),
                ],
                capture_output=True,
                text=True,
                timeout=120,
                check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            raise DocumentPreviewError(f"LibreOffice conversion failed: {error}") from error
        self._check_conversion_result(result, destination, "LibreOffice")

    def _convert_with_word(self, source: Path, destination: Path) -> None:
        powershell = self._find_powershell()
        if powershell is None:
            raise DocumentPreviewError("PowerShell is required to convert DOC/DOCX with Word.")

        script = (
            "$ErrorActionPreference = 'Stop'; "
            "$word = $null; $document = $null; "
            "try { "
            "$word = New-Object -ComObject Word.Application; "
            "$word.Visible = $false; $word.DisplayAlerts = 0; "
            "$word.AutomationSecurity = 3; $word.Options.UpdateLinksAtOpen = $false; "
            "$document = $word.Documents.Open($env:KIOSK_PREVIEW_SOURCE, $false, $true); "
            "$document.ExportAsFixedFormat($env:KIOSK_PREVIEW_OUTPUT, 17); "
            "} finally { "
            "if ($null -ne $document) { $document.Close(0) }; "
            "if ($null -ne $word) { $word.Quit() }; "
            "}"
        )
        environment = os.environ.copy()
        environment["KIOSK_PREVIEW_SOURCE"] = str(source)
        environment["KIOSK_PREVIEW_OUTPUT"] = str(destination)
        try:
            result = subprocess.run(
                [str(powershell), "-NoProfile", "-NonInteractive", "-Command", script],
                capture_output=True,
                text=True,
                timeout=120,
                check=False,
                env=environment,
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            raise DocumentPreviewError(f"Microsoft Word conversion failed: {error}") from error
        self._check_conversion_result(result, destination, "Microsoft Word")

    @staticmethod
    def _check_conversion_result(
        result: subprocess.CompletedProcess[str],
        destination: Path,
        converter: str,
    ) -> None:
        if result.returncode != 0 or not destination.is_file():
            detail = result.stderr.strip() or result.stdout.strip()
            if not detail:
                detail = "The converter did not create a PDF."
            raise DocumentPreviewError(f"{converter} conversion failed: {detail}")

    @staticmethod
    def _find_libreoffice() -> Path | None:
        for command in ("soffice", "soffice.exe"):
            executable = shutil.which(command)
            if executable is not None:
                return Path(executable)

        for root in (
            os.environ.get("PROGRAMFILES"),
            os.environ.get("PROGRAMFILES(X86)"),
            os.environ.get("LOCALAPPDATA"),
        ):
            if root is None:
                continue
            candidates = (
                Path(root) / "LibreOffice" / "program" / "soffice.exe",
                Path(root) / "Programs" / "LibreOffice" / "program" / "soffice.exe",
            )
            for candidate in candidates:
                if candidate.is_file():
                    return candidate
        return None

    @staticmethod
    def _find_word() -> Path | None:
        executable = shutil.which("WINWORD.EXE") or shutil.which("winword")
        if executable is not None:
            return Path(executable)

        office_versions = ("Office16", "Office15", "Office14")
        for root in (
            os.environ.get("PROGRAMFILES"),
            os.environ.get("PROGRAMFILES(X86)"),
        ):
            if root is None:
                continue
            for version in office_versions:
                candidates = (
                    Path(root) / "Microsoft Office" / "root" / version / "WINWORD.EXE",
                    Path(root) / "Microsoft Office" / version / "WINWORD.EXE",
                )
                for candidate in candidates:
                    if candidate.is_file():
                        return candidate
        return None

    @staticmethod
    def _find_powershell() -> Path | None:
        executable = shutil.which("powershell.exe") or shutil.which("powershell")
        if executable is not None:
            return Path(executable)
        system_root = os.environ.get("SystemRoot")
        if system_root is not None:
            candidate = Path(system_root) / "System32" / "WindowsPowerShell" / "v1.0" / "powershell.exe"
            if candidate.is_file():
                return candidate
        return None
````

## File: deploy/environment/kiosk.env.example
````
KIOSK_FULLSCREEN=true
KIOSK_IDLE_TIMEOUT_SECONDS=180
# KIOSK_PAYMENT_ADAPTER=esp32
# KIOSK_COIN_READER_PORT=COM3
# KIOSK_COIN_READER_BAUDRATE=115200
# KIOSK_TEMP_DIRECTORY=C:\KioskData\session_data
# KIOSK_UPLOADS_DIRECTORY=C:\KioskData\uploads
KIOSK_RENDER_DPI=150
````

## File: docs/deployment.md
````markdown
# Windows Deployment

## Build and install

The Windows build is an MSIX-packaged desktop app so Windows can grant the OPP receiver its Bluetooth RFCOMM capability. Build on Windows with Python 3.11 or newer, PyInstaller, and the Windows SDK (including `MakeAppx.exe`):

```powershell
python -m pip install -e ".[build]"
python scripts/build_windows.py
```

The script creates `dist/Kiosk.msix` and an unsigned package stage. Before installing, sign the MSIX with a trusted code-signing certificate whose subject matches `KIOSK_MSIX_PUBLISHER` (default: `CN=Self-Service-Printer-Kiosk`). For a certificate already installed in the current user's certificate store:

```powershell
$env:KIOSK_MSIX_PUBLISHER = "CN=Your Kiosk Publisher"
python scripts/build_windows.py
signtool sign /fd SHA256 /sha1 <certificate-thumbprint> /s My dist\Kiosk.msix
.\deploy\windows\install.ps1
```

The signing certificate must be trusted by the kiosk account. Configure that account to start the installed kiosk app at sign-in. Packaged builds store logs, temporary files, and received uploads under the user's `%LOCALAPPDATA%\SelfServicePrinterKiosk` directory by default. Override paths with the corresponding `KIOSK_*_DIRECTORY` environment variables when needed.

## Hardware

Cash payment uses the ESP32 serial coin selector by default; configure its port and baud rate as described in [hardware integration](./hardware-integration.md). The printer uses the Windows adapter by default. Bluetooth OPP requires a working Bluetooth adapter and one-time pairing as described in [hardware integration](./hardware-integration.md).
````

## File: docs/transaction-lifecycle.md
````markdown
# Transaction Lifecycle

SELECTION -> RETRIEVAL -> PRICE_PROCESSING -> PAYMENT -> PRINTING -> COMPLETION

The transaction manager owns the active session. Temporary document data must be isolated and cleaned after success, cancellation, timeout, or startup recovery.

The selected pages' original printing cost is rounded once to the nearest ₱0.50 using decimal half-up rounding. Each completed print is recorded in `transactions.jsonl` under the session data directory with its original cost, rounding adjustment, final payable amount, and amount received. The kiosk also appends a Microsoft Excel-compatible `transactions.csv` file in the persistent transactions directory (the `KIOSK_TRANSACTIONS_DIRECTORY` setting, defaulting to `transactions` in development or the kiosk's Local App Data directory when packaged). It includes the transaction ID, local date/time, document, page count, print mode, and payable, paid, and change amounts in PHP. Change records the amount actually returned; the current payment flow does not refund overpayment after confirmation. CSV logging occurs when a successfully completed print is finalized; cancelled, failed, and incomplete prints are not included.

On print completion, transaction cancellation, inactivity expiry, or application shutdown, the kiosk closes document previews and removes completed Bluetooth-received files. After an active session ends, it blocks the interface and pauses inactivity timers while any removable USB drives remain connected; the user is instructed to unplug them, and the kiosk continues only after they disappear from drive detection.
````

## File: tests/unit/test_esp32_coin_payment.py
````python
import json
import subprocess
import sys
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import patch

import pytest
import serial

from app.config.settings import KioskSettings
from app.core.errors.exceptions import HardwareError, PrinterIssueError
from app.core.state_machine.states import KioskState
from app.core.transaction.manager import TransactionManager
from app.modules.payment.controller import PaymentController
from app.modules.payment.hardware import esp32_coin
from app.modules.payment.hardware.esp32_coin import (
    PAYMENT_UNAVAILABLE_MESSAGE,
    Esp32CoinPaymentHardware,
)
from app.modules.payment.hardware.factory import create_payment_hardware
from app.modules.payment.models import PaymentEventType
from app.modules.payment.service import PaymentService
from app.ui.web_bridge import KioskBridge


class FakeSerial:
    def __init__(self, respond_ready: bool = True) -> None:
        self.incoming = bytearray(
            b"ESP32: ready\n" if respond_ready else b""
        )
        self.closed = False
        self.disconnected = False
        self.respond_ready = respond_ready

    @property
    def in_waiting(self) -> int:
        if self.disconnected:
            raise serial.SerialException("device disconnected")
        return len(self.incoming)

    def read(self, size: int) -> bytes:
        if self.disconnected:
            raise serial.SerialException("device disconnected")
        data = bytes(self.incoming[:size])
        del self.incoming[:size]
        return data

    def reset_input_buffer(self) -> None:
        self.incoming.clear()

    def close(self) -> None:
        self.closed = True


def _no_serial_ports(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(esp32_coin.list_ports, "comports", list)
    monkeypatch.setattr(
        Esp32CoinPaymentHardware,
        "_run_mpremote_reset",
        staticmethod(lambda port: None),
    )


def test_default_payment_configuration_selects_the_esp32(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("KIOSK_PAYMENT_ADAPTER", raising=False)
    monkeypatch.delenv("KIOSK_COIN_READER_PORT", raising=False)
    monkeypatch.delenv("KIOSK_COIN_READER_BAUDRATE", raising=False)
    settings = KioskSettings(_env_file=None)

    hardware = create_payment_hardware(
        settings.payment_adapter,
        settings.coin_reader_port,
        settings.coin_reader_baudrate,
    )

    assert isinstance(hardware, Esp32CoinPaymentHardware)
    assert hardware.port == "COM3"
    assert hardware.baudrate == 115200


def test_coin_lines_update_payment_from_the_serial_reader(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    hardware = Esp32CoinPaymentHardware("COM7", 115200)

    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        return_value=connection,
    ) as open_serial:
        hardware.start_payment(Decimal("7.00"))

    open_serial.assert_called_once_with("COM7", 115200, timeout=0)
    connection.incoming.extend(b"ESP32: ready\r\nCOIN:2\nCOIN:5\n")

    first = hardware.poll_event()
    second = hardware.poll_event()

    assert first is not None
    assert first.event_type is PaymentEventType.CASH_INSERTED
    assert first.amount == Decimal(2)
    assert first.amount_received == Decimal(2)
    assert first.status == "collecting"
    assert second is not None
    assert second.amount == Decimal(5)
    assert second.amount_received == Decimal(7)
    assert second.status == "ready"
    assert hardware.poll_event() is None

    hardware.confirm_payment()
    assert not connection.closed
    hardware.stop_monitoring()
    assert connection.closed


def test_coin_reader_waits_for_a_complete_line(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    hardware = Esp32CoinPaymentHardware()
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        return_value=connection,
    ):
        hardware.start_payment(Decimal("5.00"))

    connection.incoming.extend(b"COIN:5")
    assert hardware.poll_event() is None

    connection.incoming.extend(b"\r\n")
    event = hardware.poll_event()
    assert event is not None
    assert event.amount == Decimal(5)

    hardware.reset_session()
    assert not connection.closed
    hardware.stop_monitoring()
    assert connection.closed


@pytest.mark.parametrize("cancel_method", ["eject", "cancel"])
def test_nonrefundable_coin_payment_never_claims_cash_return(
    cancel_method: str,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    hardware = Esp32CoinPaymentHardware()
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        return_value=connection,
    ):
        transactions = TransactionManager()
        transaction = transactions.create()
        transactions.transition(KioskState.RETRIEVAL)
        transactions.transition(KioskState.PRICE_PROCESSING)
        transaction.amount_due = Decimal("5.00")
        controller = PaymentController(transactions, PaymentService(hardware))
        controller.start()
        connection.incoming.extend(b"COIN:5\n")
        controller.poll_events()

    cancelled = controller.eject() if cancel_method == "eject" else controller.cancel()

    assert cancelled.returned_amount == Decimal("0.00")
    assert "₱5.00 in accepted coins cannot be refunded" in cancelled.message
    assert transactions.current is None
    assert not connection.closed
    hardware.stop_monitoring()
    assert connection.closed


def test_missing_esp32_does_not_accept_payment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    hardware = Esp32CoinPaymentHardware()
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        side_effect=serial.SerialException("port unavailable"),
    ) as open_serial:
        open_serial.assert_not_called()
        with pytest.raises(HardwareError, match="Payment System Unavailable"):
            hardware.start_payment(Decimal("5.00"))

    open_serial.assert_called_once()


def test_invalid_coin_value_marks_reader_unavailable(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    hardware = Esp32CoinPaymentHardware()
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        return_value=connection,
    ):
        hardware.start_payment(Decimal("5.00"))

    connection.incoming.extend(b"COIN:not-a-number\n")
    with pytest.raises(HardwareError, match="Payment System Unavailable"):
        hardware.poll_event()

    assert not hardware.connected


def test_startup_discovers_connected_usb_serial_port(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    monkeypatch.setattr(
        esp32_coin.list_ports,
        "comports",
        lambda: [
            SimpleNamespace(
                device="COM4",
                vid=0x1A86,
                description="USB-SERIAL CH340",
                manufacturer="WCH.CN",
                hwid="USB VID:PID=1A86:7523",
            )
        ],
    )
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        return_value=connection,
    ) as open_serial:
        hardware = Esp32CoinPaymentHardware("COM3", 115200)
        hardware.start_monitoring()
        hardware.start_monitoring()

    open_serial.assert_called_once_with("COM4", 115200, timeout=0)
    assert hardware.connected
    assert hardware.connection_status["port"] == "COM4"
    hardware.stop_monitoring()
    assert connection.closed


def test_payment_waits_for_firmware_readiness_and_requests_reset(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    hardware = Esp32CoinPaymentHardware("COM7", 115200)

    with patch.object(hardware, "_run_mpremote_reset") as reset, patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial", return_value=connection
    ):
        hardware.start_monitoring()
        reset.assert_called_once_with("COM7")

    assert hardware.connection_status["available"] is True
    assert hardware.connection_status["phase"] == "ready"


def test_coin_reader_stays_unavailable_without_ready_and_stops_resetting(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monotonic = [100.0]
    monkeypatch.setattr(esp32_coin.time, "monotonic", lambda: monotonic[0])
    _no_serial_ports(monkeypatch)
    connections = [FakeSerial(respond_ready=False) for _ in range(3)]
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        side_effect=connections,
    ) as open_serial:
        hardware = Esp32CoinPaymentHardware("COM7", 115200)
        hardware.start_monitoring()
        for _ in range(esp32_coin.MAX_RESET_ATTEMPTS):
            monotonic[0] += esp32_coin.INITIALIZATION_TIMEOUT_SECONDS
            hardware.monitor_connection()
            monotonic[0] += esp32_coin.RECONNECT_INTERVAL_SECONDS
            hardware.monitor_connection()

    assert open_serial.call_count == esp32_coin.MAX_RESET_ATTEMPTS
    assert hardware.connection_status["available"] is False
    assert hardware.connection_status["phase"] == "unavailable"
    with pytest.raises(HardwareError, match="Payment System Unavailable"):
        hardware.start_payment(Decimal("5.00"))


def test_missing_reader_shows_unavailable_then_recovers_on_reconnect(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monotonic = [100.0]
    monkeypatch.setattr(esp32_coin.time, "monotonic", lambda: monotonic[0])
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        side_effect=[
            serial.SerialException("port unavailable"),
            serial.SerialException("port unavailable"),
            connection,
        ],
    ):
        hardware = Esp32CoinPaymentHardware("COM7", 115200)
        hardware.start_monitoring()
        monotonic[0] += esp32_coin.INITIALIZATION_TIMEOUT_SECONDS
        hardware.monitor_connection()
        assert hardware.connection_status["phase"] == "unavailable"

        monotonic[0] += esp32_coin.RECONNECT_INTERVAL_SECONDS
        hardware.monitor_connection()

    assert hardware.connection_status["available"] is True
    hardware.stop_monitoring()


def test_mpremote_reset_uses_the_configured_serial_port() -> None:
    completed = subprocess.CompletedProcess(args=[], returncode=0)
    with patch(
        "app.modules.payment.hardware.esp32_coin.subprocess.run",
        return_value=completed,
    ) as run:
        Esp32CoinPaymentHardware._run_mpremote_reset("COM3")

    assert run.call_args.args[0] == [
        sys.executable,
        "-m",
        "mpremote",
        "connect",
        "COM3",
        "reset",
    ]


def test_frozen_build_invokes_bundled_mpremote_cli(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    received_argv: list[str] = []

    def run_mpremote() -> int:
        received_argv.extend(sys.argv)
        return 0

    with patch("mpremote.main.main", side_effect=run_mpremote):
        Esp32CoinPaymentHardware._run_mpremote_reset("COM7")

    assert received_argv == ["mpremote", "connect", "COM7", "reset"]


def test_reader_reconnects_after_device_disconnect(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    connection = FakeSerial()
    replacement = FakeSerial()
    monotonic = [100.0]
    monkeypatch.setattr(esp32_coin.time, "monotonic", lambda: monotonic[0])
    _no_serial_ports(monkeypatch)
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        side_effect=[connection, replacement],
    ):
        hardware = Esp32CoinPaymentHardware("COM7", 115200)
        hardware.start_monitoring()
        connection.disconnected = True
        hardware.monitor_connection()
        assert not hardware.connected

        monotonic[0] += esp32_coin.RECONNECT_INTERVAL_SECONDS
        hardware.monitor_connection()

    assert hardware.connected
    assert not replacement.closed
    hardware.stop_monitoring()
    assert replacement.closed


def test_reconnect_does_not_duplicate_a_consumed_coin_event(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    connection = FakeSerial()
    replacement = FakeSerial()
    monotonic = [100.0]
    monkeypatch.setattr(esp32_coin.time, "monotonic", lambda: monotonic[0])
    _no_serial_ports(monkeypatch)
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        side_effect=[connection, replacement],
    ):
        hardware = Esp32CoinPaymentHardware("COM7", 115200)
        hardware.start_payment(Decimal("5.00"))
        connection.incoming.extend(b"COIN:5\n")
        event = hardware.poll_event()

        connection.disconnected = True
        with pytest.raises(HardwareError, match="Payment System Unavailable"):
            hardware.poll_event()
        monotonic[0] += esp32_coin.RECONNECT_INTERVAL_SECONDS

        assert hardware.poll_event() is None

    assert event is not None
    assert event.amount == Decimal(5)
    assert hardware._amount_received == Decimal(5)
    hardware.stop_monitoring()


def test_reconnect_discards_unread_coin_data(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    connection = FakeSerial()
    replacement = FakeSerial(respond_ready=False)
    monotonic = [100.0]
    monkeypatch.setattr(esp32_coin.time, "monotonic", lambda: monotonic[0])
    _no_serial_ports(monkeypatch)
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        side_effect=[connection, replacement],
    ):
        hardware = Esp32CoinPaymentHardware("COM7", 115200)
        hardware.start_payment(Decimal("5.00"))
        connection.disconnected = True
        hardware.monitor_connection()
        replacement.incoming.extend(b"COIN:5\nESP32: ready\n")
        monotonic[0] += esp32_coin.RECONNECT_INTERVAL_SECONDS
        hardware.monitor_connection()

        assert hardware.poll_event() is None

    assert hardware._amount_received == Decimal("0.00")
    hardware.stop_monitoring()


def test_confirmation_waits_for_buffered_coin_event(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    with patch(
        "app.modules.payment.hardware.esp32_coin.serial.Serial",
        return_value=connection,
    ):
        hardware = Esp32CoinPaymentHardware("COM7", 115200)
        hardware.start_payment(Decimal("5.00"))
        connection.incoming.extend(b"COIN:5\n")
        first_event = hardware.poll_event()
        assert first_event is not None
        assert first_event.amount_received == Decimal(5)
        connection.incoming.extend(b"COIN:1\n")

        with pytest.raises(HardwareError, match="Payment status is updating"):
            hardware.confirm_payment()

        event = hardware.poll_event()
        assert event is not None
        assert event.amount_received == Decimal(6)
        hardware.confirm_payment()

    hardware.stop_monitoring()


def test_kiosk_starts_and_stops_coin_reader_with_application(
    tmp_path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    connection = FakeSerial()
    with (
        patch(
            "app.modules.payment.hardware.esp32_coin.serial.Serial",
            return_value=connection,
        ),
        patch("app.ui.web_bridge.BluetoothRetrievalService.start"),
        patch("app.ui.web_bridge.BluetoothRetrievalService.stop"),
    ):
        bridge = KioskBridge(
            KioskSettings(
                temp_directory=tmp_path,
                payment_adapter="esp32",
                coin_reader_port="COM7",
            )
        )

        assert json.loads(bridge.paymentConnectionStatus())["available"] is True
        bridge.stop()

    assert connection.closed


def test_kiosk_blocks_payment_when_coin_reader_is_unavailable(
    tmp_path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    with (
        patch(
            "app.modules.payment.hardware.esp32_coin.serial.Serial",
            side_effect=serial.SerialException("port unavailable"),
        ),
        patch("app.ui.web_bridge.BluetoothRetrievalService.start"),
        patch("app.ui.web_bridge.BluetoothRetrievalService.stop"),
    ):
        bridge = KioskBridge(
            KioskSettings(
                temp_directory=tmp_path,
                payment_adapter="esp32",
                coin_reader_port="COM7",
            )
        )
        transaction = bridge.transactions.create()
        bridge.transactions.transition(KioskState.RETRIEVAL)
        bridge.transactions.transition(KioskState.PRICE_PROCESSING)
        transaction.amount_due = Decimal("5.00")

        result = json.loads(bridge.startPayment())
        assert result["error"] == PAYMENT_UNAVAILABLE_MESSAGE
        assert result["payment_system_available"] is False
        assert transaction.state is KioskState.PRICE_PROCESSING
        bridge.stop()


def test_kiosk_checks_printer_before_accepting_coins(
    tmp_path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _no_serial_ports(monkeypatch)
    with (
        patch("app.ui.web_bridge.BluetoothRetrievalService.start"),
        patch("app.ui.web_bridge.BluetoothRetrievalService.stop"),
    ):
        bridge = KioskBridge(
            KioskSettings(
                temp_directory=tmp_path,
                payment_adapter="mock",
                printer_adapter="mock",
            )
        )
        transaction = bridge.transactions.create()
        bridge.transactions.transition(KioskState.RETRIEVAL)
        bridge.transactions.transition(KioskState.PRICE_PROCESSING)
        transaction.amount_due = Decimal("5.00")

        with patch.object(
            bridge.printing,
            "check_ready",
            side_effect=PrinterIssueError("paper_out", "Windows status 0x10"),
        ), patch.object(bridge.payment, "start") as start_payment:
            result = json.loads(bridge.startPayment())

        assert result["printer_attention_required"] is True
        assert result["message"] == (
            "The printer is out of paper. Please contact the kiosk attendant."
        )
        assert transaction.state is KioskState.PRICE_PROCESSING
        assert transaction.print_status == "attention_required"
        start_payment.assert_not_called()
        bridge.stop()
````

## File: tests/unit/test_pricing.py
````python
from decimal import Decimal
from unittest.mock import Mock

import pytest

from app.config.settings import KioskSettings
from app.core.state_machine.states import KioskState
from app.core.transaction.manager import TransactionManager
from app.document_processing.models import PageAnalysis
from app.modules.payment.controller import PaymentController
from app.modules.pricing.controller import PricingController
from app.modules.pricing.rounding import round_to_nearest_half_peso
from app.modules.pricing.rules import PrintCategory, classify_color_coverage, price_for
from app.modules.pricing.summary import build_pricing_summary, parse_page_range


def test_black_and_white_page_price() -> None:
    assert classify_color_coverage(0) is PrintCategory.BW
    assert price_for(0) == Decimal("2.00")


def test_colored_page_is_capped_at_maximum() -> None:
    assert classify_color_coverage(100) is PrintCategory.COLORED
    assert price_for(100) == Decimal("7.00")


def test_invalid_coverage_is_rejected() -> None:
    try:
        classify_color_coverage(-1)
    except ValueError:
        return
    raise AssertionError("Invalid coverage must raise ValueError")


@pytest.mark.parametrize(
    ("page_range", "expected"),
    [
        ("1-3, 5", {1, 2, 3, 5}),
        ("2, 2-4", {2, 3, 4}),
        (" 1 - 2 ", {1, 2}),
    ],
)
def test_parse_page_ranges(page_range: str, expected: set[int]) -> None:
    assert parse_page_range(page_range, 5) == expected


@pytest.mark.parametrize(
    ("page_range", "page_count", "message"),
    [
        ("", 5, "Enter a page range"),
        ("0, 2", 5, "between 1 and 5"),
        ("4-2", 5, "ascending order"),
        ("1-6", 5, "between 1 and 5"),
        ("1,,3", 5, "page numbers and ranges"),
        ("1", 0, "no pages"),
    ],
)
def test_rejects_invalid_page_ranges(page_range: str, page_count: int, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        parse_page_range(page_range, page_count)


def test_pricing_summary_reuses_dynamic_pricing_for_selected_pages() -> None:
    pages = [
        PageAnalysis(1, 0, PrintCategory.BW.value, Decimal("2.00"), 612, 792),
        PageAnalysis(2, 50, PrintCategory.COLORED.value, Decimal("5.00"), 612, 792),
        PageAnalysis(3, 100, PrintCategory.COLORED.value, Decimal("7.00"), 792, 612),
    ]

    summary = build_pricing_summary(pages, {2, 3}, "color")

    assert summary.total_active_pages == 2
    assert summary.black_pages == 0
    assert summary.colored_pages == 2
    assert summary.black_subtotal == Decimal("0.00")
    assert summary.color_subtotal == Decimal("12.00")
    assert summary.grand_total == Decimal("12.00")
    assert summary.pages[0].active is False
    assert summary.color_tiers[2].page_count == 1
    assert summary.color_tiers[2].subtotal == Decimal("5.00")
    assert summary.color_tiers[3].subtotal == Decimal("7.00")


def test_grayscale_mode_prices_selected_pages_as_black_only() -> None:
    pages = [
        PageAnalysis(1, 0, PrintCategory.BW.value, Decimal("2.00")),
        PageAnalysis(2, 50, PrintCategory.COLORED.value, Decimal("5.00")),
    ]

    summary = build_pricing_summary(pages, {1, 2}, "grayscale")

    assert summary.black_pages == 2
    assert summary.colored_pages == 0
    assert summary.black_subtotal == Decimal("4.00")
    assert summary.color_subtotal == Decimal("0.00")
    assert summary.grand_total == Decimal("4.00")
    assert summary.pages[1].color_coverage == 50
    assert summary.pages[1].detected_category == PrintCategory.COLORED.value
    assert summary.pages[1].pricing_category == PrintCategory.BW.value
    assert summary.pages[1].price == Decimal("2.00")


def test_pricing_summary_rejects_empty_or_out_of_range_selection() -> None:
    pages = [PageAnalysis(1, 0, PrintCategory.BW.value, Decimal("2.00"))]

    with pytest.raises(ValueError, match="at least one page"):
        build_pricing_summary(pages, set(), "color")
    with pytest.raises(ValueError, match="outside this document"):
        build_pricing_summary(pages, {2}, "color")


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        ("10.01", "10.00"),
        ("10.24", "10.00"),
        ("10.25", "10.50"),
        ("10.49", "10.50"),
        ("10.50", "10.50"),
        ("10.75", "11.00"),
    ],
)
def test_round_to_nearest_half_peso_uses_half_up(
    amount: str,
    expected: str,
) -> None:
    assert round_to_nearest_half_peso(Decimal(amount)) == Decimal(expected)


def test_pricing_rounds_selected_total_and_payment_uses_the_payable_amount() -> None:
    pages = [
        PageAnalysis(1, 31.25, PrintCategory.COLORED.value, Decimal("4.25")),
        PageAnalysis(2, 75, PrintCategory.COLORED.value, Decimal("6.00")),
    ]
    transactions = TransactionManager()
    transaction = transactions.create()
    pricing = PricingController(KioskSettings(), transactions)

    summary = pricing.quote(pages, {1, 2}, "color")

    assert summary.original_total == Decimal("10.25")
    assert summary.rounding_adjustment == Decimal("0.25")
    assert summary.grand_total == Decimal("10.50")
    assert transaction.original_printing_cost == Decimal("10.25")
    assert transaction.rounding_adjustment == Decimal("0.25")
    assert transaction.amount_due == Decimal("10.50")

    transactions.transition(KioskState.RETRIEVAL)
    transactions.transition(KioskState.PRICE_PROCESSING)
    payment_service = Mock()
    PaymentController(transactions, payment_service).start()

    payment_service.start.assert_called_once_with(Decimal("10.50"))
````

## File: tests/unit/test_windows_printer.py
````python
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
````

## File: Kiosk.spec
````
# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_submodules

hiddenimports = []
hiddenimports += collect_submodules('mpremote')
hiddenimports += collect_submodules('winrt.windows.devices.bluetooth.rfcomm')
hiddenimports += collect_submodules('winrt.windows.networking.sockets')
hiddenimports += collect_submodules('winrt.windows.storage.streams')
hiddenimports += [
    'serial.serialwin32',
    'serial.tools.list_ports',
    'serial.tools.list_ports_windows',
]


a = Analysis(
    ['C:/Projects/Self Service Printer Kiosk/app/main.py'],
    pathex=[],
    binaries=[],
    datas=[('C:/Projects/Self Service Printer Kiosk/app/ui', 'app/ui')],
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='Kiosk',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='Kiosk',
)
````

## File: pyproject.toml
````toml
[build-system]
requires = ["setuptools>=69"]
build-backend = "setuptools.build_meta"

[project]
name = "self-service-printer-kiosk"
version = "0.1.0"
description = "Modular self-service document kiosk"
requires-python = ">=3.11"
dependencies = [
  "PySide6>=6.7",
  "PyMuPDF>=1.24",
  "opencv-python-headless>=4.10",
  "numpy>=1.26",
  "pydantic>=2.7",
  "pydantic-settings>=2.3",
  "psutil>=5.9",
  "pyserial>=3.5",
  "mpremote>=1.25",
  "bleak>=0.22",
  "winrt-Windows.Devices.Bluetooth.Rfcomm>=3.2; sys_platform == 'win32'",
  "winrt-Windows.Networking.Sockets>=3.2; sys_platform == 'win32'",
  "winrt-Windows.Storage.Streams>=3.2; sys_platform == 'win32'",
]

[project.optional-dependencies]
dev = [
  "pytest>=8.2",
  "pytest-cov>=5.0",
  "pytest-qt>=4.4",
  "pytest-mock>=3.14",
  "ruff>=0.5",
  "mypy>=1.10",
]
build = ["pyinstaller>=6.8"]

[project.scripts]
kiosk = "app.main:main"

[tool.setuptools.packages.find]
include = ["app*"]

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]

[tool.ruff]
line-length = 100
````

## File: app/config/hardware.yaml
````yaml
usb:
  enabled: true
bluetooth:
  enabled: false
scanner:
  enabled: false
payment:
  enabled: true
  adapter: esp32
  coin_reader_port: COM3
  coin_reader_baudrate: 115200
printer:
  enabled: true
  adapter: windows
````

## File: app/modules/printing/hardware/interface.py
````python
from abc import ABC, abstractmethod
from pathlib import Path

from app.modules.printing.models import PrintOptions, PrintStatus


class PrinterHardwareInterface(ABC):
    @abstractmethod
    def check_ready(self) -> None:
        pass

    @abstractmethod
    def submit(self, document: Path, options: PrintOptions | None = None) -> PrintStatus:
        pass

    @abstractmethod
    def get_status(self, job_token: str) -> PrintStatus:
        pass

    @abstractmethod
    def cancel(self) -> None:
        pass
````

## File: app/modules/printing/hardware/mock.py
````python
from pathlib import Path

from app.modules.printing.hardware.interface import PrinterHardwareInterface
from app.modules.printing.models import PrintOptions, PrintStatus


class MockPrinterHardware(PrinterHardwareInterface):
    def check_ready(self) -> None:
        return

    def submit(
        self,
        document: Path,
        options: PrintOptions | None = None,
    ) -> PrintStatus:
        if not document.is_file():
            return PrintStatus(status="failed", issue_code="print_failed")
        return PrintStatus(status="completed", progress=100, message="Mock print completed")

    def get_status(self, job_token: str) -> PrintStatus:
        return PrintStatus(
            status="completed",
            progress=100,
            message="Mock print completed",
            job_token=job_token,
        )

    def cancel(self) -> None:
        return
````

## File: app/modules/printing/controller.py
````python
from pathlib import Path

from app.core.transaction.manager import TransactionManager
from app.modules.printing.models import PrintOptions, PrintStatus
from app.modules.printing.service import PrintingService


class PrintingController:
    def __init__(self, transactions: TransactionManager, service: PrintingService) -> None:
        self.transactions = transactions
        self.service = service

    def check_ready(self) -> None:
        self.service.check_ready()

    def print_document(
        self,
        document: Path,
        options: PrintOptions | None = None,
    ) -> PrintStatus:
        transaction = self.transactions.require_active()
        if transaction.print_status != "not_started":
            raise RuntimeError("The print job has already been submitted.")
        status = self.service.submit(document, options)
        transaction.print_status = status.status
        transaction.print_job_token = status.job_token
        return status

    def get_status(self, job_token: str) -> PrintStatus:
        return self.service.get_status(job_token)
````

## File: app/modules/printing/service.py
````python
from pathlib import Path

from app.modules.printing.hardware.interface import PrinterHardwareInterface
from app.modules.printing.models import PrintOptions, PrintStatus


class PrintingService:
    def __init__(self, hardware: PrinterHardwareInterface) -> None:
        self.hardware = hardware

    def check_ready(self) -> None:
        self.hardware.check_ready()

    def submit(
        self,
        document: Path,
        options: PrintOptions | None = None,
    ) -> PrintStatus:
        return self.hardware.submit(document, options)

    def get_status(self, job_token: str) -> PrintStatus:
        return self.hardware.get_status(job_token)
````

## File: app/modules/retrieval/usb/ui/usb.js
````javascript
(() => {
  const documentList = document.querySelector("#usb-document-list");
  const description = document.querySelector("#usb-description");
  const locationLabel = document.querySelector("#usb-location");
  const searchInput = document.querySelector("#usb-search");
  const searchWrapper = document.querySelector("#usb-search-wrap");
  const status = document.querySelector("#usb-status");
  const upButton = document.querySelector("#usb-up-button");
  const refreshButton = document.querySelector("#usb-refresh-button");
  const pagination = document.querySelector("#usb-pagination");
  const pageIndicator = document.querySelector("#usb-page-indicator");
  const previousPageButton = document.querySelector("#usb-page-previous");
  const nextPageButton = document.querySelector("#usb-page-next");
  const previewableExtensions = new Set([".doc", ".docx", ".pdf"]);
  const pathHistory = [];
  const pageSize = 6;
  let latestRequest = 0;
  let entries = [];
  let currentPage = 0;

  refreshButton.addEventListener("click", openUsbBrowser);
  upButton.addEventListener("click", () => {
    if (pathHistory.length > 1) {
      pathHistory.pop();
      void showDirectory(pathHistory[pathHistory.length - 1]);
    }
  });
  searchInput.addEventListener("input", filterEntries);
  previousPageButton.addEventListener("click", () => {
    if (currentPage > 0) {
      currentPage -= 1;
      renderEntries();
    }
  });
  nextPageButton.addEventListener("click", () => {
    const lastPage = Math.ceil(getFilteredEntries().length / pageSize) - 1;
    if (currentPage < lastPage) {
      currentPage += 1;
      renderEntries();
    }
  });

  function setStatus(message, type = "info") {
    status.textContent = message;
    status.className = `usb-status ${type}`;
    status.hidden = !message;
  }

  function reset() {
    latestRequest += 1;
    pathHistory.length = 0;
    documentList.replaceChildren();
    entries = [];
    currentPage = 0;
    pagination.classList.add("hidden");
    locationLabel.classList.add("hidden");
    searchWrapper.classList.add("hidden");
    searchInput.value = "";
    upButton.classList.add("hidden");
    refreshButton.classList.add("hidden");
    setStatus("");
  }

  function addEntryButton(iconText, titleText, detailText, className) {
    const button = document.createElement("button");
    button.className = `usb-entry ${className}`;

    const icon = document.createElement("span");
    icon.className = "usb-entry-icon";
    icon.textContent = iconText;
    icon.setAttribute("aria-hidden", "true");

    const text = document.createElement("span");
    text.className = "usb-entry-text";

    const title = document.createElement("span");
    title.className = "usb-entry-title";
    title.textContent = titleText;

    const detail = document.createElement("span");
    detail.className = "usb-entry-detail";
    detail.textContent = detailText;

    text.append(title, detail);
    button.append(icon, text);
    return button;
  }

  function getFilteredEntries() {
    const query = searchInput.value.trim().toLowerCase();
    return entries.filter((entry) => entry.search.includes(query));
  }

  function renderEntries() {
    const filteredEntries = getFilteredEntries();
    const pageCount = Math.max(1, Math.ceil(filteredEntries.length / pageSize));
    currentPage = Math.min(currentPage, pageCount - 1);
    const pageEntries = filteredEntries.slice(
      currentPage * pageSize,
      (currentPage + 1) * pageSize,
    );
    documentList.replaceChildren();

    pageEntries.forEach((item) => {
      const button = addEntryButton(
        item.iconText,
        item.titleText,
        item.detailText,
        item.className,
      );
      button.addEventListener("click", item.onSelect);
      documentList.appendChild(button);
    });

    pagination.classList.toggle("hidden", filteredEntries.length <= pageSize);
    pageIndicator.textContent = `Page ${currentPage + 1} of ${pageCount}`;
    previousPageButton.disabled = currentPage === 0;
    nextPageButton.disabled = currentPage >= pageCount - 1;

    if (filteredEntries.length === 0) {
      setStatus(
        searchInput.value.trim()
          ? "No folders or files match your search."
          : "No folders or supported documents in this folder.",
        "empty",
      );
      return;
    }
    setStatus(
      `${filteredEntries.length} ${filteredEntries.length === 1 ? "item" : "items"} · Page ${currentPage + 1} of ${pageCount}.`,
    );
  }

  function formatDrive(drive) {
    if (drive.name.trim()) {
      return drive.name.trim();
    }

    const match = drive.path.match(/^([A-Za-z]:)/);
    return match ? `USB drive (${match[1]})` : "USB drive";
  }

  function formatLocation(path) {
    return path.split(/[\\/]+/).filter(Boolean).join(" / ");
  }

  async function openUsbBrowser() {
    const request = ++latestRequest;
    pathHistory.length = 0;
    documentList.replaceChildren();
    entries = [];
    currentPage = 0;
    pagination.classList.add("hidden");
    locationLabel.classList.add("hidden");
    searchWrapper.classList.add("hidden");
    searchInput.value = "";
    upButton.classList.add("hidden");
    refreshButton.classList.remove("hidden");
    description.textContent =
      "Choose a drive to browse folders. Select a PDF, DOC, or DOCX file to review its pages and pricing.";
    setStatus("Checking for USB drives...", "loading");

    try {
      const result = JSON.parse(await kioskUI.callBridge("listUsbDrives"));
      if (request !== latestRequest) {
        return;
      }
      if (result.error) {
        setStatus(result.error, "error");
        return;
      }
      if (result.drives.length === 0) {
        setStatus("No USB drives found. Insert a drive, then select Refresh drives.", "empty");
        return;
      }

      entries = result.drives.map((drive) => ({
        iconText: "💾",
        titleText: formatDrive(drive),
        detailText: drive.path,
        className: "usb-drive-entry",
        search: `${formatDrive(drive)} ${drive.path}`.toLowerCase(),
        onSelect: () => {
          pathHistory.length = 0;
          pathHistory.push(drive.path);
          void showDirectory(drive.path);
        },
      }));
      renderEntries();
    } catch (error) {
      if (request === latestRequest) {
        setStatus(`Unable to list USB drives: ${String(error)}`, "error");
      }
    }
  }

  async function showDirectory(path) {
    const request = ++latestRequest;
    documentList.replaceChildren();
    entries = [];
    currentPage = 0;
    pagination.classList.add("hidden");
    upButton.classList.toggle("hidden", pathHistory.length <= 1);
    locationLabel.textContent = `Location: ${formatLocation(path)}`;
    locationLabel.classList.remove("hidden");
    searchWrapper.classList.add("hidden");
    searchInput.value = "";
    setStatus("Loading folders and supported documents...", "loading");

    try {
      const result = JSON.parse(await kioskUI.callBridge("listUsbEntries", path));
      if (request !== latestRequest) {
        return;
      }
      if (result.error) {
        setStatus(result.error, "error");
        return;
      }
      if (result.entries.length === 0) {
        setStatus("No folders or supported documents in this folder.", "empty");
        return;
      }

      searchWrapper.classList.remove("hidden");
      entries = result.entries.map((entry) => {
        const extension = entry.is_directory
          ? ""
          : `.${entry.name.split(".").pop().toLowerCase()}`;
        return {
          iconText: entry.is_directory
            ? "📁"
            : entry.name.toLowerCase().endsWith(".pdf")
              ? "📕"
              : "📄",
          titleText: entry.name,
          detailText: entry.is_directory ? "Folder" : `${extension.slice(1).toUpperCase()} document`,
          className: entry.is_directory ? "usb-folder-entry" : "usb-file-entry",
          search: `${entry.name} ${entry.is_directory ? "folder" : "file"}`.toLowerCase(),
          onSelect: () => {
            if (entry.is_directory) {
              pathHistory.push(entry.path);
              void showDirectory(entry.path);
            } else if (previewableExtensions.has(extension)) {
              void window.pricingSummary.open(entry.path, entry.name, "usb");
            } else {
              setStatus("Pricing summary is available for PDF, DOC, and DOCX files.", "info");
            }
          },
        };
      });
      renderEntries();
    } catch (error) {
      if (request === latestRequest) {
        setStatus(`Unable to list this USB folder: ${String(error)}`, "error");
      }
    }
  }

  function filterEntries() {
    currentPage = 0;
    renderEntries();
  }

  window.usbBrowser = { open: openUsbBrowser, reset };
})();
````

## File: app/ui/assets/css/base.css
````css
@font-face {
  font-family: "Inter";
  font-style: normal;
  font-weight: 400 700;
  font-display: swap;
  src: url("../fonts/Inter-latin-ext.woff2") format("woff2");
  unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF;
}

@font-face {
  font-family: "Inter";
  font-style: normal;
  font-weight: 400 700;
  font-display: swap;
  src: url("../fonts/Inter-latin.woff2") format("woff2");
  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD;
}

:root {
  --font-family-ui: "Inter", sans-serif;
  --font-size-h1: 36px;
  --font-size-h2: 30px;
  --font-size-h3: 24px;
  --font-size-h4: 20px;
  --font-size-h5: 18px;
  --font-size-h6: 16px;
  --font-size-body: 16px;
  --font-size-secondary: 14px;
  --font-size-small: 12px;
  --font-weight-regular: 400;
  --font-weight-medium: 500;
  --font-weight-semibold: 600;
  --font-weight-bold: 700;
  --line-height-heading: 1.2;
  --line-height-body: 1.5;
  --line-height-small: 1.4;

  font-family: var(--font-family-ui);
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-regular);
  line-height: var(--line-height-body);
  color: #172033;
  background: #f7f5fa;
  color-scheme: light;
  --kiosk-green: #6d28d9;
  --kiosk-green-dark: #5b21b6;
  --kiosk-green-bright: #7c3aed;
  --kiosk-green-soft: #f3e8ff;
  --kiosk-green-border: #d8b4fe;
  --kiosk-ink: #211a2e;
  --kiosk-muted: #655d70;
}

*,
*::before,
*::after {
  box-sizing: border-box;
}

html,
body {
  width: 100%;
  height: 100%;
  overflow: hidden;
  font-family: var(--font-family-ui);
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-regular);
  line-height: var(--line-height-body);
}

body {
  margin: 0;
  min-height: 0;
  background: #f7f5fa;
}

h1,
h2,
h3,
h4,
h5,
h6 {
  font-family: var(--font-family-ui);
  line-height: var(--line-height-heading);
}

h1 {
  font-size: var(--font-size-h1);
  font-weight: var(--font-weight-bold);
}

h2 {
  font-size: var(--font-size-h2);
  font-weight: var(--font-weight-bold);
}

h3 {
  font-size: var(--font-size-h3);
  font-weight: var(--font-weight-semibold);
}

h4 {
  font-size: var(--font-size-h4);
  font-weight: var(--font-weight-semibold);
}

h5 {
  font-size: var(--font-size-h5);
  font-weight: var(--font-weight-semibold);
}

h6 {
  font-size: var(--font-size-h6);
  font-weight: var(--font-weight-semibold);
}

button {
  font: inherit;
  font-family: var(--font-family-ui);
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-semibold);
  line-height: var(--line-height-body);
  cursor: pointer;
}

input,
select,
textarea {
  font-family: var(--font-family-ui);
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-regular);
  line-height: var(--line-height-body);
}

label {
  font-family: var(--font-family-ui);
  font-size: var(--font-size-secondary);
  font-weight: var(--font-weight-medium);
  line-height: var(--line-height-small);
}

small {
  font-size: var(--font-size-small);
  font-weight: var(--font-weight-regular);
  line-height: var(--line-height-small);
}

strong,
b {
  font-weight: var(--font-weight-semibold);
}

a {
  color: inherit;
}

.hidden { display: none !important; }
````

## File: app/ui/assets/css/kiosk.css
````css
.kiosk-shell {
  width: 100%;
  max-width: none;
  height: 100vh;
  height: 100dvh;
  min-height: 0;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  background: #f4f7f5;
}

.kiosk-header {
  display: flex;
  height: 72px;
  min-height: 72px;
  flex: 0 0 72px;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  margin: 0;
  padding: 12px clamp(20px, 4vw, 56px);
  border-bottom: 1px solid #e1e9e3;
  background: #fff;
  text-align: left;
}

#app > section:not(.hidden) {
  height: calc(100dvh - 72px);
  min-height: 0;
  max-height: calc(100dvh - 72px);
  flex: 1 1 auto;
  overflow: hidden;
}

.screen-enter {
  animation: kiosk-screen-enter 220ms ease both;
}

@keyframes kiosk-screen-enter {
  from {
    transform: translateY(8px);
    opacity: 0.65;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

.kiosk-brand {
  display: inline-flex;
  align-items: center;
  gap: 11px;
  color: var(--kiosk-ink);
}

.kiosk-brand-mark {
  display: grid;
  width: 42px;
  height: 42px;
  place-items: center;
  border-radius: 12px;
  background: var(--kiosk-green);
  color: #fff;
}

.kiosk-brand-mark svg {
  width: 27px;
  height: 27px;
  fill: none;
  stroke: currentColor;
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-width: 2.4;
}

.kiosk-brand-name {
  font-size: var(--font-size-h5);
  letter-spacing: -0.035em;
}

.kiosk-brand-name strong {
  color: var(--kiosk-green);
}

.kiosk-header-label {
  color: var(--kiosk-muted);
  font-size: var(--font-size-small);
  font-weight: var(--font-weight-regular);
  letter-spacing: 0.12em;
  line-height: var(--line-height-small);
}

.selection-screen {
  display: flex;
  width: min(100% - 40px, 890px);
  min-height: 0;
  height: 100%;
  flex: 1 1 auto;
  flex-direction: column;
  align-items: center;
  margin: 0 auto;
  padding: clamp(48px, 9vh, 86px) 0 52px;
}

.selection-heading {
  max-width: 580px;
  text-align: center;
  animation: kiosk-fade-up 500ms ease both;
}

.selection-kicker {
  margin: 0 0 12px;
  color: var(--kiosk-green);
  font-size: var(--font-size-small);
  font-weight: var(--font-weight-regular);
  letter-spacing: 0.18em;
  line-height: var(--line-height-small);
}

.selection-heading h1 {
  margin: 0;
  color: var(--kiosk-ink);
  font-size: var(--font-size-h1);
  font-weight: var(--font-weight-bold);
  letter-spacing: -0.055em;
  line-height: var(--line-height-heading);
}

.selection-heading > p:last-child {
  margin: 16px 0 0;
  color: var(--kiosk-muted);
  font-size: var(--font-size-body);
  line-height: var(--line-height-body);
}

.source-grid {
  display: grid;
  width: 100%;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 20px;
  margin-top: clamp(34px, 6vh, 54px);
}

.selection-screen .source-button {
  display: flex;
  min-width: 0;
  min-height: 232px;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 12px;
  padding: 25px 20px;
  border: 1px solid #dce5df;
  border-radius: 17px;
  background: #fff;
  box-shadow: 0 8px 24px rgba(28, 57, 39, 0.06);
  color: var(--kiosk-ink);
  text-align: center;
  transition:
    transform 180ms ease,
    border-color 180ms ease,
    box-shadow 180ms ease,
    background-color 180ms ease;
  animation: kiosk-fade-up 500ms ease both;
}

.selection-screen .source-button:nth-child(1) {
  animation-delay: 80ms;
}

.selection-screen .source-button:nth-child(2) {
  animation-delay: 150ms;
}

.selection-screen .source-button:nth-child(3) {
  animation-delay: 220ms;
}

.selection-screen .source-button:hover {
  transform: translateY(-6px);
  border-color: #69a982;
  background: #fcfffd;
  box-shadow: 0 16px 32px rgba(8, 123, 63, 0.14);
}

.selection-screen .source-button:active {
  transform: translateY(-2px) scale(0.99);
}

.selection-screen .source-button:focus-visible,
.kiosk-brand:focus-visible {
  outline: 3px solid #0c8b49;
  outline-offset: 4px;
}

.source-icon {
  display: grid;
  width: 72px;
  height: 72px;
  flex: 0 0 auto;
  place-items: center;
  border-radius: 50%;
  background: var(--kiosk-green-soft);
  color: var(--kiosk-green);
  transition:
    transform 180ms ease,
    background-color 180ms ease,
    color 180ms ease;
}

.source-icon img {
  display: block;
  width: 34px;
  height: 34px;
  object-fit: contain;
  filter: brightness(0) saturate(100%) invert(26%) sepia(43%) saturate(1600%)
    hue-rotate(103deg) brightness(91%) contrast(95%);
}

.selection-screen .source-button:hover .source-icon {
  transform: scale(1.07);
  background: var(--kiosk-green);
  color: #fff;
}

.selection-screen .source-button:hover .source-icon img {
  filter: brightness(0) invert(1);
}

.source-title {
  font-size: var(--font-size-h5);
  font-weight: var(--font-weight-semibold);
  letter-spacing: -0.02em;
}

.source-description {
  max-width: 220px;
  color: var(--kiosk-muted);
  font-size: var(--font-size-secondary);
  font-weight: var(--font-weight-regular);
  line-height: var(--line-height-body);
}

.selection-help {
  display: flex;
  width: 100%;
  align-items: center;
  gap: 16px;
  margin-top: clamp(28px, 5vh, 44px);
  padding: 18px 22px;
  border: 1px solid #dce5df;
  border-radius: 15px;
  background: #fff;
  box-shadow: 0 5px 16px rgba(28, 57, 39, 0.04);
  animation: kiosk-fade-up 500ms 280ms ease both;
}

.selection-help-icon {
  display: grid;
  width: 44px;
  height: 44px;
  flex: 0 0 auto;
  place-items: center;
  border-radius: 50%;
  background: var(--kiosk-green-soft);
  color: var(--kiosk-green);
}

.selection-help-icon svg {
  width: 23px;
  height: 23px;
  fill: none;
  stroke: currentColor;
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-width: 1.8;
}

.selection-help-copy {
  display: grid;
  gap: 4px;
}

.selection-help-copy strong {
  color: var(--kiosk-ink);
  font-size: var(--font-size-secondary);
}

.selection-help-copy > span {
  color: var(--kiosk-muted);
  font-size: var(--font-size-secondary);
  line-height: var(--line-height-body);
}

.selection-status {
  animation: kiosk-fade-up 180ms ease both;
}

@keyframes kiosk-fade-up {
  from {
    transform: translateY(12px);
    opacity: 0;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

.retrieval-screen {
  min-height: 0;
  height: 100%;
  text-align: center;
}

#retrieval {
  display: flex;
  width: min(100% - 48px, 1120px);
  max-width: none;
  min-height: 0;
  height: 100%;
  flex-direction: column;
  align-items: stretch;
  gap: 12px;
  margin: 0 auto;
  padding: 18px 0;
  text-align: left;
}

#retrieval > h2 {
  flex: 0 0 auto;
  margin: 0;
  font-size: var(--font-size-h2);
}

#retrieval .bluetooth-panel {
  width: 100%;
  max-width: none;
  margin: 0;
  padding: 16px 20px;
  border: 1px solid #dce5df;
  border-radius: 14px;
  box-shadow: 0 5px 16px rgba(28, 57, 39, 0.05);
}

#retrieval .bluetooth-panel h3 {
  margin: 0 0 8px;
  text-align: left;
}

#retrieval .bluetooth-panel ol {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  column-gap: 28px;
  margin: 8px 0;
  padding-left: 22px;
}

#retrieval .bluetooth-panel li {
  margin: 4px 0;
  line-height: var(--line-height-small);
}

#retrieval .bluetooth-panel > p {
  margin: 7px 0;
  line-height: var(--line-height-small);
}

#retrieval .status-message {
  flex: 0 0 auto;
  margin: 0;
}

#retrieval #document-list {
  flex: 1 1 auto;
}

#retrieval #back-button {
  align-self: flex-end;
  flex: 0 0 auto;
}

.bluetooth-panel {
  max-width: 760px;
  margin: 0 auto 24px;
  padding: 24px;
  border-radius: 12px;
  background: #fff;
  box-shadow: 0 8px 24px rgba(23, 32, 51, 0.12);
  text-align: left;
}

.bluetooth-panel h3 {
  margin-top: 0;
  text-align: center;
}

.bluetooth-panel li {
  margin: 12px 0;
  line-height: var(--line-height-body);
}

#retrieval.has-documents .bluetooth-panel {
  padding: 10px 14px;
}

#retrieval.has-documents .bluetooth-panel h3 {
  margin-bottom: 6px;
  font-size: var(--font-size-h3);
}

#retrieval.has-documents .bluetooth-panel ol,
#retrieval.has-documents .bluetooth-panel > p:not(.status-message) {
  display: none;
}

#retrieval.has-documents .bluetooth-panel .status-message {
  margin: 0;
  padding: 8px;
}

.bluetooth-destination {
  overflow-wrap: anywhere;
}

.bluetooth-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  justify-content: center;
}

.status-message {
  margin: 16px 0;
  padding: 12px;
  border-radius: 8px;
  background: var(--kiosk-green-soft);
}

.document-list {
  min-height: 0;
  align-content: start;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
  margin: 0;
  overflow: hidden;
}

.document-button {
  min-width: 0;
  min-height: 76px;
  padding: 12px 16px;
  overflow: hidden;
  border: 1px solid #dce5df;
  border-radius: 12px;
  background: #fff;
  box-shadow: 0 3px 12px rgba(28, 57, 39, 0.04);
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-semibold);
  text-overflow: ellipsis;
  transition: transform 160ms ease, border-color 160ms ease, box-shadow 160ms ease;
}

.document-button:hover {
  transform: translateY(-2px);
  border-color: #69a982;
  box-shadow: 0 8px 20px rgba(8, 123, 63, 0.1);
}

.list-pagination {
  display: flex;
  flex: 0 0 auto;
  align-items: center;
  justify-content: center;
  gap: 16px;
  min-height: 48px;
}

.list-pagination .secondary-button {
  min-width: 112px;
  min-height: 44px;
  padding: 8px 14px;
  border: 1px solid var(--kiosk-green-border);
  border-radius: 10px;
  background: #fff;
  color: var(--kiosk-green-dark);
  font-weight: var(--font-weight-semibold);
  transition: background-color 140ms ease, border-color 140ms ease;
}

.list-pagination .secondary-button:hover:not(:disabled) {
  border-color: var(--kiosk-green);
  background: var(--kiosk-green-soft);
}

.list-pagination .secondary-button:disabled {
  cursor: not-allowed;
  opacity: 0.45;
}

.list-pagination span {
  min-width: 90px;
  color: var(--kiosk-muted);
  font-size: var(--font-size-secondary);
  font-weight: var(--font-weight-regular);
  text-align: center;
}

.secondary-button {
  min-width: 180px;
  padding: 12px 24px;
}

@media (max-width: 760px) {
  .source-grid {
    grid-template-columns: 1fr;
    max-width: 480px;
    margin-top: 32px;
  }

  .selection-screen .source-button {
    min-height: 156px;
    display: grid;
    grid-template-columns: 64px minmax(0, 1fr);
    grid-template-rows: auto auto;
    justify-items: start;
    gap: 5px 16px;
    padding: 20px;
    text-align: left;
  }

  .document-list,
  .usb-screen .document-list {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  #retrieval .bluetooth-panel ol {
    grid-template-columns: 1fr;
  }

  #retrieval {
    width: calc(100% - 32px);
    gap: 8px;
    padding: 12px 0;
  }

  #retrieval .bluetooth-panel {
    padding: 12px 14px;
  }

  #retrieval .bluetooth-panel h3 {
    font-size: var(--font-size-h3);
  }

  #retrieval .bluetooth-panel li {
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  #retrieval .bluetooth-panel > p {
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  #retrieval .bluetooth-destination {
    display: none;
  }

  .document-button {
    min-height: 60px;
    padding: 8px 10px;
    font-size: var(--font-size-body);
  }

  .document-list {
    gap: 8px;
  }

  .list-pagination {
    gap: 8px;
  }

  .list-pagination .secondary-button {
    min-width: 88px;
  }

  .selection-screen .source-button .source-icon {
    width: 60px;
    height: 60px;
    grid-row: 1 / span 2;
  }

  .source-title {
    align-self: end;
  }

  .source-description {
    max-width: none;
    align-self: start;
  }
}

@media (max-width: 480px) {
  .kiosk-header {
    height: 64px;
    min-height: 64px;
    flex-basis: 64px;
    padding: 10px 16px;
  }

  #app > section:not(.hidden) {
    height: calc(100dvh - 64px);
    max-height: calc(100dvh - 64px);
  }

  .kiosk-brand-mark {
    width: 38px;
    height: 38px;
  }

  .kiosk-brand-name {
    font-size: var(--font-size-h5);
  }

  .kiosk-header-label {
    max-width: 108px;
    font-size: var(--font-size-small);
    text-align: right;
    line-height: var(--line-height-small);
  }

  .selection-screen {
    width: min(100% - 32px, 480px);
    min-height: 0;
    padding-top: 48px;
  }

  .selection-help {
    align-items: flex-start;
    padding: 16px;
  }

  #retrieval {
    padding: 20px;
  }
}

@media (max-width: 760px) {
  .selection-screen {
    padding: 32px 0 24px;
  }

  .source-grid {
    gap: 12px;
    margin-top: 24px;
  }

  .selection-screen .source-button {
    min-height: 100px;
    gap: 4px 12px;
    padding: 12px;
  }

  .selection-screen .source-button .source-icon {
    width: 48px;
    height: 48px;
  }

  .source-title {
    font-size: var(--font-size-h5);
  }

  .source-description {
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  .selection-help {
    gap: 12px;
    margin-top: 20px;
    padding: 14px;
  }
}

@media (max-height: 700px) {
  .selection-screen {
    padding-top: 18px;
    padding-bottom: 16px;
  }

  .selection-heading > p:last-child {
    margin-top: 10px;
    font-size: var(--font-size-body);
  }

  .source-grid {
    gap: 14px;
    margin-top: 20px;
  }

  .selection-screen .source-button {
    min-height: 164px;
    gap: 8px;
    padding: 18px 14px;
  }

  .source-icon {
    width: 58px;
    height: 58px;
  }

  .selection-help {
    gap: 12px;
    margin-top: 18px;
    padding: 12px 16px;
  }

  .selection-help-icon {
    width: 38px;
    height: 38px;
  }

  #retrieval {
    gap: 8px;
    padding-top: 12px;
    padding-bottom: 12px;
  }

  #retrieval .bluetooth-panel {
    padding: 12px 16px;
  }

  #retrieval .bluetooth-panel ol {
    margin-top: 4px;
    margin-bottom: 4px;
  }

  #retrieval .bluetooth-panel li,
  #retrieval .bluetooth-panel > p {
    margin-top: 3px;
    margin-bottom: 3px;
    line-height: var(--line-height-small);
  }

  #retrieval .status-message {
    padding: 8px;
  }

  .document-list {
    gap: 8px;
  }

  .document-button {
    min-height: 60px;
    padding: 8px 10px;
    font-size: var(--font-size-body);
  }

  .list-pagination {
    min-height: 40px;
  }

  .list-pagination .secondary-button {
    min-height: 36px;
  }
}

@media (max-width: 760px) and (max-height: 700px) {
  .selection-screen {
    padding-top: 12px;
    padding-bottom: 12px;
  }

  .selection-heading > p:last-child {
    margin-top: 8px;
    font-size: var(--font-size-secondary);
  }

  .source-grid {
    gap: 8px;
    margin-top: 14px;
  }

  .selection-screen .source-button {
    min-height: 74px;
    gap: 4px 10px;
    padding: 8px 10px;
  }

  .selection-screen .source-button .source-icon {
    width: 40px;
    height: 40px;
  }

  .source-title {
    font-size: var(--font-size-h5);
  }

  .source-description {
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  .selection-help {
    gap: 9px;
    margin-top: 12px;
    padding: 9px 12px;
  }

  .selection-help-icon {
    width: 32px;
    height: 32px;
  }

  .selection-help-copy > span {
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }
}

@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    scroll-behavior: auto !important;
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
````

## File: app/ui/assets/js/inactivity.js
````javascript
(() => {
  const standbyTimeoutMilliseconds = 3 * 60 * 1000;
  const startupSplashMilliseconds = 2500;
  const idleTimeoutMilliseconds = 5 * 60 * 1000;
  const warningSeconds = 5;
  const standbyScreen = document.querySelector("#standby-screen");
  const dialog = document.querySelector("#inactivity-dialog");
  const message = document.querySelector("#inactivity-message");
  const countdown = document.querySelector("#inactivity-countdown");
  const continueButton = document.querySelector("#inactivity-continue-button");
  let idleTimer = null;
  let standbyTimer = null;
  let startupTimer = null;
  let standbyFadeTimer = null;
  let selectionFadeTimer = null;
  let countdownTimer = null;
  let paymentActivityTimer = null;
  let expirationInProgress = false;
  let suspended = false;

  function parseResult(result) {
    return typeof result === "string" ? JSON.parse(result) : result;
  }

  function activeScreenId() {
    const activeScreen = document.querySelector("#app > section:not(.hidden)");
    return activeScreen ? activeScreen.id : null;
  }

  function clearIdleTimer() {
    if (idleTimer !== null) {
      window.clearTimeout(idleTimer);
      idleTimer = null;
    }
    if (paymentActivityTimer !== null) {
      window.clearTimeout(paymentActivityTimer);
      paymentActivityTimer = null;
    }
  }

  function clearStandbyTimer() {
    if (standbyTimer !== null) {
      window.clearTimeout(standbyTimer);
      standbyTimer = null;
    }
  }

  function standbyIsVisible() {
    return !standbyScreen.classList.contains("hidden") &&
      !standbyScreen.classList.contains("standby-fading");
  }

  function hideStandby() {
    if (!standbyIsVisible()) {
      return;
    }

    if (startupTimer !== null) {
      window.clearTimeout(startupTimer);
      startupTimer = null;
    }
    clearStandbyTimer();
    const selectionScreen = document.querySelector("#selection");
    if (activeScreenId() !== "selection") {
      window.kioskUI.show("selection");
    }
    selectionScreen.classList.remove("standby-wake-enter");
    void selectionScreen.offsetWidth;
    selectionScreen.classList.add("standby-wake-enter");
    standbyScreen.classList.add("standby-fading");
    standbyScreen.setAttribute("aria-hidden", "true");
    if (standbyFadeTimer !== null) {
      window.clearTimeout(standbyFadeTimer);
    }
    if (selectionFadeTimer !== null) {
      window.clearTimeout(selectionFadeTimer);
    }
    standbyFadeTimer = window.setTimeout(() => {
      standbyScreen.classList.add("hidden");
      standbyScreen.classList.remove("standby-fading");
      standbyFadeTimer = null;
    }, 450);
    selectionFadeTimer = window.setTimeout(() => {
      selectionScreen.classList.remove("standby-wake-enter");
      selectionFadeTimer = null;
    }, 500);
  }

  function showStandby() {
    standbyTimer = null;
    if (standbyFadeTimer !== null) {
      window.clearTimeout(standbyFadeTimer);
      standbyFadeTimer = null;
    }
    if (selectionFadeTimer !== null) {
      window.clearTimeout(selectionFadeTimer);
      selectionFadeTimer = null;
    }
    standbyScreen.classList.remove("standby-fading");
    document.querySelector("#selection").classList.remove("standby-wake-enter");
    standbyScreen.classList.remove("hidden");
    standbyScreen.setAttribute("aria-hidden", "false");
  }

  function resetCountdown() {
    if (countdownTimer !== null) {
      window.clearInterval(countdownTimer);
      countdownTimer = null;
    }
  }

  function schedulePaymentIdleReset() {
    if (activeScreenId() !== "payment-screen") {
      return;
    }
    if (paymentActivityTimer !== null) {
      window.clearTimeout(paymentActivityTimer);
    }
    paymentActivityTimer = window.setTimeout(() => {
      paymentActivityTimer = null;
      window.kioskUI.callBridge("resetPaymentIdleTimeout").catch((error) => {
        console.error(`Unable to reset the payment inactivity timer: ${String(error)}`);
      });
    }, 250);
  }

  function screenChanged(screenId) {
    clearIdleTimer();
    clearStandbyTimer();
    resetCountdown();
    expirationInProgress = false;
    if (suspended) {
      return;
    }
    if (!standbyIsVisible()) {
      standbyTimer = window.setTimeout(showStandby, standbyTimeoutMilliseconds);
    }
    if (dialog.open) {
      dialog.close();
    }
    if (screenId === "selection" || screenId === "thank-you-screen") {
      return;
    }
    schedulePaymentIdleReset();
    idleTimer = window.setTimeout(showWarning, idleTimeoutMilliseconds);
  }

  function recordActivity(event) {
    if (suspended || dialog.open || expirationInProgress) {
      return;
    }
    if (standbyIsVisible()) {
      hideStandby();
      if (event.type === "keydown") {
        event.preventDefault();
      }
    }
    screenChanged(activeScreenId());
  }

  function suspend() {
    suspended = true;
    clearIdleTimer();
    clearStandbyTimer();
    resetCountdown();
    expirationInProgress = false;
    if (dialog.open) {
      dialog.close();
    }
  }

  function resume() {
    if (!suspended) {
      return;
    }
    suspended = false;
    screenChanged(activeScreenId());
  }

  function showWarning() {
    const screenId = activeScreenId();
    if (!screenId || screenId === "selection" || screenId === "thank-you-screen") {
      screenChanged(screenId);
      return;
    }
    message.textContent =
      "Your session will return to the home screen in 5 seconds unless you continue.";
    countdown.innerHTML = `Returning in <strong>${warningSeconds}</strong> seconds.`;
    continueButton.disabled = false;
    dialog.showModal();

    let remainingSeconds = warningSeconds;
    countdownTimer = window.setInterval(() => {
      remainingSeconds -= 1;
      if (remainingSeconds <= 0) {
        resetCountdown();
        void expireSession();
        return;
      }
      countdown.innerHTML = `Returning in <strong>${remainingSeconds}</strong> seconds.`;
    }, 1000);
  }

  function showExpirationError(errorMessage) {
    expirationInProgress = false;
    resetCountdown();
    message.textContent = errorMessage;
    countdown.textContent = "";
    continueButton.textContent = "Continue Using Kiosk";
    continueButton.disabled = false;
  }

  async function expireSession() {
    expirationInProgress = true;
    continueButton.disabled = true;
    const screenId = activeScreenId();

    if (screenId === "printing-screen") {
      try {
        const completed = await window.printingUI.printAfterInactivity();
        if (completed) {
          return;
        }
        const status = document.querySelector("#printing-status").textContent;
        showExpirationError(
          status
            ? `The paid print job could not be completed automatically. ${status}`
            : "The paid print job could not be completed automatically. Please ask a kiosk attendant.",
        );
      } catch (error) {
        showExpirationError(
          `The paid print job could not be completed automatically: ${String(error)}`,
        );
      }
      return;
    }

    try {
      const result = parseResult(await window.kioskUI.callBridge("expireInactiveSession"));
      if (result.error) {
        showExpirationError(result.error);
        return;
      }
      if (!result.expired) {
        showExpirationError("The session could not be safely reset. Please ask a kiosk attendant.");
        return;
      }

      window.paymentUI.hide();
      window.printingUI.hide();
      window.bluetoothUI.hide();
      window.usbBrowser.reset();
      window.scanUI.reset();
      dialog.close();
      window.kioskUI.show("selection");

      const selectionStatus = document.querySelector("#selection-status");
      const returnedAmount = Number(result.returned_amount) || 0;
      selectionStatus.textContent = result.message || (returnedAmount > 0
        ? `Session expired. ₱${returnedAmount.toFixed(2)} was returned.`
        : "Session expired due to inactivity.");
      selectionStatus.classList.remove("hidden", "error");
      void window.sessionCleanup.showIfNeeded(result);
    } catch (error) {
      showExpirationError(
        `The session could not be safely reset: ${String(error)}. Please ask a kiosk attendant.`,
      );
    }
  }

  continueButton.addEventListener("click", () => {
    dialog.close();
    continueButton.textContent = "Continue Using Kiosk";
    hideStandby();
    screenChanged(activeScreenId());
  });
  dialog.addEventListener("cancel", (event) => {
    event.preventDefault();
  });

  ["pointerdown", "pointermove", "keydown", "input", "change", "touchstart", "wheel"]
    .forEach((eventName) => {
      document.addEventListener(eventName, recordActivity, {
        passive: eventName !== "keydown",
      });
    });

  window.kioskInactivity = { screenChanged, suspend, resume };
  screenChanged(activeScreenId());
  clearStandbyTimer();
  showStandby();
  startupTimer = window.setTimeout(() => {
    startupTimer = null;
    if (!suspended && standbyIsVisible()) {
      hideStandby();
      screenChanged(activeScreenId());
    }
  }, startupSplashMilliseconds);
})();
````

## File: scripts/build_windows.py
````python
import os
import platform
import shutil
import struct
import subprocess
import sys
import tomllib
import zlib
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
PACKAGE_STAGE = DIST / "msix-staging"
PACKAGE_MANIFEST = ROOT / "deploy" / "windows" / "Package.appxmanifest"


def _find_makeappx() -> Path:
    tool = shutil.which("MakeAppx.exe")
    if tool:
        return Path(tool)

    program_files = Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"))
    candidates = sorted(
        (program_files / "Windows Kits" / "10" / "bin").glob("*/x64/MakeAppx.exe")
    )
    if candidates:
        return candidates[-1]
    raise RuntimeError("MakeAppx.exe was not found. Install the Windows 10/11 SDK.")


def _write_png(path: Path, size: int) -> None:
    def chunk(name: bytes, data: bytes) -> bytes:
        checksum = zlib.crc32(name + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + name + data + struct.pack(">I", checksum)

    row = b"\x00" + bytes((36, 91, 128, 255)) * size
    header = struct.pack(">2I5B", size, size, 8, 6, 0, 0, 0)
    image = b"\x89PNG\r\n\x1a\n"
    image += chunk(b"IHDR", header)
    image += chunk(b"IDAT", zlib.compress(row * size))
    image += chunk(b"IEND", b"")
    path.write_bytes(image)


def _package_version() -> str:
    with (ROOT / "pyproject.toml").open("rb") as project_file:
        version = tomllib.load(project_file)["project"]["version"]
    parts = version.split(".")
    if len(parts) != 3 or not all(part.isdigit() for part in parts):
        raise ValueError(f"MSIX requires a three-part numeric version, got {version!r}.")
    return f"{version}.0"


def _package_architecture() -> str:
    if struct.calcsize("P") == 4:
        return "x86"
    machine = platform.machine().lower()
    architectures = {
        "amd64": "x64",
        "x86_64": "x64",
        "arm64": "arm64",
        "aarch64": "arm64",
        "x86": "x86",
        "i386": "x86",
        "i686": "x86",
    }
    try:
        return architectures[machine]
    except KeyError as error:
        raise RuntimeError(f"Unsupported Windows package architecture: {machine}") from error


def _stage_package(executable_directory: Path) -> None:
    if PACKAGE_STAGE.exists():
        shutil.rmtree(PACKAGE_STAGE)
    PACKAGE_STAGE.mkdir(parents=True)

    for source in executable_directory.iterdir():
        destination = PACKAGE_STAGE / source.name
        if source.is_dir():
            shutil.copytree(source, destination)
        else:
            shutil.copy2(source, destination)

    assets = PACKAGE_STAGE / "Assets"
    assets.mkdir()
    _write_png(assets / "StoreLogo.png", 50)
    _write_png(assets / "Square44x44Logo.png", 44)
    _write_png(assets / "Square150x150Logo.png", 150)

    publisher = escape(os.environ.get("KIOSK_MSIX_PUBLISHER", "CN=Self-Service-Printer-Kiosk"))
    manifest = PACKAGE_MANIFEST.read_text(encoding="utf-8")
    manifest = manifest.replace("@@PUBLISHER@@", publisher)
    manifest = manifest.replace("@@VERSION@@", _package_version())
    manifest = manifest.replace("@@ARCHITECTURE@@", _package_architecture())
    (PACKAGE_STAGE / "AppxManifest.xml").write_text(manifest, encoding="utf-8")


def main() -> None:
    DIST.mkdir(exist_ok=True)
    executable_directory = DIST / "Kiosk"
    subprocess.run(
        [
            sys.executable,
            "-m",
            "PyInstaller",
            "--noconfirm",
            "--clean",
            "--noconsole",
            "--onedir",
            "--name",
            "Kiosk",
            "--add-data",
            f"{ROOT / 'app' / 'ui'};app/ui",
            "--collect-submodules",
            "mpremote",
            "--collect-submodules",
            "winrt.windows.devices.bluetooth.rfcomm",
            "--collect-submodules",
            "winrt.windows.networking.sockets",
            "--collect-submodules",
            "winrt.windows.storage.streams",
            "--hidden-import",
            "serial.tools.list_ports",
            "--hidden-import",
            "serial.tools.list_ports_windows",
            "--hidden-import",
            "serial.serialwin32",
            str(ROOT / "app" / "main.py"),
        ],
        cwd=ROOT,
        check=True,
    )
    _stage_package(executable_directory)

    package_path = DIST / "Kiosk.msix"
    subprocess.run(
        [
            str(_find_makeappx()),
            "pack",
            "/d",
            str(PACKAGE_STAGE),
            "/p",
            str(package_path),
            "/o",
        ],
        cwd=ROOT,
        check=True,
    )
    print(f"Created unsigned MSIX: {package_path}")
    print("Sign it with a trusted certificate before installing it on the kiosk.")


if __name__ == "__main__":
    main()
````

## File: tests/unit/test_bluetooth_print_cleanup.py
````python
import csv
import json
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

import pymupdf as fitz
import pytest

from app.config.settings import KioskSettings
from app.core.errors.exceptions import PrinterIssueError
from app.core.state_machine.states import KioskState
from app.modules.printing.models import PrintStatus
from app.modules.retrieval.usb.preview import PDFPreviewSession
from app.ui.web_bridge import KioskBridge


@pytest.fixture
def bridge(tmp_path: Path):
    with (
        patch("app.ui.web_bridge.BluetoothRetrievalService.start"),
        patch("app.ui.web_bridge.BluetoothRetrievalService.stop"),
    ):
        instance = KioskBridge(
            KioskSettings(
                temp_directory=tmp_path / "session_data",
                transactions_directory=tmp_path / "transactions",
                uploads_directory=tmp_path / "bluetooth_uploads",
                payment_adapter="mock",
                printer_adapter="mock",
            )
        )
        instance.settings.uploads_directory.mkdir()
        yield instance
        instance.stop()


def _create_pdf(path: Path) -> None:
    with fitz.open() as document:
        document.new_page()
        document.save(path)


def _set_printing_state(bridge: KioskBridge, document_path: Path) -> None:
    transaction = bridge.transactions.create()
    for state in (
        KioskState.RETRIEVAL,
        KioskState.PRICE_PROCESSING,
        KioskState.PAYMENT,
        KioskState.PRINTING,
    ):
        bridge.transactions.transition(state)
    transaction.document_path = document_path
    transaction.document_name = document_path.name
    transaction.original_printing_cost = Decimal("10.25")
    transaction.rounding_adjustment = Decimal("0.25")
    transaction.amount_due = Decimal("10.50")
    transaction.amount_received = Decimal("10.50")
    bridge._selected_print_pages = (1,)


def test_bluetooth_files_are_removed_after_successful_print_and_finish(
    bridge: KioskBridge,
    tmp_path: Path,
) -> None:
    upload_directory = bridge.settings.uploads_directory
    printed_file = upload_directory / "printed.pdf"
    other_file = upload_directory / "older-received-file.docx"
    pending_transfer = upload_directory / ".bluetooth-active.part"
    temporary_note = upload_directory / "temporary-note.tmp"
    _create_pdf(printed_file)
    other_file.write_bytes(b"received earlier")
    pending_transfer.write_bytes(b"incomplete transfer")
    temporary_note.write_bytes(b"temporary")

    bridge._summary_source = "bluetooth"
    bridge._preview_session = PDFPreviewSession(printed_file)
    _set_printing_state(bridge, printed_file)
    with patch.object(
        bridge.usb,
        "list_devices",
        return_value=[Path("E:\\")],
    ), patch.object(
        bridge.printing,
        "print_document",
        return_value=PrintStatus(
            status="submitted",
            message="Checking printer status.",
            job_token="test-job",
        ),
    ), patch.object(
        bridge.printing,
        "get_status",
        return_value=PrintStatus(status="completed", message="Printed."),
    ):
        submitted = json.loads(bridge.printDocument())
        assert submitted["status"] == "submitted"
        printed = json.loads(bridge.printJobStatus())
        assert printed["completed"] is True
        assert printed_file.exists()

        finished = json.loads(bridge.finishTransaction())

    assert finished["finished"] is True
    assert finished["usb_removal_required"] is True
    assert not printed_file.exists()
    assert not other_file.exists()
    assert not temporary_note.exists()
    assert pending_transfer.exists()
    records = [
        json.loads(line)
        for line in (bridge.settings.temp_directory / "transactions.jsonl").read_text(
            encoding="utf-8"
        ).splitlines()
    ]
    assert len(records) == 1
    assert records[0]["event"] == "print_sale"
    assert records[0]["original_printing_cost"] == "10.25"
    assert records[0]["rounding_adjustment"] == "0.25"
    assert records[0]["final_payable_amount"] == "10.50"
    assert records[0]["amount_received"] == "10.50"
    with (bridge.settings.transactions_directory / "transactions.csv").open(
        encoding="utf-8-sig", newline=""
    ) as stream:
        csv_records = list(csv.DictReader(stream))
    assert len(csv_records) == 1
    assert csv_records[0]["Transaction ID"] == records[0]["transaction_id"]
    assert csv_records[0]["Document Name"] == "printed.pdf"
    assert csv_records[0]["Total Pages"] == "1"
    assert csv_records[0]["Print Mode"] == "Colored"
    assert csv_records[0]["Total Amount (PHP)"] == "10.50"
    assert csv_records[0]["Amount Paid (PHP)"] == "10.50"
    assert csv_records[0]["Change (PHP)"] == "0.00"


def test_any_successful_print_removes_bluetooth_receive_files(
    bridge: KioskBridge,
    tmp_path: Path,
) -> None:
    uploaded_file = bridge.settings.uploads_directory / "stale-received.pdf"
    uploaded_file.write_bytes(b"remove after the session ends")
    document = tmp_path / "usb.pdf"
    _create_pdf(document)
    bridge._summary_source = "usb"
    _set_printing_state(bridge, document)

    with patch.object(
        bridge.printing,
        "print_document",
        return_value=PrintStatus(
            status="submitted",
            message="Checking printer status.",
            job_token="test-job",
        ),
    ), patch.object(
        bridge.printing,
        "get_status",
        return_value=PrintStatus(status="completed", message="Printed."),
    ):
        assert json.loads(bridge.printDocument())["status"] == "submitted"
        assert json.loads(bridge.printJobStatus())["completed"] is True
        assert json.loads(bridge.finishTransaction())["finished"] is True

    assert not uploaded_file.exists()


def test_cancelling_payment_cleans_bluetooth_files_and_requests_usb_removal(
    bridge: KioskBridge,
) -> None:
    uploaded_file = bridge.settings.uploads_directory / "received.pdf"
    uploaded_file.write_bytes(b"received document")
    transaction = bridge.transactions.create()
    bridge.transactions.transition(KioskState.RETRIEVAL)
    bridge.transactions.transition(KioskState.PRICE_PROCESSING)
    transaction.amount_due = Decimal("5.00")
    bridge.payment.start()

    with patch.object(bridge.usb, "list_devices", return_value=[Path("F:\\")]):
        cancelled = json.loads(bridge.cancelPaymentTransaction())

    assert cancelled["cancelled"] is True
    assert cancelled["usb_removal_required"] is True
    assert not uploaded_file.exists()
    assert bridge.transactions.current is None
    assert not (bridge.settings.transactions_directory / "transactions.csv").exists()


def test_inactivity_cleans_bluetooth_files_and_checks_for_usb_removal(
    bridge: KioskBridge,
) -> None:
    uploaded_file = bridge.settings.uploads_directory / "received.pdf"
    uploaded_file.write_bytes(b"received document")
    bridge.transactions.create()
    bridge.transactions.transition(KioskState.RETRIEVAL)

    with patch.object(bridge.usb, "list_devices", return_value=[]):
        expired = json.loads(bridge.expireInactiveSession())

    assert expired["expired"] is True
    assert expired["usb_removal_required"] is False
    assert not uploaded_file.exists()


def test_post_session_cleanup_waits_until_usb_drive_is_removed(
    bridge: KioskBridge,
) -> None:
    with patch.object(
        bridge.usb,
        "list_devices",
        side_effect=[[Path("F:\\")], []],
    ):
        waiting = json.loads(bridge.checkPostSessionCleanup())
        ready = json.loads(bridge.checkPostSessionCleanup())

    assert waiting["ready"] is False
    assert waiting["usb_removal_required"] is True
    assert ready["ready"] is True
    assert ready["usb_removal_required"] is False


def test_inactivity_expiry_returns_cash_and_resets_active_payment(
    bridge: KioskBridge,
) -> None:
    transaction = bridge.transactions.create()
    bridge.transactions.transition(KioskState.RETRIEVAL)
    bridge.transactions.transition(KioskState.PRICE_PROCESSING)
    transaction.amount_due = Decimal("5.00")
    bridge.payment.start()
    transaction.amount_received = Decimal("3.00")
    bridge.payment_idle_monitor.start()

    with patch.object(bridge.usb, "list_devices", return_value=[]):
        expired = json.loads(bridge.expireInactiveSession())

    assert expired["expired"] is True
    assert expired["returned_amount"] == "3.00"
    assert expired["usb_removal_required"] is False
    assert bridge.transactions.current is None
    assert not bridge.payment_idle_monitor.timer.isActive()


def test_inactivity_expiry_does_not_discard_a_paid_print_job(
    bridge: KioskBridge,
    tmp_path: Path,
) -> None:
    document = tmp_path / "paid.pdf"
    _create_pdf(document)
    _set_printing_state(bridge, document)

    expired = json.loads(bridge.expireInactiveSession())

    assert "must be submitted" in expired["error"]
    assert bridge.transactions.current is not None
    assert bridge.transactions.current.state is KioskState.PRINTING


def test_failed_sale_recording_keeps_completed_transaction_for_retry(
    bridge: KioskBridge,
    tmp_path: Path,
) -> None:
    document = tmp_path / "paid.pdf"
    _create_pdf(document)
    _set_printing_state(bridge, document)
    bridge.transactions.transition(KioskState.COMPLETION)

    with patch("app.ui.web_bridge.append_audit_event", side_effect=OSError("disk full")):
        result = json.loads(bridge.finishTransaction())

    assert "could not be recorded" in result["error"]
    assert bridge.transactions.current is not None
    assert bridge.transactions.current.state is KioskState.COMPLETION
    assert not bridge.transactions.current.sale_recorded


def test_failed_csv_recording_keeps_completed_transaction_for_retry(
    bridge: KioskBridge,
    tmp_path: Path,
) -> None:
    document = tmp_path / "paid.pdf"
    _create_pdf(document)
    _set_printing_state(bridge, document)
    bridge.transactions.transition(KioskState.COMPLETION)

    with patch.object(
        bridge.transaction_csv_logger,
        "append_transaction",
        side_effect=OSError("disk full"),
    ):
        result = json.loads(bridge.finishTransaction())

    assert "could not be recorded" in result["error"]
    assert bridge.transactions.current is not None
    assert bridge.transactions.current.state is KioskState.COMPLETION
    assert bridge.transactions.current.sale_recorded
    assert not bridge.transactions.current.csv_recorded
    assert json.loads(bridge.finishTransaction())["finished"] is True
    with (bridge.settings.transactions_directory / "transactions.csv").open(
        encoding="utf-8-sig", newline=""
    ) as stream:
        assert len(list(csv.DictReader(stream))) == 1


def test_uncompleted_print_is_not_logged_to_csv(
    bridge: KioskBridge,
    tmp_path: Path,
) -> None:
    document = tmp_path / "paid.pdf"
    _create_pdf(document)
    _set_printing_state(bridge, document)

    with patch.object(
        bridge.printing,
        "print_document",
        return_value=PrintStatus(status="failed", message="Printer failed."),
    ):
        assert json.loads(bridge.printDocument())["completed"] is False
        assert "has not completed" in json.loads(bridge.finishTransaction())["error"]

    assert not (bridge.settings.transactions_directory / "transactions.csv").exists()


def test_submitted_print_waits_for_spooler_before_finalizing(
    bridge: KioskBridge,
    tmp_path: Path,
) -> None:
    document = tmp_path / "paid.pdf"
    _create_pdf(document)
    _set_printing_state(bridge, document)
    transaction = bridge.transactions.require_active()

    with patch.object(
        bridge.printing,
        "print_document",
        return_value=PrintStatus(status="submitted", job_token="pending-job"),
    ) as print_document, patch.object(
        bridge.printing,
        "get_status",
        return_value=PrintStatus(status="submitted", message="Still printing."),
    ):
        submitted = json.loads(bridge.printDocument())
        duplicate = json.loads(bridge.printDocument())
        status = json.loads(bridge.printJobStatus())
        finish = json.loads(bridge.finishTransaction())

    assert submitted["completed"] is False
    assert duplicate["status"] == "submitted"
    assert status["completed"] is False
    assert finish["error"] == "The print job has not completed."
    print_document.assert_called_once()
    assert bridge.transactions.current is transaction
    assert transaction.print_status == "submitted"
    assert not (bridge.settings.transactions_directory / "transactions.csv").exists()


def test_printer_error_locks_paid_transaction_and_prevents_reprinting(
    bridge: KioskBridge,
    tmp_path: Path,
    caplog: pytest.LogCaptureFixture,
) -> None:
    document = tmp_path / "paid.pdf"
    _create_pdf(document)
    _set_printing_state(bridge, document)
    transaction = bridge.transactions.require_active()

    with patch.object(
        bridge.printing,
        "print_document",
        side_effect=PrinterIssueError("paper_out", "Windows status 0x10"),
    ) as print_document:
        first = json.loads(bridge.printDocument())
        second = json.loads(bridge.printDocument())

    assert first["printer_attention_required"] is True
    assert first["message"] == (
        "The printer is out of paper. Please contact the kiosk attendant."
    )
    assert "Windows status" not in first["message"]
    assert second["printer_attention_required"] is True
    print_document.assert_called_once()
    assert bridge.transactions.current is transaction
    assert transaction.print_status == "attention_required"
    assert transaction.printer_issue_code == "paper_out"
    assert transaction.amount_received == Decimal("10.50")
    assert str(transaction.session_id) in caplog.text
    assert "paper_out" in caplog.text
    assert json.loads(bridge.finishTransaction())["error"] == (
        "The print job has not completed."
    )


def test_unclassified_print_error_locks_paid_transaction_and_hides_diagnostics(
    bridge: KioskBridge,
    tmp_path: Path,
) -> None:
    document = tmp_path / "paid.pdf"
    _create_pdf(document)
    _set_printing_state(bridge, document)
    transaction = bridge.transactions.require_active()

    with patch.object(
        bridge.printing,
        "print_document",
        side_effect=RuntimeError("internal printer detail"),
    ) as print_document:
        first = json.loads(bridge.printDocument())
        second = json.loads(bridge.printDocument())

    assert first["printer_attention_required"] is True
    assert first["message"] == (
        "We encountered a problem while printing your document. "
        "Please contact the kiosk attendant."
    )
    assert "internal printer detail" not in first["message"]
    assert second["printer_attention_required"] is True
    print_document.assert_called_once()
    assert bridge.transactions.current is transaction
    assert transaction.print_status == "attention_required"
    assert transaction.amount_received == Decimal("10.50")
````

## File: tests/unit/test_bluetooth_retrieval.py
````python
import asyncio
from unittest.mock import patch

import pytest

from app.config import settings as settings_module
from app.config.settings import KioskSettings
from app.modules.retrieval.bluetooth import obex as obex_module
from app.modules.retrieval.bluetooth.obex import OBEXObjectPushSession
from app.modules.retrieval.bluetooth.service import (
    BLUETOOTH_ASSISTANCE_STATUS,
    BLUETOOTH_STOPPED_STATUS,
    NO_BLUETOOTH_STATUS,
    BluetoothRetrievalService,
)
from app.ui.web_bridge import KioskBridge


def _packet(opcode: int, payload: bytes = b"") -> bytes:
    length = len(payload) + 3
    return bytes((opcode,)) + length.to_bytes(2, "big") + payload


def _name_header(filename: str) -> bytes:
    value = (filename + "\x00").encode("utf-16-be")
    return b"\x01" + (len(value) + 3).to_bytes(2, "big") + value


def _length_header(length: int) -> bytes:
    return b"\xC3" + length.to_bytes(4, "big")


def _body_header(identifier: int, content: bytes) -> bytes:
    return bytes((identifier,)) + (len(content) + 3).to_bytes(2, "big") + content


def _connect(session: OBEXObjectPushSession) -> None:
    response, saved_path, disconnected = session.process_packet(
        _packet(0x80, b"\x10\x00\x10\x00")
    )
    assert response[0] == 0xA0
    assert saved_path is None
    assert not disconnected


def test_receives_segmented_pdf_and_saves_it_atomically(tmp_path) -> None:
    content = b"%PDF-1.7 kiosk test"
    settings = KioskSettings(uploads_directory=tmp_path)
    session = OBEXObjectPushSession(settings)
    _connect(session)

    response, saved_path, disconnected = session.process_packet(
        _packet(
            0x02,
            _name_header("receipt.pdf")
            + _length_header(len(content))
            + _body_header(0x48, content[:8]),
        )
    )
    assert response[0] == 0x90
    assert saved_path is None
    assert not disconnected
    assert not list(tmp_path.glob("*.pdf"))

    response, saved_path, disconnected = session.process_packet(
        _packet(0x82, _body_header(0x49, content[8:]))
    )

    assert response[0] == 0xA0
    assert saved_path == tmp_path / "receipt.pdf"
    assert saved_path.read_bytes() == content
    assert not disconnected
    assert not list(tmp_path.glob("*.part"))


@pytest.mark.parametrize("filename", ["document.doc", "document.docx"])
def test_receives_word_documents(tmp_path, filename: str) -> None:
    content = b"word document"
    session = OBEXObjectPushSession(KioskSettings(uploads_directory=tmp_path))
    _connect(session)

    response, saved_path, disconnected = session.process_packet(
        _packet(0x82, _name_header(filename) + _body_header(0x49, content))
    )

    assert response[0] == 0xA0
    assert saved_path == tmp_path / filename
    assert saved_path.read_bytes() == content
    assert not disconnected


def test_sanitizes_incoming_path_and_preserves_existing_file(tmp_path) -> None:
    (tmp_path / "receipt.pdf").write_bytes(b"existing")
    session = OBEXObjectPushSession(KioskSettings(uploads_directory=tmp_path))
    _connect(session)

    response, saved_path, _ = session.process_packet(
        _packet(0x82, _name_header(r"..\..\receipt.pdf") + _body_header(0x49, b"%PDF"))
    )

    assert response[0] == 0xA0
    assert saved_path == tmp_path / "receipt (1).pdf"
    assert (tmp_path / "receipt.pdf").read_bytes() == b"existing"
    assert saved_path.read_bytes() == b"%PDF"


def test_rejects_non_pdf_and_cleans_partial_file(tmp_path) -> None:
    session = OBEXObjectPushSession(KioskSettings(uploads_directory=tmp_path))
    _connect(session)

    response, saved_path, _ = session.process_packet(
        _packet(0x82, _name_header("image.jpg") + _body_header(0x49, b"image"))
    )

    assert response[0] == 0xCF
    assert saved_path is None
    assert session.last_error == "Only supported document types can be received."
    assert list(tmp_path.iterdir()) == []


def test_rejects_file_over_size_limit(tmp_path) -> None:
    session = OBEXObjectPushSession(
        KioskSettings(uploads_directory=tmp_path, max_document_bytes=4)
    )
    _connect(session)

    response, saved_path, _ = session.process_packet(
        _packet(0x82, _name_header("large.pdf") + _length_header(5))
    )

    assert response[0] == 0xCD
    assert saved_path is None
    assert list(tmp_path.iterdir()) == []


def test_rejects_mismatched_transfer_length_and_removes_partial(tmp_path) -> None:
    session = OBEXObjectPushSession(KioskSettings(uploads_directory=tmp_path))
    _connect(session)
    session.process_packet(
        _packet(0x02, _name_header("receipt.pdf") + _length_header(20) + _body_header(0x48, b"data"))
    )

    response, saved_path, _ = session.process_packet(
        _packet(0x82, _body_header(0x49, b"more"))
    )

    assert response[0] == 0xC0
    assert saved_path is None
    assert list(tmp_path.iterdir()) == []


def test_rejects_oversized_body_without_length_header(tmp_path) -> None:
    session = OBEXObjectPushSession(
        KioskSettings(uploads_directory=tmp_path, max_document_bytes=4)
    )
    _connect(session)

    response, saved_path, _ = session.process_packet(
        _packet(0x82, _name_header("large.pdf") + _body_header(0x49, b"12345"))
    )

    assert response[0] == 0xCD
    assert saved_path is None
    assert list(tmp_path.iterdir()) == []


def test_cleans_partial_file_when_atomic_publish_fails(monkeypatch, tmp_path) -> None:
    session = OBEXObjectPushSession(KioskSettings(uploads_directory=tmp_path))
    _connect(session)

    def fail_link(source, destination) -> None:
        raise PermissionError("test publish failure")

    monkeypatch.setattr(obex_module.os, "link", fail_link)
    response, saved_path, _ = session.process_packet(
        _packet(0x82, _name_header("receipt.pdf") + _body_header(0x49, b"%PDF"))
    )

    assert response[0] == 0xD0
    assert saved_path is None
    assert session.last_error == "Unable to save the incoming Bluetooth file."
    assert list(tmp_path.iterdir()) == []


def test_lists_only_supported_documents(tmp_path) -> None:
    (tmp_path / "receipt.pdf").write_bytes(b"pdf")
    (tmp_path / "report.doc").write_bytes(b"doc")
    (tmp_path / "report.docx").write_bytes(b"docx")
    (tmp_path / "photo.jpg").write_bytes(b"image")

    documents = BluetoothRetrievalService(KioskSettings(uploads_directory=tmp_path)).list_documents()

    assert [path.name for path in documents] == ["receipt.pdf", "report.doc", "report.docx"]


def test_only_configured_file_types_can_be_published(tmp_path) -> None:
    (tmp_path / "receipt.pdf").write_bytes(b"pdf")
    (tmp_path / "photo.jpg").write_bytes(b"image")
    settings = KioskSettings(
        uploads_directory=tmp_path,
        supported_extensions=(".jpg",),
    )

    assert [path.name for path in BluetoothRetrievalService(settings).list_documents()] == [
        "photo.jpg"
    ]


def test_packaged_paths_use_local_app_data(monkeypatch, tmp_path) -> None:
    monkeypatch.setattr(settings_module.sys, "frozen", True, raising=False)
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    monkeypatch.delenv("KIOSK_UPLOADS_DIRECTORY", raising=False)
    monkeypatch.delenv("KIOSK_TEMP_DIRECTORY", raising=False)
    monkeypatch.delenv("KIOSK_TRANSACTIONS_DIRECTORY", raising=False)

    settings = KioskSettings(_env_file=None)

    assert settings.uploads_directory == tmp_path / "SelfServicePrinterKiosk" / "uploads"
    assert settings.temp_directory == tmp_path / "SelfServicePrinterKiosk" / "session_data"
    assert settings.transactions_directory == (
        tmp_path / "SelfServicePrinterKiosk" / "transactions"
    )


def test_non_windows_receiver_reports_no_bluetooth(monkeypatch, tmp_path) -> None:
    monkeypatch.setattr("app.modules.retrieval.bluetooth.service.sys.platform", "linux")
    service = BluetoothRetrievalService(KioskSettings(uploads_directory=tmp_path))

    service.start()

    assert service.status == NO_BLUETOOTH_STATUS


def test_receiver_starts_off_and_returns_to_off_when_stopped(tmp_path) -> None:
    service = BluetoothRetrievalService(KioskSettings(uploads_directory=tmp_path))

    assert service.status == BLUETOOTH_STOPPED_STATUS

    service.stop()

    assert service.status == BLUETOOTH_STOPPED_STATUS


def test_bridge_starts_bluetooth_receiver_on_demand(tmp_path) -> None:
    settings = KioskSettings(
        temp_directory=tmp_path / "session_data",
        uploads_directory=tmp_path / "uploads",
        payment_adapter="mock",
        printer_adapter="mock",
    )
    with (
        patch("app.ui.web_bridge.BluetoothRetrievalService.start") as start,
        patch("app.ui.web_bridge.BluetoothRetrievalService.stop") as stop,
    ):
        bridge = KioskBridge(settings)
        start.assert_not_called()

        bridge.startBluetoothReceiver()
        start.assert_called_once()

        bridge.stopBluetoothReceiver()
        stop.assert_called_once()


def test_missing_bluetooth_radio_reports_friendly_status(monkeypatch, tmp_path) -> None:
    monkeypatch.setattr("app.modules.retrieval.bluetooth.service.sys.platform", "win32")
    service = BluetoothRetrievalService(KioskSettings(uploads_directory=tmp_path))
    monkeypatch.setattr(service, "_has_bluetooth_radio", lambda: False)

    service.start()

    assert service.status == "No bluetooth detected"
    assert service._thread is None


def test_bluetooth_receiver_start_failure_reports_assistance(monkeypatch, tmp_path) -> None:
    service = BluetoothRetrievalService(KioskSettings(uploads_directory=tmp_path))

    def fail_to_run(coroutine):
        coroutine.close()
        raise RuntimeError("WinRT failure")

    with patch.object(asyncio, "run", side_effect=fail_to_run):
        service._run_server()

    assert service.status == BLUETOOTH_ASSISTANCE_STATUS
````

## File: app/modules/retrieval/bluetooth/service.py
````python
import asyncio
import ctypes
import logging
import sys
import threading
from pathlib import Path
from typing import Any

from app.config.settings import KioskSettings
from app.core.errors.exceptions import HardwareError
from app.modules.retrieval.bluetooth.obex import OBEXObjectPushSession

logger = logging.getLogger(__name__)

NO_BLUETOOTH_STATUS = "No bluetooth detected"
BLUETOOTH_ASSISTANCE_STATUS = "Bluetooth not turned on, ask for assistance."
BLUETOOTH_STOPPED_STATUS = "Bluetooth receiver is off."


class BluetoothRetrievalService:
    def __init__(self, settings: KioskSettings) -> None:
        self.settings = settings
        self._status = BLUETOOTH_STOPPED_STATUS
        self._status_lock = threading.Lock()
        self._thread: threading.Thread | None = None
        self._loop: asyncio.AbstractEventLoop | None = None
        self._shutdown: asyncio.Event | None = None
        self._stop_requested = threading.Event()

    @property
    def status(self) -> str:
        with self._status_lock:
            return self._status

    def start(self) -> None:
        if sys.platform != "win32":
            self._set_status(NO_BLUETOOTH_STATUS)
            return

        if self._thread and self._thread.is_alive():
            return

        try:
            if not self._has_bluetooth_radio():
                self._set_status(NO_BLUETOOTH_STATUS)
                return
        except OSError:
            logger.exception("Could not detect a Windows Bluetooth radio")
            self._set_status(BLUETOOTH_ASSISTANCE_STATUS)
            return

        try:
            self.settings.uploads_directory.mkdir(parents=True, exist_ok=True)
        except OSError:
            logger.exception("Could not access the Bluetooth receive folder")
            self._set_status(BLUETOOTH_ASSISTANCE_STATUS)
            return

        self._stop_requested.clear()
        self._set_status("Bluetooth receiver is starting.")
        self._thread = threading.Thread(
            target=self._run_server, name="Bluetooth OPP receiver", daemon=True
        )
        self._thread.start()

    def restart(self) -> None:
        self.stop()
        if self._thread and self._thread.is_alive():
            self._set_status(BLUETOOTH_ASSISTANCE_STATUS)
            raise HardwareError("Bluetooth receiver is still stopping; try again shortly.")
        self.start()

    def stop(self) -> None:
        self._stop_requested.set()
        loop = self._loop
        shutdown = self._shutdown
        if loop and shutdown:
            loop.call_soon_threadsafe(shutdown.set)
        thread = self._thread
        if thread and thread is not threading.current_thread():
            thread.join(timeout=3)
        if thread and thread.is_alive():
            self._set_status(BLUETOOTH_ASSISTANCE_STATUS)
            return
        self._thread = None
        self._set_status(BLUETOOTH_STOPPED_STATUS)

    def _run_server(self) -> None:
        try:
            asyncio.run(self._serve())
        except Exception:
            logger.exception("Bluetooth OPP receiver stopped unexpectedly")
            self._set_status(BLUETOOTH_ASSISTANCE_STATUS)
        finally:
            self._loop = None
            self._shutdown = None

    async def _serve(self) -> None:
        from winrt.windows.devices.bluetooth.rfcomm import (
            RfcommServiceId,
            RfcommServiceProvider,
        )
        from winrt.windows.networking.sockets import (
            SocketProtectionLevel,
            StreamSocketListener,
        )

        loop = asyncio.get_running_loop()
        shutdown = asyncio.Event()
        self._loop = loop
        self._shutdown = shutdown
        provider = await RfcommServiceProvider.create_async(RfcommServiceId.obex_object_push)
        listener = StreamSocketListener()
        active = False
        tasks: set[asyncio.Task[None]] = set()

        def schedule_connection(sender: Any, event: Any) -> None:
            client = event.socket

            def accept() -> None:
                nonlocal active
                if active or shutdown.is_set():
                    client.close()
                    return

                active = True
                provider.stop_advertising()
                task = asyncio.create_task(self._receive_connection(client))
                tasks.add(task)

                def complete(finished: asyncio.Task[None]) -> None:
                    nonlocal active
                    tasks.discard(finished)
                    active = False
                    if not shutdown.is_set():
                        try:
                            provider.start_advertising(listener, True)
                        except Exception:
                            logger.exception("Unable to resume Bluetooth OPP advertising")
                            self._set_status(BLUETOOTH_ASSISTANCE_STATUS)
                        else:
                            if not self.status.startswith(
                                (
                                    "Received ",
                                    "Transfer rejected:",
                                    "Bluetooth transfer failed:",
                                    "Bluetooth transfer interrupted:",
                                )
                            ):
                                self._set_status("Ready to receive a Bluetooth file.")

                task.add_done_callback(complete)

            loop.call_soon_threadsafe(accept)

        event_token = listener.add_connection_received(schedule_connection)
        try:
            await listener.bind_service_name_async(
                provider.service_id.as_string(),
                SocketProtectionLevel.BLUETOOTH_ENCRYPTION_ALLOW_NULL_AUTHENTICATION,
            )
            provider.start_advertising(listener, True)
            self._set_status("Ready to receive a Bluetooth file.")
            if self._stop_requested.is_set():
                shutdown.set()
            await shutdown.wait()
        finally:
            provider.stop_advertising()
            listener.remove_connection_received(event_token)
            listener.close()
            for task in tasks:
                task.cancel()
            if tasks:
                await asyncio.gather(*tasks, return_exceptions=True)

    async def _receive_connection(self, client: Any) -> None:
        from winrt.windows.storage.streams import DataReader, DataWriter

        session = OBEXObjectPushSession(self.settings)
        reader = DataReader(client.input_stream)
        writer = DataWriter(client.output_stream)
        last_saved_path: Path | None = None
        try:
            self._set_status("Receiving a Bluetooth transfer...")
            while True:
                packet = await self._read_packet(reader)
                response, saved_path, disconnected = session.process_packet(packet)
                await self._write_packet(writer, response)
                if session.last_error:
                    self._set_status(f"Transfer rejected: {session.last_error}")
                    return
                if saved_path:
                    last_saved_path = saved_path
                    self._set_status(f"Received {saved_path.name}. Ready for another file.")
                if disconnected:
                    return
        except (ConnectionError, OSError) as error:
            if last_saved_path is not None:
                self._set_status(f"Received {last_saved_path.name}. Ready for another file.")
            else:
                self._set_status(f"Bluetooth transfer interrupted: {error}")
        except Exception as error:
            logger.exception("Bluetooth OPP transfer failed")
            self._set_status(f"Bluetooth transfer failed: {error}")
        finally:
            session.close()
            reader.close()
            writer.close()
            client.close()

    async def _read_packet(self, reader: Any) -> bytes:
        header = await self._read_exact(reader, 3)
        packet_length = int.from_bytes(header[1:3], "big")
        if packet_length < 3 or packet_length > 65535:
            raise ConnectionError("Invalid Bluetooth OBEX packet length.")
        return header + await self._read_exact(reader, packet_length - 3)

    async def _read_exact(self, reader: Any, size: int) -> bytes:
        if size == 0:
            return b""
        loaded = await reader.load_async(size)
        if loaded != size:
            raise ConnectionError("Bluetooth device closed the transfer.")
        buffer = bytearray(size)
        reader.read_bytes(buffer)
        return bytes(buffer)

    async def _write_packet(self, writer: Any, packet: bytes) -> None:
        writer.write_bytes(packet)
        await writer.store_async()
        await writer.flush_async()

    def _set_status(self, status: str) -> None:
        with self._status_lock:
            self._status = status

    @staticmethod
    def _has_bluetooth_radio() -> bool:
        class FindRadioParams(ctypes.Structure):
            _fields_ = [("size", ctypes.c_ulong)]

        bluetooth_api = ctypes.WinDLL("bthprops.cpl", use_last_error=True)
        find_first_radio = bluetooth_api.BluetoothFindFirstRadio
        find_first_radio.argtypes = [
            ctypes.POINTER(FindRadioParams),
            ctypes.POINTER(ctypes.c_void_p),
        ]
        find_first_radio.restype = ctypes.c_void_p
        close_radio_search = bluetooth_api.BluetoothFindRadioClose
        close_radio_search.argtypes = [ctypes.c_void_p]
        close_radio_search.restype = ctypes.c_bool

        params = FindRadioParams(ctypes.sizeof(FindRadioParams))
        radio = ctypes.c_void_p()
        search_handle = find_first_radio(ctypes.byref(params), ctypes.byref(radio))
        if not search_handle:
            return False
        try:
            return radio.value is not None
        finally:
            close_radio_search(search_handle)

    def list_documents(self) -> list[Path]:
        directory = self.settings.uploads_directory
        if not directory.exists():
            return []
        return sorted(
            (
                path
                for path in directory.iterdir()
                if path.is_file() and path.suffix.lower() in self.settings.supported_extensions
            ),
            key=lambda path: path.name.casefold(),
        )
````

## File: app/modules/retrieval/scan/ui/scan.js
````javascript
(() => {
  const doneButton = document.querySelector("#scan-done-button");
  const backButton = document.querySelector("#scan-back-button");
  const status = document.querySelector("#scan-status");
  let scanBridge = null;
  let scanning = false;

  doneButton.addEventListener("click", startScan);
  backButton.addEventListener("click", () => {
    if (scanning) {
      return;
    }
    window.kioskUI.show("selection");
    reset();
  });
  function setStatus(message, type = "info") {
    status.textContent = message;
    status.className = `scan-status ${type}`;
    status.hidden = !message;
  }

  function reset() {
    if (scanning) {
      return;
    }
    doneButton.disabled = false;
    backButton.disabled = false;
    setStatus("");
  }

  async function startScan() {
    if (scanning) {
      return;
    }
    scanning = true;
    doneButton.disabled = true;
    backButton.disabled = true;
    setStatus("Scanning your document. Please keep the scanner lid closed...", "loading");

    try {
      const bridge = await window.qtReady;
      if (scanBridge !== bridge) {
        scanBridge = bridge;
        scanBridge.scanCompleted.connect(handleScanCompleted);
      }
      const response = JSON.parse(await window.kioskUI.callBridge("startDocumentScan"));
      if (!response.started) {
        finishWithError(response.error || "The scan could not be started.");
      }
    } catch (error) {
      finishWithError(`Unable to start scanning: ${String(error)}`);
    }
  }

  function handleScanCompleted(responseText) {
    let response;
    try {
      response = JSON.parse(responseText);
    } catch (error) {
      finishWithError(`The scanner returned an invalid response: ${String(error)}`);
      return;
    }

    if (response.error) {
      finishWithError(response.error);
      return;
    }
    if (!response.summary) {
      finishWithError("The scan completed without a pricing summary.");
      return;
    }

    scanning = false;
    doneButton.disabled = false;
    backButton.disabled = false;
    setStatus("");
    void window.pricingSummary.openResult(response.summary);
  }

  function finishWithError(message) {
    scanning = false;
    doneButton.disabled = false;
    backButton.disabled = false;
    setStatus(message, "error");
  }

  window.scanUI = {
    show: reset,
    reset,
    showError(message) {
      setStatus(message, "error");
    },
  };
})();
````

## File: app/ui/assets/js/common.js
````javascript
window.kioskUI = {
  show(screenId) {
    let activeSection = null;
    document.querySelectorAll("#app > section").forEach((section) => {
      const active = section.id === screenId;
      section.classList.toggle("hidden", !active);
      if (active) {
        activeSection = section;
      }
    });
    if (activeSection) {
      activeSection.classList.remove("screen-enter");
      void activeSection.offsetWidth;
      activeSection.classList.add("screen-enter");
      activeSection.addEventListener(
        "animationend",
        () => activeSection.classList.remove("screen-enter"),
        { once: true },
      );
    }
    if (window.kioskInactivity) {
      window.kioskInactivity.screenChanged(screenId);
    }
  },

  callBridge(method, ...args) {
    return window.qtReady.then((bridge) => new Promise((resolve, reject) => {
      if (typeof bridge[method] !== "function") {
        reject(new Error(`Backend method is unavailable: ${method}`));
        return;
      }
      bridge[method](...args, resolve);
    }));
  },

  showMessage(text) {
    const message = document.querySelector("#status-message");
    message.textContent = text;
    message.classList.remove("hidden");
  },

  clearMessage() {
    const message = document.querySelector("#status-message");
    message.textContent = "";
    message.classList.add("hidden");
  },

  renderDocuments(paths) {
    if (!paths.length) {
      documentList.replaceChildren();
      bluetoothPagination.classList.add("hidden");
      this.showMessage("No supported documents found.");
      return;
    }

    this.clearMessage();
    bluetoothDocuments = paths;
    bluetoothPage = 0;
    renderBluetoothPage();
  },
};

const documentList = document.querySelector("#document-list");
const bluetoothPagination = document.querySelector("#bluetooth-pagination");
const bluetoothPageIndicator = document.querySelector("#bluetooth-page-indicator");
const bluetoothPreviousButton = document.querySelector("#bluetooth-page-previous");
const bluetoothNextButton = document.querySelector("#bluetooth-page-next");
const bluetoothPageSize = 6;
let bluetoothDocuments = [];
let bluetoothPage = 0;

function renderBluetoothPage() {
  documentList.replaceChildren();
  const pageCount = Math.max(1, Math.ceil(bluetoothDocuments.length / bluetoothPageSize));
  bluetoothPage = Math.min(bluetoothPage, pageCount - 1);
  const firstIndex = bluetoothPage * bluetoothPageSize;
  bluetoothDocuments.slice(firstIndex, firstIndex + bluetoothPageSize).forEach((path) => {
      const button = document.createElement("button");
      button.type = "button";
      button.className = "document-button";
      const name = path.split(/[\\/]/).pop();
      button.textContent = name;
      button.addEventListener("click", async () => {
        await window.pricingSummary.open(path, name, "bluetooth");
      });
      documentList.appendChild(button);
  });

  bluetoothPagination.classList.toggle("hidden", bluetoothDocuments.length <= bluetoothPageSize);
  bluetoothPageIndicator.textContent = `Page ${bluetoothPage + 1} of ${pageCount}`;
  bluetoothPreviousButton.disabled = bluetoothPage === 0;
  bluetoothNextButton.disabled = bluetoothPage >= pageCount - 1;
}

bluetoothPreviousButton.addEventListener("click", () => {
  if (bluetoothPage > 0) {
    bluetoothPage -= 1;
    renderBluetoothPage();
  }
});

bluetoothNextButton.addEventListener("click", () => {
  const lastPage = Math.ceil(bluetoothDocuments.length / bluetoothPageSize) - 1;
  if (bluetoothPage < lastPage) {
    bluetoothPage += 1;
    renderBluetoothPage();
  }
});
````

## File: app/ui/assets/js/router.js
````javascript
const retrievalDocumentList = document.querySelector("#document-list");
const retrievalTitle = document.querySelector("#retrieval-title");
const bluetoothPanel = document.querySelector("#bluetooth-panel");

document.querySelectorAll(".source-button").forEach((button) => {
  button.addEventListener("click", () => openSource(button.dataset.source));
});

document.querySelector("#back-button").addEventListener("click", () => {
  bluetoothUI.hide();
  window.usbBrowser.reset();
  kioskUI.show("selection");
});

document.querySelector("#usb-back-button").addEventListener("click", () => {
  window.usbBrowser.reset();
  kioskUI.show("selection");
});

async function openSource(source) {
  bluetoothUI.hide();
  window.usbBrowser.reset();
  retrievalDocumentList.replaceChildren();
  kioskUI.clearMessage();
  const isUsb = source === "usb";
  const isScan = source === "scan";
  kioskUI.show(isUsb ? "usb-retrieval" : isScan ? "scan-retrieval" : "retrieval");
  retrievalDocumentList.classList.toggle(
    "hidden",
    isUsb || isScan || source === "bluetooth",
  );
  bluetoothPanel.classList.toggle("hidden", source !== "bluetooth");
  if (isScan) {
    window.scanUI.show();
  }

  try {
    const selectedSource = await kioskUI.callBridge("selectSource", source);
    if (selectedSource.startsWith("ERROR:")) {
      if (isUsb) {
        kioskUI.show("retrieval");
      }
      if (isScan) {
        window.scanUI.showError(selectedSource.slice(6));
      } else {
        kioskUI.showMessage(selectedSource.slice(6));
      }
      return;
    }

    if (isUsb) {
      window.usbBrowser.open();
      return;
    }

    if (source === "bluetooth") {
      retrievalTitle.textContent = "Bluetooth Transfer";
      bluetoothUI.show();
      return;
    }

    if (isScan) {
      retrievalTitle.textContent = "Document Scanner";
      return;
    }
  } catch (error) {
    if (isUsb) {
      kioskUI.show("retrieval");
    }
    if (isScan) {
      window.scanUI.showError(error.message);
    } else {
      kioskUI.showMessage(error.message);
    }
  }
}
````

## File: tests/unit/test_scan_pricing.py
````python
import json
import tempfile
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

import pymupdf as fitz

from app.config.settings import KioskSettings
from app.modules.printing.models import PrintOptions, PrintStatus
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
        bridge = KioskBridge(
            KioskSettings(temp_directory=tmp_path, payment_adapter="mock")
        )
        scan_results: list[str] = []
        bridge.scanCompleted.connect(scan_results.append)
        bridge._on_scan_completed(ScannedDocument(pdf_path, temporary_directory))

        result = json.loads(scan_results[0])
        summary = result["summary"]
        options = json.loads(
            bridge.updatePricingSummaryOptions(
                summary["token"],
                "current",
                "",
                1,
                "landscape",
                "grayscale",
            )
        )
        selected_pages = bridge._selected_print_pages
        selected_orientation = bridge._print_orientation
        selected_color_mode = bridge._print_color_mode
        transaction = bridge.transactions.require_active()
        original_cost = transaction.original_printing_cost
        rounding_adjustment = transaction.rounding_adjustment
        final_payable = transaction.amount_due
        transaction.document_path = pdf_path
        with patch.object(bridge.payment.service, "start"):
            bridge.payment.start()
        transaction.amount_received = transaction.amount_due
        with patch.object(bridge.payment.service, "confirm"):
            payment = json.loads(bridge.confirmPayment())
        with patch.object(
            bridge.printing,
            "print_document",
            return_value=PrintStatus(
                status="submitted",
                message="Checking printer status.",
                job_token="scan-test-job",
            ),
        ) as print_document:
            submitted = json.loads(bridge.printDocument())
            with patch.object(
                bridge.printing,
                "get_status",
                return_value=PrintStatus(status="completed", message="Printed."),
            ):
                assert submitted["status"] == "submitted"
                print_result = json.loads(bridge.printJobStatus())
        invalid = json.loads(bridge.renderDocumentPreviewPage("wrong-token", 0))
        rendered = json.loads(bridge.renderDocumentPreviewPage(summary["token"], 0))
        closed = json.loads(bridge.closePricingSummary(summary["token"]))
        bridge.stop()

    assert result["error"] is None
    assert summary["source"] == "scan"
    assert summary["page_count"] == 1
    assert summary["summary"]["grand_total"] == "2.00"
    assert options["error"] is None
    assert selected_pages == (1,)
    assert selected_orientation == "landscape"
    assert selected_color_mode == "grayscale"
    assert original_cost == Decimal("2.00")
    assert rounding_adjustment == Decimal("0.00")
    assert final_payable == Decimal("2.00")
    assert payment["selected_pages"] == [1]
    assert payment["color_mode"] == "grayscale"
    assert print_result["completed"] is True
    print_document.assert_called_once_with(
        pdf_path,
        PrintOptions(
            page_numbers=(1,),
            orientation="landscape",
            color_mode="grayscale",
            job_token=str(transaction.session_id),
        ),
    )
    assert invalid["error"] == "This preview is no longer active."
    assert rendered["error"] is None
    assert rendered["image"]
    assert closed["closed"] is True
    assert not Path(temporary_directory.name).exists()
````

## File: app/modules/payment/ui/payment.js
````javascript
(() => {
  const screen = document.querySelector("#payment-screen");
  if (!screen) {
    return;
  }

  const requiredAmount = document.querySelector("#payment-required-amount");
  const originalPrintingCost = document.querySelector("#payment-original-printing-cost");
  const roundingAdjustment = document.querySelector("#payment-rounding-adjustment");
  const finalPayableAmount = document.querySelector("#payment-final-payable");
  const insertedAmount = document.querySelector("#payment-inserted-amount");
  const remainingAmount = document.querySelector("#payment-remaining-amount");
  const remainingCard = document.querySelector("#payment-remaining-card");
  const remainingLabel = document.querySelector("#payment-remaining-label");
  const status = document.querySelector("#payment-status");
  const overpaymentWarning = document.querySelector("#payment-overpayment-warning");
  const nonrefundableWarning = document.querySelector("#payment-nonrefundable-warning");
  const ejectInstructions = document.querySelector(".payment-eject-instructions");
  const confirmButton = document.querySelector("#payment-confirm-button");
  const ejectDialog = document.querySelector("#payment-eject-dialog");
  const ejectMessage = document.querySelector("#payment-eject-message");
  const paymentSystemIndicator = document.querySelector("#payment-system-status");
  const paymentSystemLabel = document.querySelector("#payment-system-status-label");
  const paymentUnavailableMessage =
    "Payment System Unavailable. Please contact the kiosk attendant.";
  let visible = false;
  let readyToConfirm = false;
  let paymentSystemAvailable = true;
  let busy = false;
  let awaitingDecision = false;
  let pollInProgress = false;
  let pollTimer = null;
  let connectedBridge = null;

  function parseResult(result) {
    return typeof result === "string" ? JSON.parse(result) : result;
  }

  function updatePaymentSystemStatus(result) {
    if (!result || typeof result.available !== "boolean") {
      return;
    }
    paymentSystemAvailable = result.available;
    paymentSystemIndicator.dataset.state = result.available
      ? "connected"
      : result.phase === "unavailable"
        ? "unavailable"
        : "checking";
    paymentSystemLabel.textContent = result.available
      ? "Payment System Ready"
      : result.message || paymentUnavailableMessage;
    paymentSystemIndicator.title = result.port
      ? `Connected on ${result.port}`
      : paymentSystemLabel.textContent;
    confirmButton.disabled = !readyToConfirm || busy || !paymentSystemAvailable;
    if (!paymentSystemAvailable && visible) {
      setStatus(result.message || paymentUnavailableMessage, "error");
    }
  }

  async function connectPaymentConnectionStatus() {
    try {
      const bridge = await window.qtReady;
      bridge.paymentConnectionChanged.connect((resultText) => {
        updatePaymentSystemStatus(parseResult(resultText));
      });
      const result = parseResult(
        await window.kioskUI.callBridge("paymentConnectionStatus"),
      );
      updatePaymentSystemStatus(result);
    } catch {
      updatePaymentSystemStatus({
        available: false,
        message: paymentUnavailableMessage,
      });
    }
  }

  function formatPrice(value) {
    const amount = Number(value);
    return Number.isFinite(amount) ? `₱${amount.toFixed(2)}` : "₱0.00";
  }

  function formatAdjustment(value) {
    const amount = Number(value);
    if (!Number.isFinite(amount)) {
      return "₱0.00";
    }
    const sign = amount > 0 ? "+" : amount < 0 ? "-" : "";
    return `${sign}₱${Math.abs(amount).toFixed(2)}`;
  }

  function setStatus(message, type = "info") {
    status.textContent = message;
    status.className = `payment-status ${type}`;
  }

  function updateState(result) {
    requiredAmount.textContent = formatPrice(result.required_amount);
    originalPrintingCost.textContent = formatPrice(result.original_printing_cost);
    roundingAdjustment.textContent = formatAdjustment(result.rounding_adjustment);
    finalPayableAmount.textContent = formatPrice(result.final_payable_amount);
    insertedAmount.textContent = formatPrice(result.amount_inserted);
    remainingAmount.textContent = formatPrice(result.remaining_amount);
    readyToConfirm = Boolean(result.ready_to_confirm);
    remainingCard.classList.toggle("ready", readyToConfirm);
    remainingLabel.textContent = readyToConfirm ? "Status" : "Remaining";
    remainingAmount.textContent = readyToConfirm ? "Ready" : formatPrice(result.remaining_amount);
    paymentSystemAvailable =
      result.payment_system_available !== false;
    confirmButton.disabled = !readyToConfirm || busy || !paymentSystemAvailable;
    overpaymentWarning.classList.toggle("hidden", !result.overpaid);
    const cashReturnSupported = result.cash_return_supported !== false;
    nonrefundableWarning.classList.toggle("hidden", cashReturnSupported);
    ejectInstructions.textContent = cashReturnSupported
      ? "To return inserted cash or cancel, press the physical Eject trigger."
      : "Press the physical Eject trigger to cancel. Accepted coins are not returned.";

    if (!paymentSystemAvailable) {
      setStatus(result.payment_system_message || paymentUnavailableMessage, "error");
    } else if (result.overpaid) {
      setStatus("Required amount reached. Extra funds will not be refunded after confirmation.", "ready");
    } else if (readyToConfirm) {
      setStatus("Required amount received. You can confirm payment.", "ready");
    } else {
      setStatus(
        `Please insert ${formatPrice(result.remaining_amount)} more.`,
        result.status === "failed" ? "error" : "info",
      );
    }
  }

  function setSelectionMessage(message, isError = false) {
    const selectionStatus = document.querySelector("#selection-status");
    selectionStatus.textContent = message;
    selectionStatus.classList.toggle("hidden", !message);
    selectionStatus.classList.toggle("error", isError);
  }

  function stopPolling() {
    if (pollTimer !== null) {
      window.clearInterval(pollTimer);
      pollTimer = null;
    }
  }

  function startPolling() {
    stopPolling();
    pollTimer = window.setInterval(pollPaymentState, 500);
  }

  function showEjectDecision(event) {
    awaitingDecision = true;
    stopPolling();
    insertedAmount.textContent = "₱0.00";
    remainingAmount.textContent = formatPrice(
      Math.max(0, Number(requiredAmount.textContent.replace(/[^\d.]/g, ""))),
    );
    remainingLabel.textContent = "Remaining";
    remainingCard.classList.remove("ready");
    readyToConfirm = false;
    confirmButton.disabled = true;
    ejectMessage.textContent =
      event.message || `Returning ${formatPrice(event.returned_amount)}.`;
    if (!ejectDialog.open) {
      ejectDialog.showModal();
    }
  }

  function leavePayment(message, isError = false, cleanupStatus = null) {
    hide();
    if (ejectDialog.open) {
      ejectDialog.close();
    }
    window.kioskUI.show("selection");
    setSelectionMessage(message, isError);
    if (cleanupStatus) {
      void window.sessionCleanup.showIfNeeded(cleanupStatus);
    }
  }

  function handlePaymentResponse(result) {
    if (result.payment_system_available === false) {
      updatePaymentSystemStatus({
        available: false,
        message: result.payment_system_message || result.error || paymentUnavailableMessage,
      });
    } else if (result.payment_system_available === true) {
      updatePaymentSystemStatus({
        available: true,
        message: result.payment_system_message,
      });
    }
    if (result.error) {
      setStatus(result.error, "error");
      return;
    }
    const event = result.event || (result.events || []).find((item) => item.type === "ejected");
    if (event && event.type === "ejected") {
      if (Number(event.returned_amount) > 0) {
        updateState(result);
        showEjectDecision(event);
      } else {
        leavePayment(
          event.message || "Payment cancelled. No cash was inserted.",
          false,
          result,
        );
      }
      return;
    }
    if (result.cancelled) {
      const eventMessage = event && event.message ? event.message : "Transaction cancelled.";
      leavePayment(eventMessage, false, result);
      return;
    }
    if (result.active) {
      updateState(result);
    }
  }

  async function pollPaymentState() {
    if (!visible || busy || awaitingDecision || pollInProgress) {
      return;
    }
    pollInProgress = true;
    try {
      const result = parseResult(await window.kioskUI.callBridge("paymentState"));
      handlePaymentResponse(result);
    } catch (error) {
      setStatus(`Unable to read payment status: ${String(error)}`, "error");
    } finally {
      pollInProgress = false;
    }
  }

  async function connectTimeoutSignal() {
    try {
      const bridge = await window.qtReady;
      if (connectedBridge !== bridge) {
        connectedBridge = bridge;
        bridge.paymentTimedOut.connect((resultText) => {
          let result;
          try {
            result = JSON.parse(resultText);
          } catch (error) {
            leavePayment(`Payment timed out. ${String(error)}`, true);
            return;
          }
          leavePayment(
            result.error || result.message || "Payment timed out and the transaction was cancelled.",
            Boolean(result.error),
            result.usb_removal_required !== undefined ||
              result.bluetooth_cleanup_error ||
              result.usb_removal_error
              ? result
              : null,
          );
        });
      }
    } catch (error) {
      setStatus(`Unable to monitor the payment timeout: ${String(error)}`, "error");
    }
  }

  async function handleEjectKey(event) {
    if (event.key !== "Enter") {
      return;
    }
    const inactivityDialog = document.querySelector("#inactivity-dialog");
    if (inactivityDialog && inactivityDialog.open) {
      return;
    }
    event.preventDefault();
    event.stopPropagation();
    event.stopImmediatePropagation();
    const focused = document.activeElement;
    if (focused && typeof focused.blur === "function") {
      focused.blur();
    }
    if (!visible || awaitingDecision || busy) {
      return;
    }

    busy = true;
    stopPolling();
    try {
      const result = parseResult(await window.kioskUI.callBridge("triggerPaymentEject"));
      handlePaymentResponse(result);
      if (visible && !awaitingDecision) {
        startPolling();
      }
    } catch (error) {
      setStatus(`Unable to trigger payment eject: ${String(error)}`, "error");
      startPolling();
    } finally {
      busy = false;
    }
  }

  async function retryPayment() {
    if (busy) {
      return;
    }
    busy = true;
    try {
      const result = parseResult(await window.kioskUI.callBridge("retryPayment"));
      if (result.error) {
        ejectMessage.textContent = result.error;
        return;
      }
      ejectDialog.close();
      awaitingDecision = false;
      updateState(result);
      startPolling();
    } catch (error) {
      ejectMessage.textContent = `Unable to retry payment: ${String(error)}`;
    } finally {
      busy = false;
    }
  }

  async function cancelTransaction() {
    if (busy) {
      return;
    }
    busy = true;
    try {
      const result = parseResult(
        await window.kioskUI.callBridge("cancelPaymentTransaction"),
      );
      if (result.error) {
        ejectMessage.textContent = result.error;
        return;
      }
      const event = result.event;
      leavePayment(
        event && event.message ? event.message : "Transaction cancelled.",
        false,
        result,
      );
    } catch (error) {
      ejectMessage.textContent = `Unable to cancel transaction: ${String(error)}`;
    } finally {
      busy = false;
    }
  }

  async function confirmPayment() {
    if (!readyToConfirm || busy) {
      return;
    }
    busy = true;
    stopPolling();
    confirmButton.disabled = true;
    try {
      const result = parseResult(await window.kioskUI.callBridge("confirmPayment"));
      if (result.error) {
        setStatus(result.error, "error");
        startPolling();
        return;
      }
      hide();
      window.printingUI.show(result);
    } catch (error) {
      setStatus(`Unable to confirm payment: ${String(error)}`, "error");
      startPolling();
    } finally {
      busy = false;
    }
  }

  function show(initialState) {
    visible = true;
    awaitingDecision = false;
    busy = false;
    if (ejectDialog.open) {
      ejectDialog.close();
    }
    window.kioskUI.show("payment-screen");
    updateState(initialState);
    document.addEventListener("keydown", handleEjectKey, true);
    void connectTimeoutSignal();
    startPolling();
    setSelectionMessage("");
  }

  function hide() {
    visible = false;
    awaitingDecision = false;
    stopPolling();
    document.removeEventListener("keydown", handleEjectKey, true);
    if (ejectDialog.open) {
      ejectDialog.close();
    }
  }

  document.querySelector("#payment-retry-button").addEventListener("click", () => {
    void retryPayment();
  });
  document.querySelector("#payment-cancel-button").addEventListener("click", () => {
    void cancelTransaction();
  });
  confirmButton.addEventListener("click", () => {
    void confirmPayment();
  });

  void connectPaymentConnectionStatus();
  window.paymentUI = { show, hide };
})();
````

## File: app/modules/printing/ui/printing.js
````javascript
(() => {
  const screen = document.querySelector("#printing-screen");
  if (!screen) {
    return;
  }

  const documentName = document.querySelector("#printing-document-name");
  const paymentDetail = document.querySelector("#printing-payment-detail");
  const pageIndicator = document.querySelector("#printing-page-indicator");
  const previousButton = document.querySelector("#printing-previous-button");
  const nextButton = document.querySelector("#printing-next-button");
  const status = document.querySelector("#printing-status");
  const previewImage = document.querySelector("#printing-preview-image");
  const printButton = document.querySelector("#printing-start-button");
  const finishButton = document.querySelector("#printing-finish-button");
  const thankYouButton = document.querySelector("#thank-you-another-button");
  const printerAttentionDialog = document.querySelector("#printer-attention-dialog");
  const printerAttentionMessage = document.querySelector("#printer-attention-message");
  let token = null;
  let selectedPages = [];
  let pageCount = 0;
  let currentPage = 0;
  let renderRequest = 0;
  let busy = false;
  let visible = false;
  let printSubmitted = false;
  let printerAttentionRequired = false;
  let monitoringPromise = null;
  let thankYouTimer = null;

  function parseResult(result) {
    return typeof result === "string" ? JSON.parse(result) : result;
  }

  function setStatus(message, type = "info") {
    status.textContent = message;
    status.className = `printing-status ${type}`;
  }

  function showPrinterAttention(message) {
    printerAttentionRequired = true;
    printSubmitted = false;
    printButton.disabled = true;
    printButton.classList.add("hidden");
    finishButton.classList.add("hidden");
    previousButton.disabled = true;
    nextButton.disabled = true;
    printerAttentionMessage.textContent = message;
    if (window.kioskInactivity) {
      window.kioskInactivity.suspend();
    }
    if (!printerAttentionDialog.open) {
      printerAttentionDialog.showModal();
    }
  }

  async function pollPrintJob() {
    let waitBeforeNextPoll = false;
    while (visible && printSubmitted && !printerAttentionRequired) {
      if (waitBeforeNextPoll) {
        await new Promise((resolve) => window.setTimeout(resolve, 750));
      }
      waitBeforeNextPoll = true;
      if (!visible || !printSubmitted || printerAttentionRequired) {
        return false;
      }

      let result;
      try {
        result = parseResult(await window.kioskUI.callBridge("printJobStatus"));
      } catch {
        showPrinterAttention(
          "The printer is not responding. Please contact the kiosk attendant.",
        );
        return false;
      }

      if (result.printer_attention_required) {
        showPrinterAttention(result.message);
        return false;
      }
      if (result.error) {
        showPrinterAttention(
          "The printer requires attention. Please contact the kiosk attendant.",
        );
        return false;
      }
      if (result.completed) {
        printSubmitted = false;
        return finishTransaction();
      }
      setStatus(
        result.message || "The printer is processing your document. Please wait.",
        "loading",
      );
    }
    return false;
  }

  function monitorPrintJob() {
    if (!monitoringPromise) {
      monitoringPromise = pollPrintJob().finally(() => {
        monitoringPromise = null;
      });
    }
    return monitoringPromise;
  }

  function updatePageIndicator() {
    pageIndicator.textContent = pageCount
      ? `Selected page ${currentPage + 1} of ${pageCount} · document page ${selectedPages[currentPage]}`
      : "Page 0 of 0";
    previousButton.disabled = currentPage <= 0;
    nextButton.disabled = currentPage >= pageCount - 1;
  }

  async function renderCurrentPage() {
    const request = ++renderRequest;
    updatePageIndicator();
    previewImage.removeAttribute("src");
    previewImage.classList.add("hidden");
    if (!token || pageCount < 1) {
      setStatus("The document preview is unavailable.", "error");
      return;
    }

    setStatus("Loading print preview...", "loading");
    try {
      const result = parseResult(
        await window.kioskUI.callBridge(
          "renderDocumentPreviewPage",
          token,
          selectedPages[currentPage] - 1,
        ),
      );
      if (!visible || request !== renderRequest) {
        return;
      }
      if (result.error || !result.image) {
        setStatus(result.error || "The selected page preview is unavailable.", "error");
        return;
      }
      previewImage.src = `data:image/png;base64,${result.image}`;
      previewImage.alt = `${documentName.textContent}, document page ${selectedPages[currentPage]}`;
      previewImage.classList.remove("hidden");
      setStatus("");
    } catch (error) {
      if (visible && request === renderRequest) {
        setStatus(`Unable to load this page preview: ${String(error)}`, "error");
      }
    }
  }

  async function printDocument() {
    if (busy || printerAttentionRequired || printSubmitted) {
      return false;
    }
    busy = true;
    printButton.disabled = true;
    setStatus("Sending the document to the printer...", "loading");
    let completed = false;
    let submitted = false;
    try {
      const result = parseResult(await window.kioskUI.callBridge("printDocument"));
      if (result.printer_attention_required) {
        showPrinterAttention(result.message);
      } else if (result.error) {
        setStatus(result.error, "error");
        printButton.disabled = false;
      } else if (result.completed) {
        completed = true;
        setStatus(
          result.message ||
            "Printing completed.",
          "success",
        );
        printButton.classList.add("hidden");
      } else if (result.status === "submitted") {
        if (!result.job_token) {
          showPrinterAttention(
            "The printer is not responding. Please contact the kiosk attendant.",
          );
        } else {
          printSubmitted = true;
          submitted = true;
          printButton.classList.add("hidden");
          setStatus(result.message || "The printer is processing your document.", "loading");
        }
      } else if (result.status === "failed" || result.status === "attention_required") {
        showPrinterAttention(
          result.message ||
            "We encountered a problem while printing your document. Please contact the kiosk attendant.",
        );
      } else {
        setStatus(
          result.message || "The print job was submitted. Please wait for the printer to finish.",
        );
        printButton.disabled = false;
      }
    } catch {
      showPrinterAttention(
        "We encountered a problem while printing your document. Please contact the kiosk attendant.",
      );
    } finally {
      busy = false;
    }
    if (completed) {
      return finishTransaction();
    }
    return submitted ? monitorPrintJob() : false;
  }

  async function finishTransaction() {
    if (busy || printerAttentionRequired) {
      return false;
    }
    busy = true;
    finishButton.disabled = true;
    try {
      const result = parseResult(await window.kioskUI.callBridge("finishTransaction"));
      if (result.error) {
        setStatus(result.error, "error");
        finishButton.disabled = false;
        finishButton.textContent = "Retry Cleanup";
        finishButton.classList.remove("hidden");
        return false;
      }
      hide();
      window.kioskUI.show("thank-you-screen");
      await window.sessionCleanup.showIfNeeded(result);
      thankYouTimer = window.setTimeout(returnToHome, 5000);
      return true;
    } catch (error) {
      setStatus(`Unable to finish this transaction: ${String(error)}`, "error");
      finishButton.disabled = false;
      finishButton.textContent = "Retry Cleanup";
      finishButton.classList.remove("hidden");
      return false;
    } finally {
      busy = false;
    }
  }

  function returnToHome() {
    if (thankYouTimer !== null) {
      window.clearTimeout(thankYouTimer);
      thankYouTimer = null;
    }
    hide();
    window.kioskUI.show("selection");
    const selectionStatus = document.querySelector("#selection-status");
    selectionStatus.textContent = "";
    selectionStatus.classList.add("hidden");
    selectionStatus.classList.remove("error");
  }

  function show(payment) {
    visible = true;
    printerAttentionRequired = false;
    if (printerAttentionDialog.open) {
      printerAttentionDialog.close();
    }
    token = payment.preview_token || null;
    const pageTotal = Number(payment.page_count) || 0;
    printSubmitted = false;
    selectedPages = Array.isArray(payment.selected_pages) && payment.selected_pages.length
      ? payment.selected_pages.map(Number)
      : Array.from({ length: pageTotal }, (_, index) => index + 1);
    pageCount = selectedPages.length;
    previewImage.classList.toggle("grayscale-preview", payment.color_mode === "grayscale");
    currentPage = 0;
    busy = false;
    documentName.textContent = payment.document_name || "Document";
    paymentDetail.textContent =
      `Paid ${formatPrice(payment.amount_received)} of ${formatPrice(payment.amount_due)}.`;
    printButton.disabled = false;
    printButton.classList.remove("hidden");
    finishButton.disabled = false;
    finishButton.textContent = "Retry Cleanup";
    finishButton.classList.add("hidden");
    window.kioskUI.show("printing-screen");
    renderRequest += 1;
    if (pageCount > 0) {
      void renderCurrentPage();
    } else {
      updatePageIndicator();
      setStatus("The document was accepted, but no preview pages are available.", "error");
    }
  }

  function formatPrice(value) {
    const amount = Number(value);
    return Number.isFinite(amount) ? `₱${amount.toFixed(2)}` : "₱0.00";
  }

  function hide() {
    visible = false;
    renderRequest += 1;
    previewImage.removeAttribute("src");
    previewImage.classList.add("hidden");
    previewImage.classList.remove("grayscale-preview");
    token = null;
    printSubmitted = false;
    selectedPages = [];
    pageCount = 0;
    currentPage = 0;
  }

  previousButton.addEventListener("click", () => {
    if (currentPage > 0) {
      currentPage -= 1;
      void renderCurrentPage();
    }
  });
  nextButton.addEventListener("click", () => {
    if (currentPage < pageCount - 1) {
      currentPage += 1;
      void renderCurrentPage();
    }
  });
  printButton.addEventListener("click", () => {
    void printDocument();
  });
  finishButton.addEventListener("click", () => {
    void finishTransaction();
  });
  thankYouButton.addEventListener("click", returnToHome);
  printerAttentionDialog.addEventListener("cancel", (event) => {
    event.preventDefault();
  });

  window.printingUI = {
    show,
    hide,
    showAttention(message) {
      showPrinterAttention(message);
    },
    printAfterInactivity() {
      if (printerAttentionRequired) {
        return Promise.resolve(true);
      }
      if (printSubmitted) {
        return monitorPrintJob();
      }
      return printDocument();
    },
  };
})();
````

## File: app/modules/pricing/ui/summary.js
````javascript
(() => {
  const screen = document.querySelector("#pricing-summary");
  if (!screen) {
    return;
  }

  const status = document.querySelector("#pricing-status");
  const documentName = document.querySelector("#pricing-document-name");
  const pageModeSelect = document.querySelector("#pricing-page-mode");
  const pageRangeWrap = document.querySelector("#pricing-page-range-wrap");
  const pageRangeInput = document.querySelector("#pricing-page-range");
  const orientationSelect = document.querySelector("#pricing-orientation");
  const colorModeSelect = document.querySelector("#pricing-color-mode");
  const previewStatus = document.querySelector("#pricing-preview-status");
  const previewStage = document.querySelector("#pricing-preview-stage");
  const previewImage = document.querySelector("#pricing-preview-image");
  const pageIndicator = document.querySelector("#pricing-page-indicator");
  const previousButton = document.querySelector("#pricing-previous");
  const nextButton = document.querySelector("#pricing-next");
  const pageStrip = document.querySelector("#pricing-page-strip");
  const continueButton = document.querySelector("#pricing-continue-payment");
  const state = {
    token: null,
    source: null,
    name: "",
    pages: [],
    currentPage: 1,
    pageMode: "all",
    orientation: "portrait",
    colorMode: "color",
    request: 0,
    pageRender: 0,
  };

  function setStatus(message, type = "info") {
    status.textContent = message;
    status.className = `pricing-status ${type}`;
  }

  function setPreviewStatus(message, type = "info") {
    previewStatus.textContent = message;
    previewStatus.className = `pricing-preview-status ${type}`;
  }

  function parseResult(result) {
    return typeof result === "string" ? JSON.parse(result) : result;
  }

  function formatPrice(value) {
    const amount = Number(value);
    return Number.isFinite(amount) ? `₱${amount.toFixed(2)}` : "₱0.00";
  }

  function formatAdjustment(value) {
    const amount = Number(value);
    if (!Number.isFinite(amount)) {
      return "₱0.00";
    }
    const sign = amount > 0 ? "+" : amount < 0 ? "-" : "";
    return `${sign}₱${Math.abs(amount).toFixed(2)}`;
  }

  function pageDetection(page) {
    const coverage = Number(page.color_coverage);
    if (coverage <= 0) {
      return "Detected: no color (0% coverage)";
    }
    return `Color coverage detected: ${coverage.toFixed(2)}%`;
  }

  function renderPageStrip() {
    pageStrip.replaceChildren();
    const page = state.pages[state.currentPage - 1];
    if (!page) {
      return;
    }

    const card = document.createElement("div");
    card.className = "pricing-page-card";
    card.classList.toggle("excluded", !page.active);
    card.setAttribute(
      "aria-label",
      `Page ${page.page_number}, ${pageDetection(page)}, ${formatPrice(page.price)}, ${page.active ? "included" : "not included"}`,
    );

    const title = document.createElement("strong");
    title.textContent = `Page ${page.page_number}`;
    const detection = document.createElement("span");
    detection.className = "pricing-page-detection";
    detection.textContent = pageDetection(page);
    const appliedRate = document.createElement("span");
    appliedRate.className = "pricing-page-mode";
    appliedRate.textContent = `Rate: ${page.pricing_category}${state.colorMode === "grayscale" ? " · Grayscale" : ""}`;
    const price = document.createElement("span");
    price.className = "pricing-page-price";
    price.textContent = page.active ? formatPrice(page.price) : `Excluded · ${formatPrice(page.price)}`;

    card.append(title, detection, appliedRate, price);
    pageStrip.appendChild(card);
  }

  function renderBreakdown(summary) {
    document.querySelector("#pricing-active-page-count").textContent =
      String(summary.total_active_pages);
    document.querySelector("#pricing-black-page-count").textContent =
      `${summary.black_pages} ${summary.black_pages === 1 ? "page" : "pages"}`;
    document.querySelector("#pricing-color-page-count").textContent =
      `${summary.colored_pages} ${summary.colored_pages === 1 ? "page" : "pages"}`;
    document.querySelector("#pricing-black-subtotal").textContent =
      formatPrice(summary.black_subtotal);
    document.querySelector("#pricing-color-subtotal").textContent =
      formatPrice(summary.color_subtotal);
    document.querySelector("#pricing-original-total").textContent =
      formatPrice(summary.original_total);
    document.querySelector("#pricing-rounding-adjustment").textContent =
      formatAdjustment(summary.rounding_adjustment);
    document.querySelector("#pricing-grand-total").textContent =
      formatPrice(summary.grand_total);

    const tiers = document.querySelector("#pricing-color-tiers");
    tiers.replaceChildren();
    summary.color_tiers
      .filter((tier) => tier.page_count > 0)
      .forEach((tier) => {
        const row = document.createElement("div");
        const label = document.createElement("span");
        label.textContent = `${tier.label} · ${tier.page_count} ${tier.page_count === 1 ? "page" : "pages"}`;
        const subtotal = document.createElement("strong");
        subtotal.textContent = formatPrice(tier.subtotal);
        row.append(label, subtotal);
        tiers.appendChild(row);
      });
  }

  function renderQuote(result) {
    state.pages = result.pages;
    const selectedPages = state.pages.filter((page) => page.active);
    if (
      selectedPages.length &&
      !selectedPages.some((page) => page.page_number === state.currentPage)
    ) {
      state.currentPage = selectedPages[0].page_number;
    }
    renderBreakdown(result.summary);
    renderPageStrip();
    updatePageIndicator();
    continueButton.disabled = result.summary.total_active_pages < 1;
    setStatus(
      `${result.summary.total_active_pages} active ${result.summary.total_active_pages === 1 ? "page" : "pages"} · Estimated total ${formatPrice(result.summary.grand_total)}`,
      "success",
    );
  }

  function navigablePages() {
    return state.pageMode === "current"
      ? state.pages
      : state.pages.filter((page) => page.active);
  }

  function updatePageIndicator() {
    const pages = navigablePages();
    const pagePosition = pages.findIndex((page) => page.page_number === state.currentPage);
    pageIndicator.textContent =
      state.pageMode === "custom"
        ? `Page ${state.currentPage} of ${state.pages.length} · selected ${pagePosition + 1} of ${pages.length}`
        : `Page ${state.currentPage} of ${state.pages.length}`;
    previousButton.disabled = pagePosition <= 0;
    nextButton.disabled = pagePosition < 0 || pagePosition >= pages.length - 1;
  }

  async function renderCurrentPage() {
    if (!state.token || !state.pages.length) {
      return;
    }
    const pageIndex = state.currentPage - 1;
    const page = state.pages[pageIndex];
    if (!page) {
      return;
    }

    const request = ++state.pageRender;
    previewStage.classList.toggle("landscape", state.orientation === "landscape");
    previewImage.classList.toggle("grayscale-preview", state.colorMode === "grayscale");
    const pageIsLandscape = Number(page.page_width) > Number(page.page_height);
    previewImage.classList.toggle(
      "rotated",
      (state.orientation === "landscape") !== pageIsLandscape,
    );
    previewImage.classList.add("hidden");
    previewImage.removeAttribute("src");
    setPreviewStatus("Loading page preview...", "loading");
    updatePageIndicator();

    try {
      const result = parseResult(
        await kioskUI.callBridge("renderDocumentPreviewPage", state.token, pageIndex),
      );
      if (request !== state.pageRender) {
        return;
      }
      if (result.error) {
        setPreviewStatus(result.error, "error");
        return;
      }
      previewImage.src = `data:image/png;base64,${result.image}`;
      previewImage.alt = `${state.name}, page ${state.currentPage} of ${state.pages.length}`;
      previewImage.classList.remove("hidden");
      setPreviewStatus("");
    } catch (error) {
      if (request === state.pageRender) {
        setPreviewStatus(`Unable to load this page: ${String(error)}`, "error");
      }
    }
  }

  async function updateOptions() {
    if (!state.token) {
      return;
    }
    const request = ++state.request;
    state.pageMode = pageModeSelect.value;
    state.orientation = orientationSelect.value;
    state.colorMode = colorModeSelect.value;
    pageRangeWrap.classList.toggle("hidden", state.pageMode !== "custom");
    previewStage.classList.toggle("landscape", state.orientation === "landscape");

    try {
      const result = parseResult(
        await kioskUI.callBridge(
          "updatePricingSummaryOptions",
          state.token,
          state.pageMode,
          pageRangeInput.value,
          state.currentPage,
          state.orientation,
          state.colorMode,
        ),
      );
      if (request !== state.request) {
        return;
      }
      if (result.error) {
        continueButton.disabled = true;
        setStatus(result.error, "error");
        return;
      }
      renderQuote(result);
      await renderCurrentPage();
    } catch (error) {
      if (request === state.request) {
        continueButton.disabled = true;
        setStatus(`Unable to update the estimate: ${String(error)}`, "error");
      }
    }
  }

  async function selectPage(pageNumber) {
    if (!navigablePages().some((page) => page.page_number === pageNumber)) {
      return;
    }
    state.currentPage = pageNumber;
    renderPageStrip();
    updatePageIndicator();
    if (state.pageMode === "current") {
      await updateOptions();
    } else {
      await renderCurrentPage();
    }
  }

  function prepareSummary(name, source) {
    const request = ++state.request;
    state.pageRender += 1;
    state.name = name;
    state.source = source;
    state.token = null;
    state.pages = [];
    state.currentPage = 1;
    state.pageMode = "all";
    state.orientation = "portrait";
    state.colorMode = "color";
    pageModeSelect.value = state.pageMode;
    pageRangeInput.value = "";
    orientationSelect.value = state.orientation;
    colorModeSelect.value = state.colorMode;
    pageRangeWrap.classList.add("hidden");
    continueButton.disabled = true;
    documentName.textContent = name;
    document.querySelector("#pricing-back-button").textContent =
      source === "scan" ? "Back to scanner" : "Back to files";
    previewImage.removeAttribute("src");
    previewImage.classList.add("hidden");
    previewImage.classList.remove("grayscale-preview");
    pageStrip.replaceChildren();
    setStatus("Analyzing pages and calculating the estimate...", "loading");
    setPreviewStatus("");
    kioskUI.show("pricing-summary");
    if (window.bluetoothUI) {
      window.bluetoothUI.hide();
    }
    return request;
  }

  async function open(path, name, source) {
    const request = prepareSummary(name, source);

    try {
      const result = parseResult(
        await kioskUI.callBridge("openPricingSummary", path, source),
      );
      if (request !== state.request) {
        if (result.token) {
          await kioskUI.callBridge("closePricingSummary", result.token);
        }
        return;
      }
      if (result.error) {
        setStatus(result.error, "error");
        return;
      }
      state.token = result.token;
      documentName.textContent = result.document_name || name;
      state.currentPage = 1;
      renderQuote(result);
      await renderCurrentPage();
    } catch (error) {
      if (request === state.request) {
        setStatus(`Unable to prepare this document: ${String(error)}`, "error");
      }
    }
  }

  async function continueToPayment() {
    continueButton.disabled = true;
    setStatus("Starting your payment session...", "loading");
    try {
      const result = parseResult(await kioskUI.callBridge("startPayment"));
      if (result.printer_attention_required) {
        if (window.printingUI) {
          window.printingUI.showAttention(result.message);
        }
        setStatus(result.message, "error");
        return;
      }
      if (result.error) {
        setStatus(result.error, "error");
        continueButton.disabled = false;
        return;
      }
      window.paymentUI.show(result);
    } catch (error) {
      setStatus(`Unable to start payment: ${String(error)}`, "error");
      continueButton.disabled = false;
    }
  }

  async function openResult(result) {
    const request = prepareSummary(
      result && result.document_name ? result.document_name : "Scanned document",
      "scan",
    );
    const name = result && result.document_name ? result.document_name : "Scanned document";
    if (
      !result ||
      result.error ||
      !result.token ||
      !Array.isArray(result.pages) ||
      !result.summary
    ) {
      setStatus(
        result && result.error
          ? result.error
          : "The scanned document could not be prepared for pricing.",
        "error",
      );
      return;
    }

    state.token = result.token;
    try {
      renderQuote(result);
      await renderCurrentPage();
    } catch (error) {
      if (request === state.request) {
        setStatus(`Unable to show the scanned document estimate: ${String(error)}`, "error");
      }
    }
  }

  async function close() {
    if (!state.token) {
      navigateBack();
      return;
    }
    const token = state.token;
    const button = document.querySelector("#pricing-back-button");
    button.disabled = true;
    try {
      const result = parseResult(await kioskUI.callBridge("closePricingSummary", token));
      if (result.error) {
        setStatus(`Unable to close the document preview: ${result.error}`, "error");
        return;
      }
      state.request += 1;
      state.token = null;
      state.pageRender += 1;
      navigateBack();
    } catch (error) {
      setStatus(`Unable to close the document preview: ${String(error)}`, "error");
    } finally {
      button.disabled = false;
    }
  }

  function navigateBack() {
    previewImage.removeAttribute("src");
    previewImage.classList.add("hidden");
    pageStrip.replaceChildren();
    const source = state.source;
    state.token = null;
    state.source = null;
    state.pages = [];
    if (source === "scan") {
      kioskUI.show("scan-retrieval");
      if (window.scanUI) {
        window.scanUI.show();
      }
      return;
    }
    kioskUI.show(source === "bluetooth" ? "retrieval" : "usb-retrieval");
    if (source === "bluetooth" && window.bluetoothUI) {
      window.bluetoothUI.show();
    }
  }

  pageModeSelect.addEventListener("change", () => {
    void updateOptions();
  });
  pageRangeInput.addEventListener("input", () => {
    if (pageModeSelect.value === "custom") {
      void updateOptions();
    }
  });
  orientationSelect.addEventListener("change", () => {
    void updateOptions();
  });
  colorModeSelect.addEventListener("change", () => {
    void updateOptions();
  });
  previousButton.addEventListener("click", () => {
    void selectPage(state.currentPage - 1);
  });
  nextButton.addEventListener("click", () => {
    void selectPage(state.currentPage + 1);
  });
  document.querySelector("#pricing-back-button").addEventListener("click", () => {
    void close();
  });
  continueButton.addEventListener("click", () => {
    void continueToPayment();
  });

  window.pricingSummary = { open, openResult };
})();
````

## File: docs/hardware-integration.md
````markdown
# Hardware Integration

Payment and printer hardware must implement the interfaces in `app/modules/*/hardware/interface.py`.

Vendor SDK imports and protocol assumptions belong only in concrete hardware implementations. Bluetooth and scanner implementations should be added behind their existing module service boundaries.

## ESP32 coin selector

The kiosk starts its in-process ESP32 reader when the application launches; `scripts/pc_coin_reader.py` does not need to be run separately. It invokes the equivalent of `python -m mpremote connect <port> reset` (using the bundled mpremote CLI in packaged builds), then opens the serial port and waits up to 10 seconds for the firmware's `READY` or `ESP32: ready` line before enabling payment. `mpremote reset` uses MicroPython's `machine.reset()` and therefore requires MicroPython firmware; it is not a generic reset command for Arduino or ESP-IDF firmware. The app allows at most three reset/initialization attempts without a READY response, then remains unavailable rather than repeatedly resetting the board. A disconnect after readiness is retried, and the port is closed during application shutdown. Configure the preferred port with `KIOSK_COIN_READER_PORT` (default `COM3`) and baud rate with `KIOSK_COIN_READER_BAUDRATE` (default `115200`). If the configured port is missing, Windows USB serial ports with recognized ESP32/USB-serial vendor IDs or descriptors are tried automatically. The kiosk shows a payment-system status during initialization and **Payment System Unavailable. Please contact the kiosk attendant.** while the reader has not confirmed readiness.

The firmware must send a readiness line (`READY` or `ESP32: ready`) after initialization, followed by one line per accepted coin in the form `COIN:<integer>`; for example, `COIN:5` represents ₱5. Opening the serial port alone is not considered ready. Other serial lines are logged and ignored. Coin events received before READY or outside an active payment are discarded, and incomplete buffered data is cleared when starting a session or reconnecting so it cannot be credited later. The current protocol has no periodic heartbeat, so a firmware stall that leaves the USB serial port open cannot be detected until communication resumes or a read fails. The protocol reports accepted coins only; it has no refund command, so the kiosk warns users that accepted coins cannot be returned if they cancel or time out.

## Bluetooth file reception

The packaged Windows kiosk advertises an Object Push Profile (OPP) receiver while the app is running. Users can send PDF, DOC, or DOCX files from Android using **Share > Bluetooth** or from Windows using **Send to > Bluetooth device**. The app receives the file directly into its configured uploads folder, then displays it in the kiosk without opening the Windows Bluetooth File Transfer window.

Bluetooth must be enabled on the kiosk. Windows may require a one-time device pairing confirmation during setup. Only configured supported extensions (PDF, DOC, and DOCX by default) and files under the configured size limit are accepted. Received files are written atomically to the uploads folder, which is also used for USB documents.

The WinRT RFCOMM APIs require the MSIX Bluetooth capability declared in `deploy/windows/Package.appxmanifest`. The Windows build therefore produces an MSIX package rather than a standalone EXE. This does not support iPhone AirDrop or arbitrary iOS Bluetooth file sending; an iPhone workflow would need a separate local-network upload feature.

## Windows printer status and recovery

The Windows printer adapter reads the Windows spooler printer status (`PRINTER_INFO_6`) and print-job status (`JOB_INFO_1`). Before accepting coins, it checks the spooler status and blocks payment with a prominent attendant warning if Windows reports an issue or cannot be queried. It reports paper out, paper jam, offline/unavailable, cover open, low/empty toner, and generic spooler or job errors only when Windows reports those flags. Ink/toner and paper details depend on the installed printer driver; a missing status flag is not treated as proof that the hardware is error-free.

A submitted job remains pending until Windows reports `JOB_STATUS_PRINTED`. A queue submission alone is not treated as successful printing. If the printer status cannot be read, a job reports an error, or its completion cannot be verified, the paid transaction stays locked and the kiosk displays a non-dismissible attendant warning. It does not resubmit the job or reset the transaction. The attendant should use the transaction ID and job details in `logs/kiosk.log`, inspect the Windows queue and physical output for partial pages, resolve the device issue, and reconcile the payment before restarting the kiosk or authorizing another print.
````

## File: app/config/settings.py
````python
import os
import sys
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


def _default_data_directory(name: str, development_path: Path) -> Path:
    local_app_data = os.environ.get("LOCALAPPDATA")
    if getattr(sys, "frozen", False) and local_app_data:
        return Path(local_app_data) / "SelfServicePrinterKiosk" / name
    return development_path


class KioskSettings(BaseSettings):
    fullscreen: bool = True
    idle_timeout_seconds: int = 310
    temp_directory: Path = Field(
        default_factory=lambda: _default_data_directory("session_data", Path("session_data"))
    )
    transactions_directory: Path = Field(
        default_factory=lambda: _default_data_directory(
            "transactions",
            Path("transactions"),
        )
    )
    uploads_directory: Path = Field(
        default_factory=lambda: _default_data_directory(
            "uploads",
            Path("Python Kiosk Demo Price Analyzer") / "uploads",
        )
    )
    supported_extensions: tuple[str, ...] = (".pdf", ".doc", ".docx")
    max_document_bytes: int = 50 * 1024 * 1024
    render_dpi: int = 150
    min_color_saturation: int = 25
    min_color_value: int = 40
    payment_adapter: str = "esp32"
    coin_reader_port: str = "COM3"
    coin_reader_baudrate: int = 115200
    printer_adapter: str = "windows"
    printer_name: str | None = None

    model_config = SettingsConfigDict(
        env_prefix="KIOSK_",
        env_file=".env",
        env_file_encoding="utf-8",
    )


def load_settings() -> KioskSettings:
    return KioskSettings()
````

## File: app/modules/retrieval/bluetooth/ui/bluetooth.js
````javascript
(() => {
  const bluetoothPanel = document.querySelector("#bluetooth-panel");
  const receiverIndicator = document.querySelector("#bluetooth-receiver-indicator");
  const receiverMessage = document.querySelector("#bluetooth-receiver-message");
  const receivedDialog = document.querySelector("#bluetooth-received-dialog");
  const receivedFilename = document.querySelector("#bluetooth-received-filename");
  const receivedCountdown = document.querySelector("#bluetooth-received-countdown");
  const rejectedDialog = document.querySelector("#bluetooth-rejected-dialog");
  const rejectedCountdown = document.querySelector("#bluetooth-rejected-countdown");
  const retryButton = document.querySelector("#retry-bluetooth-receiver");
  const documentList = document.querySelector("#document-list");
  const retrievalScreen = document.querySelector("#retrieval");
  let pollTimer = null;
  let pollInProgress = false;
  let lastDocumentPaths = null;
  let redirectTimer = null;
  let pendingRedirectPath = null;
  let redirectSecondsRemaining = 0;
  let rejectionTimer = null;
  let rejectionRestartInProgress = false;
  let rejectionSecondsRemaining = 0;
  let receivedBatchPaths = new Set();

  const noBluetoothMessage = "No bluetooth detected";
  const assistanceMessage = "Bluetooth not turned on, ask for assistance.";

  receivedDialog.addEventListener("cancel", (event) => event.preventDefault());
  rejectedDialog.addEventListener("cancel", (event) => event.preventDefault());

  function setReceiverMessage(message, state) {
    receiverIndicator.dataset.state = state;
    receiverMessage.textContent = message;
  }

  function secondsLabel(seconds) {
    return `${seconds} ${seconds === 1 ? "second" : "seconds"}`;
  }

  function updateReceiverStatus(status) {
    if (redirectTimer !== null || (rejectionRestartInProgress && rejectedDialog.open)) {
      return;
    }

    const unavailable =
      status === assistanceMessage ||
      status.startsWith("Unavailable:");
    retryButton.classList.toggle("hidden", !unavailable);

    if (status === noBluetoothMessage) {
      setReceiverMessage(noBluetoothMessage, "error");
    } else if (unavailable) {
      setReceiverMessage(assistanceMessage, "error");
    } else if (status === "Ready to receive a Bluetooth file." || status.startsWith("Received ")) {
      setReceiverMessage("Waiting for your files", "waiting");
    } else if (status === "Receiving a Bluetooth transfer...") {
      setReceiverMessage("Receiving your file...", "receiving");
    } else if (status === "Bluetooth receiver is starting.") {
      setReceiverMessage("Starting the Bluetooth receiver...", "starting");
    } else if (status === "Transfer rejected: Only supported document types can be received.") {
      setReceiverMessage("Unsupported file type. Send a PDF, DOC, or DOCX file.", "error");
      announceRejectedTransfer();
    } else if (status.startsWith("Transfer rejected:")) {
      setReceiverMessage("The file could not be received. Please check the file and try again.", "error");
    } else if (status.startsWith("Bluetooth transfer failed:") ||
               status.startsWith("Bluetooth transfer interrupted:")) {
      setReceiverMessage("The file transfer was interrupted. Please try sending it again.", "error");
    } else {
      setReceiverMessage(status, "error");
    }
  }

  function announceRejectedTransfer() {
    if (rejectionRestartInProgress) {
      return;
    }

    rejectionRestartInProgress = true;
    rejectionSecondsRemaining = 3;
    rejectedCountdown.textContent =
      `Returning to Bluetooth in ${secondsLabel(rejectionSecondsRemaining)}...`;
    rejectedDialog.showModal();

    rejectionTimer = window.setInterval(() => {
      rejectionSecondsRemaining -= 1;
      if (rejectionSecondsRemaining > 0) {
        rejectedCountdown.textContent =
          `Returning to Bluetooth in ${secondsLabel(rejectionSecondsRemaining)}...`;
        return;
      }

      window.clearInterval(rejectionTimer);
      rejectionTimer = null;
      rejectedDialog.close();
      void restartBluetoothReceiver();
    }, 1000);
  }

  function announceReceivedFile(path) {
    if (redirectTimer !== null) {
      return;
    }
    pendingRedirectPath = path;
    redirectSecondsRemaining = 3;
    receivedFilename.textContent = path.split(/[\\/]/).pop() || path;
    receivedCountdown.textContent =
      `Opening preview in ${secondsLabel(redirectSecondsRemaining)}...`;
    if (!receivedDialog.open) {
      receivedDialog.showModal();
    }
    setReceiverMessage("File received", "received");

    redirectTimer = window.setInterval(() => {
      redirectSecondsRemaining -= 1;
      if (redirectSecondsRemaining > 0) {
        receivedCountdown.textContent =
          `Opening preview in ${secondsLabel(redirectSecondsRemaining)}...`;
        return;
      }

      window.clearInterval(redirectTimer);
      redirectTimer = null;
      const receivedPath = pendingRedirectPath;
      pendingRedirectPath = null;
      if (receivedDialog.open) {
        receivedDialog.close();
      }
      if (receivedPath) {
        void window.pricingSummary.open(
          receivedPath,
          receivedPath.split(/[\\/]/).pop(),
          "bluetooth",
        );
      }
    }, 1000);
  }

  function showReceivedFilesWithoutPreview() {
    if (redirectTimer !== null) {
      window.clearInterval(redirectTimer);
      redirectTimer = null;
      pendingRedirectPath = null;
    }
    if (receivedDialog.open) {
      receivedDialog.close();
    }
    setReceiverMessage("Files received. Select a file to preview.", "received");
  }

  async function updateBluetoothScreen() {
    if (pollInProgress) {
      return;
    }
    pollInProgress = true;

    try {
      const receiverStatus = await kioskUI.callBridge("bluetoothStatus");
      updateReceiverStatus(receiverStatus);
      const paths = await kioskUI.callBridge("listBluetoothDocuments");
      retrievalScreen.classList.toggle("has-documents", paths.length > 0);
      const serializedPaths = JSON.stringify(paths);
      if (serializedPaths !== lastDocumentPaths) {
        const previousPaths = lastDocumentPaths === null
          ? null
          : new Set(JSON.parse(lastDocumentPaths));
        lastDocumentPaths = serializedPaths;
        if (paths.length) {
          documentList.classList.remove("hidden");
          kioskUI.renderDocuments(paths);
        } else {
          documentList.replaceChildren();
          documentList.classList.add("hidden");
          document.querySelector("#bluetooth-pagination").classList.add("hidden");
          kioskUI.clearMessage();
        }
        if (previousPaths !== null) {
          const newlyReceived = paths.filter((path) => !previousPaths.has(path));
          if (newlyReceived.length > 0) {
            newlyReceived.forEach((path) => receivedBatchPaths.add(path));
            if (receivedBatchPaths.size > 1) {
              showReceivedFilesWithoutPreview();
            } else {
              announceReceivedFile(newlyReceived[0]);
            }
          }
        }
      }
    } catch (error) {
      updateReceiverStatus(error.message);
      retryButton.classList.remove("hidden");
    } finally {
      pollInProgress = false;
    }
  }

  async function restartBluetoothReceiver() {
    retryButton.disabled = true;

    try {
      const result = await kioskUI.callBridge("restartBluetoothReceiver");
      if (result.startsWith("ERROR:")) {
        updateReceiverStatus(result.slice(6));
      } else {
        updateReceiverStatus(result);
      }
    } catch (error) {
      updateReceiverStatus(error.message);
      retryButton.classList.remove("hidden");
    } finally {
      retryButton.disabled = false;
      rejectionRestartInProgress = false;
    }
  }

  retryButton.addEventListener("click", restartBluetoothReceiver);

  window.bluetoothUI = {
    show() {
      bluetoothPanel.classList.remove("hidden");
      lastDocumentPaths = null;
      receivedBatchPaths = new Set();
      void kioskUI.callBridge("startBluetoothReceiver")
        .then(updateReceiverStatus)
        .catch((error) => {
          updateReceiverStatus(error.message);
          retryButton.classList.remove("hidden");
        });
      updateBluetoothScreen();
      pollTimer = window.setInterval(updateBluetoothScreen, 1500);
    },

    hide() {
      bluetoothPanel.classList.add("hidden");
      if (pollTimer !== null) {
        window.clearInterval(pollTimer);
        pollTimer = null;
      }
      if (redirectTimer !== null) {
        window.clearInterval(redirectTimer);
        redirectTimer = null;
        pendingRedirectPath = null;
        if (receivedDialog.open) {
          receivedDialog.close();
        }
      }
      if (rejectionTimer !== null) {
        window.clearInterval(rejectionTimer);
        rejectionTimer = null;
        rejectionRestartInProgress = false;
        if (rejectedDialog.open) {
          rejectedDialog.close();
        }
      }
      void kioskUI.callBridge("stopBluetoothReceiver")
        .then((status) => {
          if (status !== "Bluetooth receiver is off.") {
            console.error(`Bluetooth receiver did not stop: ${status}`);
          }
        })
        .catch((error) => {
          console.error("Could not stop the Bluetooth receiver.", error);
        });
    },
  };
})();
````

## File: app/ui/assets/css/components.css
````css
.kiosk-shell {
  max-width: 1100px;
  min-height: 100vh;
  margin: auto;
  padding: 32px;
}

.kiosk-header {
  text-align: center;
  margin-bottom: 32px;
}

.source-button,
.document-button {
  min-height: 72px;
  border: 2px solid #087b3f;
  border-radius: 12px;
  background: #fff;
  color: #172033;
}

.secondary-button {
  min-width: 0;
  min-height: 46px;
  padding: 10px 16px;
  border: 1px solid var(--kiosk-green-border);
  border-radius: 10px;
  background: #fff;
  color: var(--kiosk-green-dark);
  font-weight: var(--font-weight-semibold);
  transition: background-color 140ms ease, border-color 140ms ease, transform 140ms ease;
}

.secondary-button:hover:not(:disabled) {
  transform: translateY(-1px);
  border-color: var(--kiosk-green);
  background: var(--kiosk-green-soft);
}

.secondary-button:focus-visible {
  outline: 3px solid var(--kiosk-green-bright);
  outline-offset: 3px;
}

.secondary-button:disabled {
  cursor: not-allowed;
  opacity: 0.5;
}

.document-list {
  display: grid;
  gap: 12px;
  margin: 24px 0;
}

.document-button {
  width: 100%;
  padding: 16px;
  text-align: left;
}

.secondary-button.hidden {
  display: none;
}

.usb-screen {
  display: flex;
  width: min(100% - 48px, 1180px);
  height: 100%;
  min-height: 0;
  max-height: 100%;
  flex-direction: column;
  margin: 0 auto;
  padding: 20px 24px;
  overflow: hidden;
  border: 1px solid #d7e0eb;
  border-radius: 20px;
  background: #fff;
  box-shadow: 0 12px 32px rgba(23, 32, 51, 0.1);
  text-align: left;
}

.usb-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 24px;
  flex: 0 0 auto;
  padding-bottom: 14px;
  border-bottom: 1px solid #e2e8f0;
}

.usb-heading {
  min-width: 0;
}

.usb-eyebrow {
  margin: 0 0 8px;
  color: #087b3f;
  font-size: var(--font-size-small);
  font-weight: var(--font-weight-regular);
  letter-spacing: 0.1em;
  line-height: var(--line-height-small);
}

.usb-heading h2 {
  margin: 0;
  font-size: var(--font-size-h2);
}

.usb-heading > p:last-child {
  max-width: 560px;
  margin: 6px 0 0;
  color: #536176;
  font-size: var(--font-size-body);
  line-height: var(--line-height-body);
}

.usb-actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: flex-end;
  gap: 10px;
}

.usb-actions .secondary-button {
  min-height: 46px;
  padding: 8px 14px;
  background: #fff;
  font-weight: var(--font-weight-semibold);
}

.usb-actions .usb-icon-button {
  display: inline-flex;
  flex: 0 0 56px;
  align-items: center;
  justify-content: center;
  width: 56px;
  min-width: 56px;
  padding: 12px;
}

.usb-icon-button svg {
  display: block;
  width: 24px;
  height: 24px;
  stroke: currentColor;
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-width: 2;
}

.usb-actions #refresh-usb-button {
  border-color: #087b3f;
  background: #087b3f;
  color: #fff;
}

.usb-location {
  flex: 0 0 auto;
  margin: 10px 0 0;
  padding: 9px 12px;
  overflow-wrap: anywhere;
  border-radius: 10px;
  background: #f1f5f9;
  color: #334155;
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-semibold);
}

.usb-search {
  display: grid;
  gap: 8px;
  flex: 0 0 auto;
  margin: 10px 0;
  color: #334155;
  font-size: var(--font-size-secondary);
  font-weight: var(--font-weight-regular);
}

.usb-search input {
  width: 100%;
  min-height: 44px;
  padding: 9px 12px;
  border: 1px solid #b8c5d3;
  border-radius: 10px;
  background: #fff;
  color: #172033;
  font: inherit;
}

.usb-search input:focus-visible,
.usb-actions button:focus-visible,
.usb-entry:focus-visible {
  outline: 3px solid #0c8b49;
  outline-offset: 3px;
}

.usb-status {
  min-height: 22px;
  flex: 0 0 auto;
  margin: 10px 0;
  overflow-wrap: anywhere;
  color: #536176;
  font-size: var(--font-size-body);
  line-height: var(--line-height-body);
}

.usb-status.loading {
  color: #087b3f;
}

.usb-status.error {
  color: #a32020;
  font-weight: var(--font-weight-semibold);
}

.usb-status.success {
  color: #17613a;
  font-weight: var(--font-weight-semibold);
}

.usb-status.empty {
  padding: 16px;
  border: 1px dashed #b8c5d3;
  border-radius: 12px;
  background: #f8fafc;
}

.usb-screen .document-list {
  min-height: 0;
  flex: 1 1 auto;
  align-content: start;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
  margin: 0;
  overflow: hidden;
}

.usb-entry {
  display: grid;
  grid-template-columns: 40px minmax(0, 1fr);
  align-items: center;
  gap: 12px;
  width: 100%;
  min-height: 76px;
  padding: 12px;
  border: 1px solid #cbd5e1;
  border-radius: 14px;
  background: #fff;
  color: #172033;
  text-align: left;
  transition: border-color 120ms ease, background-color 120ms ease, box-shadow 120ms ease;
}

.usb-entry[hidden] {
  display: none;
}

.usb-entry:hover {
  transform: translateY(-2px);
  border-color: #70a887;
  background: #f6fbf7;
  box-shadow: 0 7px 16px rgba(8, 123, 63, 0.1);
}

.usb-drive-entry {
  border-color: #c4decd;
  background: #eff8f2;
}

.usb-entry-icon {
  display: grid;
  width: 38px;
  height: 38px;
  place-items: center;
  border-radius: 10px;
  background: var(--kiosk-green-soft);
  color: var(--kiosk-green);
  font-size: var(--font-size-h2);
  line-height: var(--line-height-small);
  text-align: center;
}

.usb-entry-text {
  display: grid;
  min-width: 0;
  gap: 5px;
}

.usb-entry-title {
  overflow-wrap: anywhere;
  font-size: var(--font-size-h5);
  font-weight: var(--font-weight-semibold);
}

.usb-entry-detail {
  overflow-wrap: anywhere;
  color: #64748b;
  font-size: var(--font-size-secondary);
}

@media (max-width: 760px) {
  .usb-screen {
    padding: 20px;
  }

  .usb-header {
    flex-direction: column;
  }

  .usb-actions {
    justify-content: flex-start;
    width: 100%;
  }

  .usb-actions .secondary-button {
    flex: 1;
  }

  .usb-actions .usb-icon-button {
    flex: 0 0 56px;
  }

  .usb-screen .document-list {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

.pricing-summary-screen {
  display: flex;
  width: 100%;
  height: 100%;
  min-height: 0;
  max-height: 100%;
  flex-direction: column;
  margin: 0 auto;
  padding: 14px 18px;
  overflow: hidden;
  border: 1px solid #d7e0eb;
  border-radius: 14px;
  background: #f4f8f5;
}

.pricing-summary-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 20px;
  flex: 0 0 auto;
  margin-bottom: 8px;
}

.pricing-summary-header h2 {
  margin: 0;
  font-size: var(--font-size-h2);
  overflow-wrap: anywhere;
}

.pricing-summary-header #pricing-document-name {
  margin: 8px 0 0;
  color: #536176;
  font-weight: var(--font-weight-semibold);
  overflow-wrap: anywhere;
}

.pricing-status {
  min-height: 20px;
  flex: 0 0 auto;
  margin: 0 0 8px;
  color: #536176;
  overflow-wrap: anywhere;
}

.pricing-status.error,
.pricing-preview-status.error {
  color: #a32020;
  font-weight: var(--font-weight-semibold);
}

.pricing-status.success,
.pricing-preview-status.success {
  color: #17613a;
  font-weight: var(--font-weight-semibold);
}

.pricing-status.loading,
.pricing-preview-status.loading {
  color: #087b3f;
}

.pricing-summary-layout {
  display: grid;
  min-height: 0;
  flex: 1 1 auto;
  grid-template-columns: minmax(170px, 0.72fr) minmax(250px, 1.3fr) minmax(205px, 0.88fr);
  align-items: stretch;
  gap: 12px;
  overflow: hidden;
}

.pricing-options,
.pricing-preview,
.pricing-breakdown {
  display: flex;
  min-width: 0;
  min-height: 0;
  flex-direction: column;
  padding: 13px;
  border: 1px solid #d7e0eb;
  border-radius: 13px;
  background: #fff;
  box-shadow: 0 5px 16px rgba(28, 57, 39, 0.05);
  overflow: hidden;
}

.pricing-options h3,
.pricing-breakdown h3 {
  flex: 0 0 auto;
  margin: 0 0 8px;
  font-size: var(--font-size-h3);
}

.pricing-options > label {
  display: grid;
  gap: 8px;
  flex: 0 0 auto;
  margin: 10px 0 4px;
  color: #334155;
  font-size: var(--font-size-secondary);
  font-weight: var(--font-weight-medium);
}

.pricing-options select,
.pricing-options input {
  width: 100%;
  min-height: 42px;
  padding: 8px 10px;
  border: 1px solid #b8c5d3;
  border-radius: 9px;
  background: #fff;
  color: #172033;
  font: inherit;
}

.pricing-options select:focus-visible,
.pricing-options input:focus-visible,
.pricing-preview-toolbar button:focus-visible,
.pricing-page-card:focus-visible,
.pricing-summary-header button:focus-visible {
  outline: 3px solid #0c8b49;
  outline-offset: 3px;
}

.pricing-options-note {
  margin: auto 0 0;
  color: #536176;
  font-size: var(--font-size-small);
  line-height: var(--line-height-small);
}

.pricing-preview-toolbar {
  display: flex;
  flex: 0 0 auto;
  align-items: center;
  justify-content: center;
  gap: 8px;
}

.pricing-preview-toolbar .secondary-button {
  min-width: 92px;
  min-height: 40px;
  padding: 7px 10px;
}

#pricing-page-indicator {
  min-width: 90px;
  color: #536176;
  font-size: var(--font-size-small);
  font-weight: var(--font-weight-regular);
  text-align: center;
  line-height: var(--line-height-small);
}

.pricing-preview-toolbar button:disabled {
  cursor: not-allowed;
  opacity: 0.5;
}

.pricing-preview-status {
  min-height: 18px;
  flex: 0 0 auto;
  margin: 6px 0;
  color: #536176;
}

.pricing-preview-stage {
  display: flex;
  min-height: 0;
  flex: 1 1 auto;
  align-items: center;
  justify-content: center;
  width: 100%;
  margin: 0;
  padding: 8px;
  overflow: hidden;
  border: 1px solid #d7e0eb;
  border-radius: 12px;
  background: #e8edf3;
}

.pricing-preview-stage.landscape {
  width: 100%;
}

.pricing-preview-stage img {
  display: block;
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
  background: #fff;
  box-shadow: 0 3px 14px rgba(23, 32, 51, 0.18);
}

.pricing-preview-stage img.rotated {
  transform: rotate(90deg) scale(0.72);
}

.pricing-page-strip {
  display: block;
  flex: 0 0 auto;
  margin: 8px 0;
  padding: 0;
  overflow: hidden;
}

.pricing-page-card {
  display: grid;
  grid-template-columns: minmax(70px, 0.7fr) minmax(0, 1.3fr) minmax(0, 1.4fr) auto;
  align-items: center;
  gap: 6px 10px;
  width: 100%;
  min-height: 58px;
  padding: 8px 10px;
  border: 1px solid #cbd5e1;
  border-radius: 10px;
  background: #fff;
  color: #172033;
  text-align: left;
  cursor: pointer;
}

.pricing-page-card.current {
  border-color: #087b3f;
  box-shadow: inset 0 0 0 2px #087b3f;
}

.pricing-page-card.excluded {
  background: #f1f5f9;
  color: #64748b;
}

.pricing-page-card strong,
.pricing-page-card span {
  overflow-wrap: anywhere;
}

.pricing-page-card .pricing-page-detection {
  color: #536176;
  font-size: var(--font-size-small);
  line-height: var(--line-height-small);
}

.pricing-page-card .pricing-page-mode {
  color: #405167;
  font-size: var(--font-size-small);
  line-height: var(--line-height-small);
}

.pricing-page-card .pricing-page-price {
  font-size: var(--font-size-small);
  font-weight: var(--font-weight-regular);
  line-height: var(--line-height-small);
}

.pricing-page-note {
  flex: 0 0 auto;
  margin: 0;
  padding: 8px 10px;
  border-left: 4px solid #087b3f;
  border-radius: 6px;
  background: #eef4f9;
  color: #405167;
  font-size: var(--font-size-small);
  line-height: var(--line-height-small);
}

.pricing-breakdown dl {
  display: grid;
  flex: 0 0 auto;
  gap: 6px;
  margin: 0;
}

.pricing-breakdown dl div,
.pricing-color-tiers div {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
  font-size: var(--font-size-small);
  line-height: var(--line-height-small);
}

.pricing-breakdown dt {
  color: #536176;
}

.pricing-breakdown dd {
  margin: 0;
  font-weight: var(--font-weight-semibold);
  text-align: right;
}

.pricing-breakdown h4 {
  flex: 0 0 auto;
  margin: 12px 0 6px;
  font-size: var(--font-size-h4);
}

.pricing-color-tiers {
  display: grid;
  min-height: 0;
  gap: 5px;
  overflow: hidden;
  color: #536176;
  font-size: var(--font-size-small);
  line-height: var(--line-height-small);
}

.pricing-color-tiers:empty::after {
  content: "No colored pages selected";
  color: #64748b;
}

.pricing-cost-row {
  display: flex;
  flex: 0 0 auto;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
  padding-top: 6px;
  border-top: 1px solid #d7e0eb;
  font-size: var(--font-size-small);
  line-height: var(--line-height-small);
}

.pricing-cost-row span {
  color: #536176;
  font-weight: var(--font-weight-semibold);
}

.pricing-cost-row strong {
  color: #172033;
}

.pricing-grand-total {
  display: flex;
  flex-direction: column;
  gap: 3px;
  flex: 0 0 auto;
  margin-top: auto;
  padding-top: 10px;
  border-top: 2px solid #d7e0eb;
}

.pricing-grand-total span {
  color: #536176;
  font-weight: var(--font-weight-semibold);
}

.pricing-grand-total strong {
  color: #172033;
  font-size: var(--font-size-h2);
}

@media (max-width: 850px) {
  .pricing-summary-layout {
    grid-template-columns: minmax(0, 1fr) minmax(185px, 0.78fr);
    grid-template-rows: minmax(0, 1.25fr) minmax(0, 0.75fr);
    grid-template-areas:
      "preview breakdown"
      "options breakdown";
  }

  .pricing-options { grid-area: options; }
  .pricing-preview { grid-area: preview; }
  .pricing-breakdown {
    grid-area: breakdown;
  }
}

@media (max-width: 700px) {
  .pricing-summary-screen {
    padding: 10px;
  }

  .pricing-summary-header {
    align-items: center;
  }

  .pricing-summary-header .secondary-button {
    min-width: 90px;
  }

  .pricing-summary-layout {
    grid-template-columns: minmax(0, 1fr) minmax(145px, 0.72fr);
    grid-template-rows: minmax(0, 1fr) minmax(0, 0.7fr);
  }

  .pricing-options,
  .pricing-preview,
  .pricing-breakdown {
    padding: 9px;
  }

  .pricing-options > label {
    margin: 6px 0 3px;
  }

  .pricing-options select,
  .pricing-options input {
    min-height: 36px;
    padding: 6px 8px;
    font-size: var(--font-size-body);
  }

  .pricing-page-card {
    grid-template-columns: 1fr auto;
  }

  .pricing-page-card .pricing-page-detection,
  .pricing-page-card .pricing-page-mode {
    display: none;
  }

  .pricing-page-note {
    display: none;
  }
}

.scan-screen {
  display: flex;
  width: min(100% - 48px, 900px);
  height: 100%;
  min-height: 0;
  max-height: 100%;
  flex-direction: column;
  justify-content: center;
  max-width: 760px;
  margin: 0 auto;
  padding: clamp(20px, 3vw, 32px);
  overflow: hidden;
  border: 1px solid #d7e0eb;
  border-radius: 16px;
  background: #fff;
  box-shadow: 0 8px 24px rgba(28, 57, 39, 0.06);
  text-align: left;
}

.scan-header h2 {
  margin: 0;
  font-size: var(--font-size-h2);
}

.scan-header > p:last-child {
  margin: 12px 0 0;
  color: #536176;
  font-size: var(--font-size-body);
  line-height: var(--line-height-body);
}

.scan-instructions {
  display: grid;
  gap: 10px;
  margin: 20px 0;
  padding-left: 28px;
  color: #334155;
  font-size: var(--font-size-secondary);
  line-height: var(--line-height-small);
}

.scan-status {
  min-height: 24px;
  flex: 0 0 auto;
  margin: 12px 0;
  color: #536176;
  font-size: var(--font-size-body);
  line-height: var(--line-height-body);
}

.scan-status.loading {
  color: #087b3f;
}

.scan-status.error {
  color: #a32020;
  font-weight: var(--font-weight-semibold);
}

.scan-status.success {
  color: #17613a;
  font-weight: var(--font-weight-semibold);
}

.scan-actions {
  display: flex;
  justify-content: space-between;
  flex: 0 0 auto;
  gap: 12px;
  margin-top: 8px;
}

.scan-actions .secondary-button,
.scan-primary-button {
  min-height: 48px;
  padding: 10px 18px;
  border-radius: 10px;
  font-weight: var(--font-weight-semibold);
}

.scan-actions .secondary-button {
  border: 1px solid #b8c5d3;
  background: #fff;
  color: #172033;
}

.scan-primary-button {
  border: 1px solid #087b3f;
  background: #087b3f;
  color: #fff;
}

.scan-actions button:focus-visible {
  outline: 3px solid #0c8b49;
  outline-offset: 3px;
}

.scan-actions button:disabled {
  cursor: wait;
  opacity: 0.6;
}

@media (max-width: 600px) {
  .scan-screen {
    padding: 22px;
  }

  .scan-actions {
    flex-direction: column-reverse;
  }
}

@media (max-width: 600px) and (max-height: 700px) {
  .scan-screen {
    padding: 12px;
  }

  .scan-header h2 {
    font-size: var(--font-size-h2);
  }

  .scan-header > p:last-child {
    margin-top: 8px;
    font-size: var(--font-size-secondary);
    line-height: var(--line-height-small);
  }

  .scan-instructions {
    gap: 6px;
    margin: 12px 0;
    padding-left: 22px;
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  .scan-status {
    min-height: 0;
    margin: 6px 0;
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  .scan-actions .secondary-button,
  .scan-primary-button {
    min-height: 40px;
    padding: 8px 12px;
  }
}

.selection-status {
  width: 100%;
  margin: 8px 0 0;
  color: #17613a;
  font-weight: var(--font-weight-semibold);
  text-align: center;
}

.selection-status.error {
  color: #a32020;
}

.payment-screen,
.printing-screen,
.thank-you-screen {
  display: flex;
  width: min(100% - 48px, 1040px);
  height: 100%;
  min-height: 0;
  max-height: 100%;
  flex-direction: column;
  justify-content: center;
  margin: 0 auto;
  padding: clamp(14px, 2vw, 24px);
  overflow: hidden;
  border: 1px solid #d7e0eb;
  border-radius: 16px;
  background: #fff;
  box-shadow: 0 8px 24px rgba(28, 57, 39, 0.06);
}

.thank-you-screen {
  align-items: center;
  gap: 16px;
  text-align: center;
}

.thank-you-screen h2 {
  margin: 0;
  font-size: var(--font-size-h2);
}

.thank-you-screen p:not(.usb-eyebrow) {
  margin: 0;
  color: #536176;
}

.grayscale-preview {
  filter: grayscale(1);
}

.payment-header,
.printing-header {
  flex: 0 0 auto;
  margin-bottom: 12px;
}

.payment-header h2,
.printing-header h2 {
  margin: 0;
  font-size: var(--font-size-h2);
}

.payment-amounts {
  display: grid;
  flex: 0 0 auto;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 10px;
}

.payment-cost-breakdown {
  display: grid;
  flex: 0 0 auto;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 10px;
  margin: 0 0 12px;
  padding: 12px 16px;
  border: 1px solid #d7e0eb;
  border-radius: 12px;
  background: #f5f8fb;
}

.payment-cost-breakdown div {
  display: flex;
  min-width: 0;
  flex-direction: column;
  gap: 5px;
}

.payment-cost-breakdown dt {
  color: #536176;
  font-size: var(--font-size-small);
  font-weight: var(--font-weight-regular);
  line-height: var(--line-height-small);
}

.payment-cost-breakdown dd {
  margin: 0;
  color: #172033;
  font-size: var(--font-size-h3);
  font-weight: var(--font-weight-semibold);
}

.payment-amount-card {
  display: flex;
  min-height: 88px;
  flex-direction: column;
  justify-content: center;
  gap: 8px;
  padding: 12px 16px;
  border: 1px solid #d7e0eb;
  border-radius: 14px;
  background: #f5f8fb;
}

.payment-amount-card span {
  color: #536176;
  font-size: var(--font-size-secondary);
  font-weight: var(--font-weight-regular);
}

.payment-amount-card strong {
  color: #172033;
  font-size: var(--font-size-h2);
}

.payment-remaining-card.ready {
  border-color: #20834b;
  background: #e8f7ed;
}

.payment-remaining-card.ready strong,
.payment-remaining-card.ready span {
  color: #17613a;
}

.payment-status {
  min-height: 24px;
  flex: 0 0 auto;
  margin: 12px 0 8px;
  color: #536176;
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-regular);
}

.payment-status.ready {
  color: #17613a;
}

.payment-status.error {
  color: #a32020;
}

.payment-no-change-warning,
.payment-overpayment-warning,
.payment-confirmation-warning {
  flex: 0 0 auto;
  margin: 7px 0;
  padding: 9px 12px;
  border-radius: 10px;
  font-weight: var(--font-weight-semibold);
  line-height: var(--line-height-body);
}

.payment-no-change-warning {
  border: 1px solid #d48b16;
  background: #fff7e6;
  color: #704300;
  font-size: var(--font-size-secondary);
}

.payment-overpayment-warning {
  border: 1px solid #bd5b28;
  background: #fff0e8;
  color: #7a2c0c;
}

.payment-confirmation-warning {
  border: 1px solid #a32020;
  background: #fff0f0;
  color: #7b1717;
}

.payment-eject-instructions {
  flex: 0 0 auto;
  margin: 6px 0;
  color: #536176;
  font-size: var(--font-size-small);
  line-height: var(--line-height-body);
}

.payment-primary-button,
.payment-cancel-button {
  min-height: 48px;
  padding: 10px 20px;
  border: 1px solid #17613a;
  border-radius: 10px;
  background: #20834b;
  color: #fff;
  font: inherit;
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-semibold);
  cursor: pointer;
}

.payment-primary-button {
  width: 100%;
  flex: 0 0 auto;
  margin-top: 12px;
}

.payment-primary-button:disabled {
  border-color: #a9b4c0;
  background: #c8d0d9;
  color: #5a6674;
  cursor: not-allowed;
  opacity: 0.65;
}

.payment-primary-button:focus-visible,
.payment-cancel-button:focus-visible,
.payment-denominations button:focus-visible,
.payment-eject-actions button:focus-visible {
  outline: 3px solid #0c8b49;
  outline-offset: 3px;
}

.payment-eject-dialog {
  width: min(520px, calc(100vw - 32px));
  padding: 0;
  border: 0;
  border-radius: 18px;
  box-shadow: 0 24px 70px rgba(0, 0, 0, 0.3);
}

.inactivity-dialog {
  width: min(560px, calc(100vw - 32px));
  padding: 0;
  border: 0;
  border-radius: 18px;
  box-shadow: 0 24px 70px rgba(0, 0, 0, 0.3);
}

.inactivity-dialog::backdrop {
  background: rgba(15, 23, 42, 0.72);
}

.inactivity-dialog-content {
  display: flex;
  flex-direction: column;
  gap: 14px;
  padding: 28px;
}

.inactivity-dialog-content h2,
.inactivity-dialog-content p {
  margin: 0;
}

.inactivity-dialog-content h2 {
  font-size: var(--font-size-h2);
}

.inactivity-dialog-content p:not(.usb-eyebrow) {
  color: #536176;
  font-size: var(--font-size-body);
  line-height: var(--line-height-body);
}

.inactivity-dialog-content .inactivity-countdown {
  color: #a32020;
  font-weight: var(--font-weight-semibold);
}

#session-cleanup-dialog .session-cleanup-status {
  font-size: var(--font-size-secondary);
  font-weight: var(--font-weight-regular);
}

.session-cleanup-status:empty {
  display: none;
}

.inactivity-dialog-content button {
  min-height: 54px;
  margin-top: 6px;
}

.payment-eject-dialog::backdrop {
  background: rgba(15, 23, 42, 0.72);
}

.payment-eject-content {
  padding: 28px;
}

.payment-eject-content h2 {
  margin: 0 0 12px;
}

.payment-eject-content p {
  margin: 0;
  color: #536176;
  font-size: var(--font-size-body);
  line-height: var(--line-height-body);
}

.payment-eject-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-top: 24px;
}

.payment-eject-actions button {
  flex: 1 1 180px;
  min-height: 54px;
  padding: 10px 14px;
  border-radius: 9px;
  font: inherit;
  font-weight: var(--font-weight-semibold);
  cursor: pointer;
}

.payment-eject-actions .secondary-button {
  border: 1px solid #087b3f;
}

.payment-cancel-button {
  min-height: 54px;
  padding: 10px 14px;
  border-color: #a32020;
  background: #a32020;
  font-size: var(--font-size-body);
}

.printing-header p:last-child {
  margin: 8px 0 0;
  color: #536176;
  overflow-wrap: anywhere;
}

.printing-payment-detail {
  padding: 12px 16px;
  border-radius: 8px;
  background: #e8f7ed;
  color: #17613a;
  font-weight: var(--font-weight-semibold);
}

.printing-preview-toolbar {
  display: flex;
  flex: 0 0 auto;
  align-items: center;
  justify-content: center;
  gap: 14px;
  margin: 16px 0;
}

.printing-preview-toolbar button {
  min-height: 48px;
  padding: 8px 16px;
}

.printing-preview-toolbar button:disabled {
  cursor: not-allowed;
  opacity: 0.5;
}

.printing-status {
  min-height: 24px;
  color: #536176;
  font-weight: var(--font-weight-semibold);
}

.printing-status.error {
  color: #a32020;
}

.printing-status.success {
  color: #17613a;
}

.printing-preview-stage {
  display: flex;
  min-height: 0;
  flex: 1 1 auto;
  align-items: center;
  justify-content: center;
  padding: 12px;
  overflow: hidden;
  border: 1px solid #d7e0eb;
  border-radius: 12px;
  background: #e8edf3;
}

.printing-preview-stage img {
  display: block;
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
  background: #fff;
  box-shadow: 0 3px 14px rgba(23, 32, 51, 0.18);
}

.printing-actions {
  display: flex;
  flex: 0 0 auto;
  gap: 12px;
  margin-top: 10px;
}

.printing-actions .payment-primary-button {
  flex: 1;
}

@media (max-width: 680px) {
  .payment-amounts {
    grid-template-columns: 1fr;
  }

  .payment-amount-card {
    min-height: 64px;
  }

  .printing-actions {
    flex-direction: column;
  }
}

@media (max-height: 700px) {
  .pricing-summary-screen {
    padding-top: 8px;
    padding-bottom: 8px;
  }

  .pricing-summary-header {
    margin-bottom: 4px;
  }

  .pricing-summary-header h2 {
    font-size: var(--font-size-h2);
  }

  .pricing-status {
    min-height: 16px;
    margin-bottom: 4px;
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  .pricing-options,
  .pricing-preview,
  .pricing-breakdown {
    padding: 9px;
  }

  .pricing-options > label {
    margin-top: 6px;
  }

  .pricing-options-note {
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  .pricing-page-note {
    padding: 6px 8px;
  }

  .payment-screen,
  .printing-screen {
    padding-top: 10px;
    padding-bottom: 10px;
  }

  .payment-header,
  .printing-header {
    margin-bottom: 6px;
  }

  .payment-header h2,
  .printing-header h2 {
    font-size: var(--font-size-h2);
  }

  .payment-amount-card {
    min-height: 72px;
  }

  .payment-cost-breakdown {
    gap: 6px;
    margin-bottom: 6px;
    padding: 8px 10px;
  }

  .payment-cost-breakdown dt {
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  .payment-cost-breakdown dd {
    font-size: var(--font-size-h3);
  }

  .payment-status {
    margin: 6px 0;
  }

  .payment-no-change-warning,
  .payment-overpayment-warning,
  .payment-confirmation-warning {
    margin: 4px 0;
    padding: 6px 9px;
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  .payment-eject-instructions {
    margin: 3px 0;
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  .payment-primary-button {
    min-height: 42px;
    margin-top: 7px;
  }

  .printing-preview-toolbar {
    margin: 8px 0;
  }
}

@media (max-width: 680px) and (max-height: 700px) {
  .payment-screen {
    padding: 8px 12px;
  }

  .payment-header {
    margin-bottom: 4px;
  }

  .payment-header h2 {
    font-size: var(--font-size-h2);
  }

  .payment-amounts {
    gap: 6px;
  }

  .payment-amount-card {
    min-height: 54px;
    gap: 4px;
    padding: 6px 10px;
  }

  .payment-cost-breakdown {
    gap: 4px;
    margin-bottom: 4px;
    padding: 6px 8px;
  }

  .payment-cost-breakdown dt {
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  .payment-cost-breakdown dd {
    font-size: var(--font-size-h3);
  }

  .payment-amount-card span {
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  .payment-amount-card strong {
    font-size: var(--font-size-h2);
  }

  .payment-status {
    min-height: 18px;
    margin: 5px 0;
    font-size: var(--font-size-secondary);
  }

  .payment-no-change-warning,
  .payment-overpayment-warning,
  .payment-confirmation-warning {
    margin: 3px 0;
    padding: 5px 8px;
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  .payment-eject-instructions {
    margin: 2px 0;
    font-size: var(--font-size-small);
    line-height: var(--line-height-small);
  }

  .payment-primary-button {
    min-height: 38px;
    margin-top: 4px;
  }
}
````

## File: app/ui/assets/css/kiosk-ui.css
````css
/* =========================================================================
   Printify Kiosk UI  -  one stylesheet for every screen.
   Replaces components.css, kiosk.css and screens.css.
   Load order:  base.css  ->  kiosk-ui.css

   Layout rules
   - The shell is exactly one viewport tall (100dvh). Nothing scrolls the page.
   - Every screen is a "card" with three bands: header / body / footer.
     Only the body may scroll, and only when its content truly needs it.
   - Sizes scale with viewport HEIGHT (the limiting side on a kiosk).
   Sections
     0 Tokens   1 Shell + header   2 Buttons   3 Fields   4 Status
     5 Screen card   6 Selection   7 Retrieval (BT/USB/Scan)   8 Pricing
     9 Payment   10 Printing   11 Thank you   12 Dialogs   13 Motion
   ========================================================================= */

/* ---------- 0. Tokens ---------- */
:root {
  /* Type (Inter comes from base.css). Scales with height: 720px -> ~17px body, 1080px -> 21px */
  --font-size-h1: clamp(30px, 4.6vh, 44px);
  --font-size-h2: clamp(24px, 3.8vh, 34px);
  --font-size-h3: clamp(20px, 3vh, 26px);
  --font-size-h4: clamp(18px, 2.6vh, 22px);
  --font-size-h5: clamp(16px, 2.3vh, 20px);
  --font-size-h6: clamp(15px, 2.1vh, 18px);
  --font-size-body: clamp(16px, 2.4vh, 21px);
  --font-size-secondary: clamp(14px, 2vh, 18px);
  --font-size-small: clamp(13px, 1.75vh, 15px);

  /* Colour */
  --c-green: #6d28d9;
  --c-green-dark: #5b21b6;
  --c-green-bright: #7c3aed;
  --c-green-soft: #f3e8ff;
  --c-green-line: #d8b4fe;
  --c-ink: #172033;
  --c-ink-2: #334155;
  --c-muted: #536176;
  --c-line: #d7e0eb;
  --c-line-soft: #e6ecf3;
  --c-page: #f7f5fa;
  --c-surface: #ffffff;
  --c-band: #faf8fc;
  --c-field: #f4f7fa;
  --c-danger: #a32020;
  --c-danger-soft: #fff0f0;
  --c-danger-line: #efbcbc;
  --c-warn: #704300;
  --c-warn-soft: #fff7e6;
  --c-warn-line: #e3b45d;
  --c-ok: #5b21b6;
  --c-ok-soft: #f3e8ff;
  --c-ok-line: #d8b4fe;

  /* Shape */
  --r-sm: 10px;
  --r-md: 14px;
  --r-lg: 20px;
  --shadow-card: 0 1px 2px rgba(23, 32, 51, 0.05), 0 8px 24px rgba(23, 32, 51, 0.06);
  --shadow-pop: 0 24px 70px rgba(15, 23, 42, 0.32);

  /* Space + size */
  --gap: clamp(10px, 1.7vh, 18px);
  --pad-x: clamp(18px, 2.2vw, 32px);
  --pad-y: clamp(12px, 2vh, 22px);
  --shell-pad: clamp(10px, 1.8vh, 20px);
  --header-h: clamp(52px, 8vh, 72px);
  --control-h: clamp(50px, 7.4vh, 68px);
  --field-h: clamp(44px, 6vh, 58px);
  --content-w: 1440px;

  /* Black SVG -> --c-green-dark (#5b21b6) */
  --icon-green: brightness(0) saturate(100%) invert(19%) sepia(98%) saturate(2380%) hue-rotate(263deg) brightness(88%) contrast(95%);

  color: var(--c-ink);
  background: var(--c-page);
}

/* ---------- 1. Shell + header ---------- */
html, body { background: var(--c-page); }

.kiosk-shell {
  display: grid;
  grid-template-rows: auto minmax(0, 1fr);
  gap: var(--gap);
  width: 100%;
  max-width: none;
  height: 100vh;
  height: 100dvh;
  min-height: 0;
  margin: 0;
  padding: var(--shell-pad) var(--shell-pad) calc(var(--shell-pad) + 2px);
  overflow: hidden;
}

.standby-screen {
  position: fixed;
  z-index: 1000;
  inset: 0;
  display: grid;
  place-items: center;
  padding: clamp(24px, 5vw, 64px);
  background: var(--c-page);
  cursor: pointer;
  transition: opacity 450ms ease;
  text-align: center;
}
.standby-screen.hidden { display: none; }
.standby-screen.standby-fading {
  opacity: 0;
  pointer-events: none;
}
.selection-screen.standby-wake-enter {
  animation: standby-options-enter 450ms ease both;
}
.standby-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: clamp(12px, 2.4vh, 24px);
}
.standby-logo-mark {
  display: grid;
  width: clamp(100px, 17vh, 156px);
  aspect-ratio: 1;
  place-items: center;
  border-radius: clamp(20px, 3vh, 30px);
  background: var(--c-green);
  box-shadow: 0 18px 48px rgba(109, 40, 217, 0.2);
}
.standby-logo-mark svg {
  display: block;
  width: 62%;
  height: 62%;
  fill: none;
  stroke: #fff;
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-width: 2.6;
}
.standby-content h1 {
  margin: 0;
  color: var(--c-ink);
  font-size: clamp(36px, 7vh, 72px);
  font-weight: var(--font-weight-bold);
}
.standby-content p {
  margin: 0;
  color: var(--c-muted);
  font-size: clamp(20px, 3.4vh, 32px);
}
.standby-wake-hint {
  margin-top: clamp(10px, 2vh, 22px);
  color: var(--c-green-dark);
  font-size: var(--font-size-secondary);
  font-weight: var(--font-weight-semibold);
}

.kiosk-header {
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  gap: 16px;
  width: min(100%, var(--content-w));
  min-height: var(--header-h);
  margin: 0 auto;
  padding: 0 4px;
  text-align: left;
}

.kiosk-brand {
  display: flex;
  align-items: center;
  gap: 12px;
  min-width: 0;
}

.kiosk-brand-mark {
  display: grid;
  flex: 0 0 auto;
  width: calc(var(--header-h) * 0.72);
  height: calc(var(--header-h) * 0.72);
  place-items: center;
  border-radius: 12px;
  background: var(--c-green);
}

.kiosk-brand-mark svg {
  display: block;
  width: 62%;
  height: 62%;
  fill: none;
  stroke: #fff;
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-width: 2.6;
}

.kiosk-brand-name {
  color: var(--c-ink);
  font-size: var(--font-size-h4);
  font-weight: var(--font-weight-regular);
  white-space: nowrap;
}

.kiosk-brand-name strong { font-weight: var(--font-weight-bold); }

.kiosk-header-label {
  justify-self: end;
  color: var(--c-muted);
  font-size: var(--font-size-secondary);
  white-space: nowrap;
}

.payment-system-indicator {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 8px;
  max-width: 360px;
  white-space: normal;
  text-align: right;
  line-height: 1.25;
}
.payment-system-indicator-dot {
  flex: 0 0 auto;
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: var(--c-warn);
}
.payment-system-indicator[data-state="connected"] { color: var(--c-ok); }
.payment-system-indicator[data-state="connected"] .payment-system-indicator-dot {
  background: var(--c-ok);
}
.payment-system-indicator[data-state="unavailable"] { color: var(--c-danger); }
.payment-system-indicator[data-state="unavailable"] .payment-system-indicator-dot {
  background: var(--c-danger);
}
.payment-system-indicator[data-state="checking"] { color: var(--c-warn); }
.payment-system-indicator[data-state="checking"] .payment-system-indicator-dot {
  background: var(--c-warn);
  animation: ks-pulse 1.4s ease-in-out infinite;
}

/* Progress along the top. Needs :has(); browsers without it simply don't show it. */
.kiosk-steps {
  display: none;
  align-items: center;
  gap: 6px;
  margin: 0;
  padding: 0;
  list-style: none;
  color: var(--c-muted);
  font-size: var(--font-size-secondary);
}

@supports selector(:has(a)) {
  .kiosk-steps { display: flex; }
}

.kiosk-steps li {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 6px 12px 6px 6px;
  border-radius: 999px;
  white-space: nowrap;
}

.kiosk-steps li::before {
  content: attr(data-n);
  display: grid;
  flex: 0 0 auto;
  width: 1.7em;
  height: 1.7em;
  place-items: center;
  border: 1.5px solid #b8c5d3;
  border-radius: 50%;
  background: #fff;
  font-size: 0.85em;
  font-weight: var(--font-weight-semibold);
  line-height: 1;
}

.kiosk-steps li + li { position: relative; margin-left: 6px; }
.kiosk-steps li + li::after {
  content: "";
  position: absolute;
  left: -9px;
  top: 50%;
  width: 6px;
  height: 2px;
  background: #cbd5e1;
}

/* done / current states, driven by whichever screen is visible */
.kiosk-shell:has(#usb-retrieval:not(.hidden), #retrieval:not(.hidden), #scan-retrieval:not(.hidden)) .kiosk-steps li:nth-child(-n+1),
.kiosk-shell:has(#pricing-summary:not(.hidden)) .kiosk-steps li:nth-child(-n+2),
.kiosk-shell:has(#payment-screen:not(.hidden)) .kiosk-steps li:nth-child(-n+3),
.kiosk-shell:has(#printing-screen:not(.hidden)) .kiosk-steps li:nth-child(-n+4),
.kiosk-shell:has(#thank-you-screen:not(.hidden)) .kiosk-steps li {
  color: var(--c-green-dark);
}

.kiosk-shell:has(#usb-retrieval:not(.hidden), #retrieval:not(.hidden), #scan-retrieval:not(.hidden)) .kiosk-steps li:nth-child(-n+1)::before,
.kiosk-shell:has(#pricing-summary:not(.hidden)) .kiosk-steps li:nth-child(-n+2)::before,
.kiosk-shell:has(#payment-screen:not(.hidden)) .kiosk-steps li:nth-child(-n+3)::before,
.kiosk-shell:has(#printing-screen:not(.hidden)) .kiosk-steps li:nth-child(-n+4)::before,
.kiosk-shell:has(#thank-you-screen:not(.hidden)) .kiosk-steps li::before {
  content: "\2713";
  border-color: var(--c-green);
  background: var(--c-green);
  color: #fff;
}

.kiosk-shell:has(#selection:not(.hidden)) .kiosk-steps li:nth-child(1),
.kiosk-shell:has(#usb-retrieval:not(.hidden), #retrieval:not(.hidden), #scan-retrieval:not(.hidden)) .kiosk-steps li:nth-child(2),
.kiosk-shell:has(#pricing-summary:not(.hidden)) .kiosk-steps li:nth-child(3),
.kiosk-shell:has(#payment-screen:not(.hidden)) .kiosk-steps li:nth-child(4),
.kiosk-shell:has(#printing-screen:not(.hidden)) .kiosk-steps li:nth-child(5) {
  background: var(--c-green-soft);
  color: var(--c-ink);
  font-weight: var(--font-weight-semibold);
}

.kiosk-shell:has(#selection:not(.hidden)) .kiosk-steps li:nth-child(1)::before,
.kiosk-shell:has(#usb-retrieval:not(.hidden), #retrieval:not(.hidden), #scan-retrieval:not(.hidden)) .kiosk-steps li:nth-child(2)::before,
.kiosk-shell:has(#pricing-summary:not(.hidden)) .kiosk-steps li:nth-child(3)::before,
.kiosk-shell:has(#payment-screen:not(.hidden)) .kiosk-steps li:nth-child(4)::before,
.kiosk-shell:has(#printing-screen:not(.hidden)) .kiosk-steps li:nth-child(5)::before {
  content: attr(data-n);
  border-color: var(--c-green);
  background: var(--c-green);
  color: #fff;
}

/* ---------- 2. Buttons ---------- */
.btn,
.secondary-button,
.btn-primary,
.payment-primary-button,
.payment-cancel-button,
.screen-primary-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  min-width: 0;
  min-height: var(--control-h);
  padding: 0 clamp(18px, 2.4vh, 28px);
  border: 1.5px solid var(--c-green-line);
  border-radius: var(--r-md);
  background: #fff;
  color: var(--c-green-dark);
  font-family: inherit;
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-semibold);
  line-height: 1.2;
  text-align: center;
  white-space: nowrap;
  cursor: pointer;
  touch-action: manipulation;
  -webkit-user-select: none;
  user-select: none;
  transition: background-color 140ms ease, border-color 140ms ease, transform 140ms ease, box-shadow 140ms ease;
}

.btn:hover:not(:disabled),
.secondary-button:hover:not(:disabled) {
  transform: translateY(-1px);
  border-color: var(--c-green);
  background: var(--c-green-soft);
}

.btn-primary,
.payment-primary-button,
.screen-primary-button {
  min-width: clamp(160px, 22vh, 240px);
  border-color: var(--c-green);
  background: var(--c-green);
  color: #fff;
}

.btn-primary:hover:not(:disabled),
.payment-primary-button:hover:not(:disabled),
.screen-primary-button:hover:not(:disabled) {
  transform: translateY(-1px);
  border-color: var(--c-green-dark);
  background: var(--c-green-dark);
  box-shadow: 0 6px 14px rgba(109, 40, 217, 0.24);
}

.payment-cancel-button {
  border-color: var(--c-danger);
  background: var(--c-danger);
  color: #fff;
}

.btn:active:not(:disabled),
.secondary-button:active:not(:disabled),
.btn-primary:active:not(:disabled),
.payment-primary-button:active:not(:disabled),
.payment-cancel-button:active:not(:disabled),
.screen-primary-button:active:not(:disabled) {
  transform: translateY(0) scale(0.98);
  box-shadow: none;
}

.btn:focus-visible,
.secondary-button:focus-visible,
.btn-primary:focus-visible,
.payment-primary-button:focus-visible,
.payment-cancel-button:focus-visible,
.screen-primary-button:focus-visible,
.payment-denominations button:focus-visible,
.source-button:focus-visible,
.usb-entry:focus-visible,
.document-button:focus-visible,
.pricing-page-card:focus-visible,
select:focus-visible,
input:focus-visible {
  outline: 3px solid var(--c-green-bright);
  outline-offset: 3px;
}

.btn:disabled,
.secondary-button:disabled,
.btn-primary:disabled,
.screen-primary-button:disabled { cursor: not-allowed; opacity: 0.5; }

.payment-primary-button:disabled {
  border-color: #a9b4c0;
  background: #c8d0d9;
  color: #5a6674;
  cursor: not-allowed;
  opacity: 0.8;
}

.btn.hidden, .secondary-button.hidden, .btn-primary.hidden, .payment-primary-button.hidden { display: none; }

.btn-block { width: 100%; }

.btn-icon {
  display: block;
  flex: 0 0 auto;
  width: 1.4em;
  height: 1.4em;
  pointer-events: none;
  filter: var(--icon-green);
}

.btn-icon-only {
  flex: 0 0 var(--control-h);
  width: var(--control-h);
  padding: 0;
}

.btn-icon-only svg {
  display: block;
  width: 1.4em;
  height: 1.4em;
  fill: none;
  stroke: currentColor;
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-width: 2.2;
}

/* ---------- 3. Fields ---------- */
.field { display: grid; gap: 6px; }

.field > span,
.pricing-options label {
  color: var(--c-ink-2);
  font-size: var(--font-size-secondary);
  font-weight: var(--font-weight-medium);
  line-height: var(--line-height-small);
}

select,
.field input,
.pricing-options input,
#usb-search {
  width: 100%;
  min-height: var(--field-h);
  padding: 0 14px;
  border: 1.5px solid #b8c5d3;
  border-radius: var(--r-sm);
  background: #fff;
  color: var(--c-ink);
  font-family: inherit;
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-regular);
}

select { padding-right: 10px; }

/* ---------- 4. Status banner (one look everywhere) ---------- */
.status-banner,
:is(.bluetooth-status, #bluetooth-status, #status-message, .usb-status, .scan-status, .pricing-status, .pricing-preview-status, .payment-status, .printing-status, .selection-status) {
  display: flex;
  align-items: center;
  gap: 12px;
  flex: 0 0 auto;
  min-height: calc(var(--field-h) - 4px);
  margin: 0;
  padding: 8px 16px;
  overflow-wrap: anywhere;
  border: 1px solid var(--c-line-soft);
  border-radius: var(--r-sm);
  background: var(--c-field);
  color: var(--c-muted);
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-regular);
  line-height: var(--line-height-body);
  text-align: left;
}

:is(.status-banner, #bluetooth-status, #status-message, .usb-status, .scan-status, .pricing-status, .pricing-preview-status, .payment-status, .printing-status, .selection-status)::before {
  content: "";
  flex: 0 0 0.62em;
  width: 0.62em;
  height: 0.62em;
  border-radius: 50%;
  background: #94a3b8;
}

:is(.status-banner, #bluetooth-status, #status-message, .usb-status, .scan-status, .pricing-status, .pricing-preview-status, .payment-status, .printing-status, .selection-status):empty { display: none; }

:is(.status-banner, #bluetooth-status, #status-message, .usb-status, .scan-status, .pricing-status, .pricing-preview-status, .payment-status, .printing-status, .selection-status).loading {
  border-color: var(--c-green-line);
  background: var(--c-green-soft);
  color: var(--c-green-dark);
}
:is(.status-banner, #bluetooth-status, #status-message, .usb-status, .scan-status, .pricing-status, .pricing-preview-status, .payment-status, .printing-status, .selection-status).loading::before {
  background: var(--c-green);
  animation: ks-pulse 1.4s ease-in-out infinite;
}

:is(.status-banner, #bluetooth-status, #status-message, .usb-status, .scan-status, .pricing-status, .pricing-preview-status, .payment-status, .printing-status, .selection-status):is(.success, .ready) {
  border-color: var(--c-ok-line);
  background: var(--c-ok-soft);
  color: var(--c-ok);
  font-weight: var(--font-weight-semibold);
}
:is(.status-banner, #bluetooth-status, #status-message, .usb-status, .scan-status, .pricing-status, .pricing-preview-status, .payment-status, .printing-status, .selection-status):is(.success, .ready)::before { background: var(--c-ok); }

:is(.status-banner, #bluetooth-status, #status-message, .usb-status, .scan-status, .pricing-status, .pricing-preview-status, .payment-status, .printing-status, .selection-status).error {
  border-color: var(--c-danger-line);
  background: var(--c-danger-soft);
  color: var(--c-danger);
  font-weight: var(--font-weight-semibold);
}
:is(.status-banner, #bluetooth-status, #status-message, .usb-status, .scan-status, .pricing-status, .pricing-preview-status, .payment-status, .printing-status, .selection-status).error::before { background: var(--c-danger); }

.usb-status.empty { border-style: dashed; background: #f8fafc; }

.progress {
  display: none;
  height: 8px;
  overflow: hidden;
  border-radius: 999px;
  background: var(--c-green-soft);
}
.progress > span {
  display: block;
  width: 40%;
  height: 100%;
  border-radius: inherit;
  background: var(--c-green);
  animation: ks-slide 1.3s ease-in-out infinite;
}
.printing-status.loading + .progress { display: block; }

/* ---------- 5. Screen card: header / body / footer ---------- */
.screen {
  display: flex;
  flex-direction: column;
  width: min(100%, var(--content-w));
  height: 100%;
  min-height: 0;
  max-height: 100%;
  margin: 0 auto;
  padding: 0;
  overflow: hidden;
  border: 1px solid var(--c-line);
  border-radius: var(--r-lg);
  background: var(--c-surface);
  box-shadow: var(--shadow-card);
  text-align: left;
}

.screen-header {
  display: flex;
  align-items: center;
  gap: 16px;
  flex: 0 0 auto;
  padding: var(--pad-y) var(--pad-x);
  border-bottom: 1px solid var(--c-line-soft);
  background: var(--c-band);
}

.screen-badge {
  display: grid;
  flex: 0 0 auto;
  width: clamp(44px, 7.2vh, 60px);
  height: clamp(44px, 7.2vh, 60px);
  place-items: center;
  border: 1px solid var(--c-green-line);
  border-radius: var(--r-md);
  background: var(--c-green-soft);
}

.screen-badge img,
.screen-badge svg {
  display: block;
  width: 52%;
  height: 52%;
}
.screen-badge img { filter: var(--icon-green); }
.screen-badge svg {
  fill: none;
  stroke: var(--c-green-dark);
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-width: 2;
}

.screen-heading { flex: 1 1 auto; min-width: 0; }

.screen-heading h2 {
  margin: 0;
  overflow-wrap: anywhere;
  font-size: var(--font-size-h2);
  line-height: var(--line-height-heading);
}

.screen-heading p {
  max-width: 64ch;
  margin: 2px 0 0;
  overflow-wrap: anywhere;
  color: var(--c-muted);
  font-size: var(--font-size-body);
  line-height: var(--line-height-small);
}

.screen-body {
  display: flex;
  flex: 1 1 auto;
  flex-direction: column;
  gap: var(--gap);
  min-height: 0;
  padding: var(--pad-y) var(--pad-x);
  overflow-x: hidden;
  overflow-y: auto;
}

.screen-footer {
  display: flex;
  align-items: center;
  gap: 16px;
  flex: 0 0 auto;
  padding: calc(var(--pad-y) * 0.7) var(--pad-x);
  border-top: 1px solid var(--c-line-soft);
  background: var(--c-band);
}

.screen-footer-actions {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-left: auto;
}

.panel {
  display: flex;
  flex-direction: column;
  min-width: 0;
  min-height: 0;
  padding: clamp(10px, 1.8vh, 18px);
  overflow: hidden;
  border: 1px solid var(--c-line);
  border-radius: var(--r-md);
  background: #fff;
}

.panel > h3 {
  flex: 0 0 auto;
  margin: 0 0 clamp(6px, 1.2vh, 12px);
  font-size: var(--font-size-h4);
}

.note {
  margin: 0;
  color: var(--c-muted);
  font-size: var(--font-size-secondary);
  line-height: var(--line-height-small);
}

/* ---------- 6. Source selection ---------- */
.selection-screen {
  display: grid;
  grid-template-rows: auto;
  align-content: center;
  gap: clamp(14px, 3vh, 34px);
  width: min(100%, var(--content-w));
  min-height: 0;
  height: 100%;
  margin: 0 auto;
  text-align: left;
}

.selection-heading { text-align: center; }
.selection-heading h1 { margin: 0; font-size: var(--font-size-h1); }
.selection-heading p {
  margin: 6px 0 0;
  color: var(--c-muted);
  font-size: var(--font-size-h5);
}

.source-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  align-items: stretch;
  gap: clamp(12px, 2.2vh, 24px);
  min-height: 0;
  height: clamp(250px, 46vh, 500px);
  width: 100%;
}

.source-button {
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: clamp(8px, 1.8vh, 18px);
  min-height: 0;
  padding: clamp(16px, 3vh, 32px) clamp(14px, 2vh, 24px) clamp(28px, 5vh, 52px);
  border: 1.5px solid var(--c-line);
  border-radius: var(--r-lg);
  background: #fff;
  box-shadow: var(--shadow-card);
  color: var(--c-ink);
  font-family: inherit;
  text-align: center;
  cursor: pointer;
  touch-action: manipulation;
  transition: transform 140ms ease, border-color 140ms ease, box-shadow 140ms ease, background-color 140ms ease;
}

.source-button:hover {
  transform: translateY(-3px);
  border-color: var(--c-green);
  box-shadow: 0 14px 30px rgba(109, 40, 217, 0.14);
}

.source-button:active {
  transform: translateY(0) scale(0.985);
  background: var(--c-green-soft);
  box-shadow: none;
}

.source-icon {
  display: grid;
  flex: 0 0 auto;
  width: clamp(72px, 15vh, 128px);
  height: clamp(72px, 15vh, 128px);
  place-items: center;
  border: 1px solid var(--c-green-line);
  border-radius: 28%;
  background: var(--c-green-soft);
}

.source-icon img {
  display: block;
  width: 56%;
  height: 56%;
  filter: var(--icon-green);
}

.source-title {
  font-size: var(--font-size-h3);
  font-weight: var(--font-weight-bold);
  line-height: var(--line-height-heading);
}

.source-description {
  max-width: 26ch;
  color: var(--c-muted);
  font-weight: var(--font-weight-regular);
  font-size: var(--font-size-body);
  line-height: var(--line-height-small);
}

.source-button::after {
  content: "";
  position: absolute;
  right: clamp(12px, 2vh, 20px);
  bottom: clamp(12px, 2vh, 20px);
  width: clamp(34px, 5vh, 46px);
  height: clamp(34px, 5vh, 46px);
  border-radius: 50%;
  background: var(--c-green) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M9 5l7 7-7 7'/%3E%3C/svg%3E") center / 56% no-repeat;
}

.selection-help {
  display: flex;
  align-items: center;
  gap: 14px;
  width: min(100%, 760px);
  margin: 0 auto;
  padding: clamp(8px, 1.4vh, 14px) clamp(14px, 2vh, 22px);
  border: 1px solid var(--c-line);
  border-radius: var(--r-md);
  background: #fff;
}

.selection-help-icon svg {
  display: block;
  width: clamp(26px, 3.6vh, 34px);
  height: clamp(26px, 3.6vh, 34px);
  fill: none;
  stroke: var(--c-green-dark);
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-width: 2;
}

.selection-help-copy {
  display: grid;
  gap: 2px;
  color: var(--c-muted);
  font-size: var(--font-size-secondary);
  line-height: var(--line-height-small);
}
.selection-help-copy strong { color: var(--c-ink); font-size: var(--font-size-body); }

.selection-status { justify-content: center; width: min(100%, 760px); margin: 0 auto; }

/* ---------- 7. Retrieval: Bluetooth, USB, Scan ---------- */
.step-list {
  display: grid;
  gap: clamp(8px, 1.4vh, 14px);
  margin: 0;
  padding: 0;
  list-style: none;
  counter-reset: step;
}
.step-list.two-up { grid-template-columns: repeat(2, minmax(0, 1fr)); }

.step-list > li {
  display: flex;
  align-items: flex-start;
  gap: 14px;
  min-width: 0;
  padding: clamp(10px, 1.8vh, 18px) clamp(12px, 1.8vh, 18px);
  border: 1px solid var(--c-line);
  border-radius: var(--r-md);
  background: #fff;
  color: var(--c-ink-2);
  font-size: var(--font-size-body);
  line-height: var(--line-height-small);
  counter-increment: step;
}

.step-list > li::before {
  content: counter(step);
  display: grid;
  flex: 0 0 auto;
  width: 1.9em;
  height: 1.9em;
  place-items: center;
  border-radius: 50%;
  background: var(--c-green);
  color: #fff;
  font-size: 0.88em;
  font-weight: var(--font-weight-semibold);
  line-height: 1;
}
.step-list strong { color: var(--c-ink); }

.bluetooth-panel {
  display: flex;
  flex-direction: column;
  gap: var(--gap);
  flex: 0 0 auto;
  margin: 0;
  padding: 0;
  border: 0;
  background: none;
}

#retrieval.has-documents .screen-body {
  display: grid;
  grid-template-columns: minmax(220px, 0.8fr) minmax(0, 1.2fr);
  grid-template-rows: minmax(0, 1fr) auto;
  align-items: stretch;
  overflow: hidden;
}

#retrieval.has-documents #bluetooth-panel {
  grid-column: 1;
  grid-row: 1;
  justify-content: center;
  min-height: 0;
}

#retrieval.has-documents #bluetooth-panel .step-list {
  display: none;
}

#retrieval.has-documents #document-list {
  grid-column: 2;
  grid-row: 1;
  grid-template-columns: minmax(0, 1fr);
  align-content: start;
  padding: 4px;
  overflow-x: hidden;
  overflow-y: auto;
}

#retrieval.has-documents #status-message {
  grid-column: 1 / -1;
  grid-row: 2;
}

.bluetooth-receiver-indicator {
  display: flex;
  flex: 0 0 auto;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  padding: 4px 12px;
  text-align: center;
}
.bluetooth-signal {
  position: relative;
  display: grid;
  width: clamp(180px, 26vh, 240px);
  aspect-ratio: 1;
  place-items: center;
  isolation: isolate;
}
.bluetooth-signal::before,
.bluetooth-signal::after {
  position: absolute;
  inset: 12%;
  border: 2px solid var(--c-green-bright);
  border-radius: 50%;
  content: "";
  opacity: 0;
  transform: scale(0.55);
}
.bluetooth-signal img {
  z-index: 1;
  display: block;
  width: clamp(132px, 19vh, 176px);
  height: clamp(132px, 19vh, 176px);
  filter: var(--icon-green);
}
.bluetooth-receiver-indicator:is([data-state="waiting"], [data-state="receiving"]) .bluetooth-signal::before {
  animation: bluetooth-wave 2.4s ease-out infinite;
}
.bluetooth-receiver-indicator:is([data-state="waiting"], [data-state="receiving"]) .bluetooth-signal::after {
  animation: bluetooth-wave 2.4s ease-out 1.2s infinite;
}
.bluetooth-device-name {
  margin: 0;
  color: var(--c-ink);
  font-size: var(--font-size-h5);
  font-weight: var(--font-weight-semibold);
}
.bluetooth-receiver-message {
  margin: 0;
  color: var(--c-muted);
  font-size: var(--font-size-h5);
  font-weight: var(--font-weight-semibold);
}
.bluetooth-receiver-indicator[data-state="waiting"] .bluetooth-receiver-message,
.bluetooth-receiver-indicator[data-state="receiving"] .bluetooth-receiver-message,
.bluetooth-receiver-indicator[data-state="received"] .bluetooth-receiver-message {
  color: var(--c-green-dark);
}
.bluetooth-receiver-indicator[data-state="error"] .bluetooth-receiver-message {
  color: var(--c-danger);
}

.save-location code {
  padding: 3px 8px;
  border-radius: 8px;
  background: #eef2f6;
  color: var(--c-ink-2);
  font-size: 0.95em;
  overflow-wrap: anywhere;
}

.scan-layout {
  display: grid;
  grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr);
  align-items: center;
  gap: clamp(14px, 2.4vh, 28px);
  flex: 1 1 auto;
  min-height: 0;
}

.scan-guide {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  min-height: 0;
  margin: 0;
  padding: clamp(10px, 1.8vh, 18px);
  border: 1px solid var(--c-line);
  border-radius: var(--r-md);
  background: #fff;
}
.scan-guide svg { display: block; width: 100%; max-width: clamp(190px, 40vh, 380px); height: auto; }
.scan-guide figcaption { color: var(--c-muted); font-size: var(--font-size-secondary); text-align: center; }

.usb-toolbar { display: flex; align-items: center; gap: 12px; flex: 0 0 auto; }
.usb-toolbar:not(:has(> :not(.hidden))) { display: none; }

#usb-location {
  display: flex;
  align-items: center;
  flex: 1 1 auto;
  min-width: 0;
  min-height: var(--control-h);
  margin: 0;
  padding: 0 16px;
  overflow: hidden;
  border: 1px solid var(--c-line-soft);
  border-radius: var(--r-md);
  background: var(--c-field);
  color: var(--c-ink-2);
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-semibold);
  text-overflow: ellipsis;
  white-space: nowrap;
}

#usb-search-wrap { display: block; flex: 0 1 clamp(220px, 30vw, 380px); min-width: 0; margin: 0; }
#usb-search-wrap > span { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
#usb-search { min-height: var(--control-h); border-radius: var(--r-md); padding: 0 16px; }
#usb-search-wrap.hidden, #usb-location.hidden { display: none; }

/* file grid: Bluetooth files, USB drives, folders and files */
.document-list {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  align-content: start;
  gap: clamp(8px, 1.4vh, 14px);
  flex: 1 1 auto;
  min-height: 0;
  margin: 0;
  overflow: hidden;
}
.document-list:empty { display: none; }

.document-button,
.usb-entry {
  width: 100%;
  min-height: clamp(62px, 10vh, 92px);
  padding: 10px 14px;
  border: 1.5px solid var(--c-line);
  border-radius: var(--r-md);
  background: #fff;
  color: var(--c-ink);
  font-family: inherit;
  font-size: var(--font-size-h5);
  font-weight: var(--font-weight-semibold);
  line-height: 1.3;
  overflow-wrap: anywhere;
  text-align: left;
  cursor: pointer;
  touch-action: manipulation;
  transition: transform 140ms ease, border-color 140ms ease, background-color 140ms ease, box-shadow 140ms ease;
}

.usb-entry {
  display: grid;
  grid-template-columns: clamp(38px, 5.4vh, 50px) minmax(0, 1fr);
  align-items: center;
  gap: 12px;
}

.document-button:hover,
.usb-entry:hover {
  transform: translateY(-2px);
  border-color: #a78bfa;
  background: #faf7ff;
  box-shadow: 0 7px 16px rgba(109, 40, 217, 0.1);
}
.document-button:active,
.usb-entry:active { transform: translateY(0) scale(0.99); box-shadow: none; }
.usb-entry[hidden] { display: none; }
.usb-drive-entry { border-color: var(--c-green-line); background: #f5efff; }

.usb-entry-icon {
  display: grid;
  width: clamp(38px, 5.4vh, 50px);
  height: clamp(38px, 5.4vh, 50px);
  place-items: center;
  border-radius: var(--r-sm);
  background: var(--c-green-soft);
  color: var(--c-green);
  font-size: var(--font-size-h3);
  line-height: 1;
}
.usb-entry-text { display: grid; min-width: 0; gap: 3px; }
.usb-entry-title { overflow-wrap: anywhere; font-size: var(--font-size-h5); font-weight: var(--font-weight-semibold); }
.usb-entry-detail { overflow-wrap: anywhere; color: var(--c-muted); font-size: var(--font-size-secondary); font-weight: var(--font-weight-regular); }

.list-pagination { display: flex; align-items: center; gap: 12px; margin: 0; }
.list-pagination.hidden { display: none; }
.list-pagination span { min-width: 7.5em; color: var(--c-muted); font-size: var(--font-size-secondary); text-align: center; }

/* ---------- 8. Pricing ---------- */
.pricing-layout {
  display: grid;
  grid-template-columns: minmax(0, 0.8fr) minmax(0, 1.55fr) minmax(0, 1fr);
  gap: var(--gap);
  flex: 1 1 auto;
  min-height: 0;
}

.pricing-summary-layout {
  grid-template-columns: minmax(0, 3fr) minmax(270px, 1fr);
}

.pricing-controls {
  display: grid;
  grid-template-rows: minmax(0, 0.8fr) minmax(0, 1.2fr);
  gap: var(--gap);
  min-height: 0;
}

.pricing-options { gap: clamp(4px, 0.8vh, 8px); overflow-y: auto; }
.pricing-options label { display: grid; gap: 4px; margin-top: 0; }
@media (max-height: 1000px) { .pricing-options-note { display: none; } }
.pricing-options label.hidden { display: none; }
.pricing-options .note { margin-top: auto; }

.pricing-toolbar {
  display: flex;
  align-items: center;
  justify-content: center;
  flex: 0 0 auto;
  gap: 12px;
  margin-bottom: clamp(6px, 1.2vh, 12px);
}
.pricing-toolbar .btn,
.pricing-toolbar .secondary-button { min-height: var(--field-h); min-width: clamp(96px, 14vh, 140px); padding: 0 14px; }
.pricing-toolbar span { min-width: 7.5em; color: var(--c-muted); font-size: var(--font-size-secondary); text-align: center; }

.pricing-preview-stage,
.printing-preview-stage {
  display: flex;
  align-items: center;
  justify-content: center;
  flex: 1 1 auto;
  min-height: 0;
  padding: 8px;
  overflow: hidden;
  border: 1px solid var(--c-line);
  border-radius: var(--r-md);
  background: #e8edf3;
}

.pricing-preview-stage img,
.printing-preview-stage img {
  display: block;
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
  background: #fff;
  box-shadow: 0 3px 14px rgba(23, 32, 51, 0.18);
}
.pricing-preview-stage img { height: 100%; }
.pricing-preview-stage img.rotated { transform: rotate(90deg) scale(0.72); }
.grayscale-preview { filter: grayscale(1); }

.pricing-preview .pricing-preview-status { margin-bottom: 8px; min-height: 0; padding: 4px 12px; font-size: var(--font-size-secondary); }

.pricing-page-strip { display: block; flex: 0 0 auto; max-height: 14%; margin-top: 8px; overflow: auto; }

.pricing-page-card {
  display: grid;
  grid-template-columns: minmax(70px, 0.7fr) minmax(0, 1.3fr) minmax(0, 1.4fr) auto;
  align-items: center;
  gap: 4px 10px;
  width: 100%;
  min-height: 52px;
  padding: 8px 12px;
  border: 1.5px solid var(--c-line);
  border-radius: var(--r-sm);
  background: #fff;
  color: var(--c-ink);
  font-family: inherit;
  font-size: var(--font-size-secondary);
  text-align: left;
  cursor: pointer;
}
.pricing-page-card.current { border-color: var(--c-green); box-shadow: inset 0 0 0 1.5px var(--c-green); }
.pricing-page-card.excluded { background: #f1f5f9; color: #64748b; }
.pricing-page-card strong, .pricing-page-card span { overflow-wrap: anywhere; }
.pricing-page-card .pricing-page-detection,
.pricing-page-card .pricing-page-mode,
.pricing-page-card .pricing-page-price { color: var(--c-muted); font-size: var(--font-size-small); line-height: var(--line-height-small); }
.pricing-page-card .pricing-page-price { color: var(--c-ink); font-weight: var(--font-weight-semibold); }

.pricing-page-note {
  flex: 0 0 auto;
  margin: 8px 0 0;
  padding: 6px 12px;
  border-left: 4px solid var(--c-green);
  border-radius: 6px;
  background: var(--c-field);
  color: var(--c-ink-2);
  font-size: var(--font-size-small);
  line-height: var(--line-height-small);
}

.pricing-breakdown { gap: 0; overflow-y: auto; }
.pricing-breakdown dl { display: grid; flex: 0 0 auto; gap: 6px; margin: 0; }
.pricing-breakdown dl div,
.pricing-color-tiers div,
.pricing-cost-row {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
  font-size: var(--font-size-secondary);
  line-height: var(--line-height-small);
}
.pricing-breakdown dt { color: var(--c-muted); }
.pricing-breakdown dd { margin: 0; font-weight: var(--font-weight-semibold); text-align: right; }
.pricing-breakdown h4 { flex: 0 0 auto; margin: clamp(8px, 1.4vh, 14px) 0 6px; font-size: var(--font-size-h6); }
.pricing-color-tiers { display: grid; flex: 1 1 auto; align-content: start; gap: 4px; min-height: 0; overflow: auto; color: var(--c-muted); font-size: var(--font-size-secondary); }
.pricing-color-tiers:empty::after { content: "No colored pages selected"; color: #64748b; }
.pricing-cost-row { flex: 0 0 auto; margin-top: 8px; padding-top: 8px; border-top: 1px solid var(--c-line); }
.pricing-cost-row span { color: var(--c-muted); }
.pricing-cost-row strong { color: var(--c-ink); }

.pricing-grand-total {
  display: flex;
  flex: 0 0 auto;
  flex-direction: column;
  gap: 0;
}
.pricing-grand-total span { color: var(--c-muted); font-size: var(--font-size-secondary); font-weight: var(--font-weight-semibold); }
.pricing-grand-total strong { color: var(--c-green-dark); font-size: var(--font-size-h1); line-height: 1.1; }

/* ---------- 9. Payment ---------- */
.payment-layout {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.1fr);
  gap: var(--gap);
  flex: 1 1 auto;
  min-height: 0;
}

.payment-amounts { display: grid; grid-template-rows: repeat(3, minmax(0, 1fr)); gap: clamp(8px, 1.4vh, 14px); min-height: 0; }

.payment-amount-card {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  min-height: 0;
  padding: 0 clamp(14px, 2.2vh, 24px);
  border: 1px solid var(--c-line);
  border-radius: var(--r-md);
  background: var(--c-field);
}
.payment-amount-card span { color: var(--c-muted); font-size: var(--font-size-h6); }
.payment-amount-card strong { color: var(--c-ink); font-size: var(--font-size-h2); line-height: 1.1; }
.payment-remaining-card { border-color: var(--c-warn-line); background: var(--c-warn-soft); }
.payment-remaining-card strong { color: var(--c-warn); }
.payment-remaining-card.ready { border-color: var(--c-ok-line); background: var(--c-ok-soft); }
.payment-remaining-card.ready strong,
.payment-remaining-card.ready span { color: var(--c-ok); }

.payment-side { display: flex; flex-direction: column; gap: clamp(8px, 1.4vh, 14px); min-width: 0; min-height: 0; overflow-y: auto; }

.payment-cost-breakdown {
  display: grid;
  gap: 6px;
  flex: 0 0 auto;
  margin: 0;
  padding: clamp(10px, 1.6vh, 16px) clamp(12px, 2vh, 18px);
  border: 1px solid var(--c-line);
  border-radius: var(--r-md);
  background: #fff;
}
.payment-cost-breakdown div { display: flex; align-items: baseline; justify-content: space-between; gap: 12px; }
.payment-cost-breakdown dt { color: var(--c-muted); font-size: var(--font-size-secondary); }
.payment-cost-breakdown dd { margin: 0; color: var(--c-ink); font-size: var(--font-size-h5); font-weight: var(--font-weight-semibold); }
.payment-cost-breakdown div:last-child { padding-top: 6px; border-top: 1px solid var(--c-line); }
.payment-cost-breakdown div:last-child dd { color: var(--c-green-dark); font-size: var(--font-size-h4); font-weight: var(--font-weight-bold); }

.payment-no-change-warning,
.payment-overpayment-warning,
.payment-confirmation-warning {
  flex: 0 0 auto;
  margin: 0;
  padding: clamp(8px, 1.3vh, 12px) 14px;
  border: 1px solid;
  border-left-width: 5px;
  border-radius: var(--r-sm);
  font-size: var(--font-size-secondary);
  font-weight: var(--font-weight-medium);
  line-height: var(--line-height-small);
}
.payment-no-change-warning { border-color: var(--c-warn-line); background: var(--c-warn-soft); color: var(--c-warn); }
.payment-overpayment-warning { border-color: #d28a5e; background: #fff0e8; color: #7a2c0c; }
.payment-confirmation-warning { border-color: var(--c-danger-line); border-left-color: var(--c-danger); background: var(--c-danger-soft); color: #7b1717; }
.payment-overpayment-warning.hidden { display: none; }

.payment-eject-instructions { margin: 0; color: var(--c-muted); font-size: var(--font-size-small); line-height: var(--line-height-small); }

.screen-footer .payment-primary-button { width: auto; margin: 0; }

/* ---------- 10. Printing ---------- */
.printing-layout {
  display: grid;
  grid-template-columns: minmax(0, 1.6fr) minmax(240px, 1fr);
  gap: var(--gap);
  flex: 1 1 auto;
  min-height: 0;
}
.printing-preview { display: flex; flex-direction: column; gap: 8px; min-width: 0; min-height: 0; }
.printing-preview-toolbar { display: flex; align-items: center; justify-content: center; flex: 0 0 auto; gap: 12px; }
.printing-preview-toolbar .btn,
.printing-preview-toolbar .secondary-button { min-height: var(--field-h); min-width: clamp(96px, 14vh, 140px); padding: 0 14px; }
.printing-preview-toolbar span { min-width: 7.5em; color: var(--c-muted); font-size: var(--font-size-secondary); text-align: center; }
.printing-side { display: flex; flex-direction: column; gap: var(--gap); min-width: 0; min-height: 0; overflow-y: auto; }
.printing-payment-detail {
  margin: 0;
  padding: clamp(10px, 1.6vh, 16px) 16px;
  border: 1px solid var(--c-ok-line);
  border-radius: var(--r-md);
  background: var(--c-ok-soft);
  color: var(--c-ok);
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-semibold);
  line-height: var(--line-height-small);
}
.printing-payment-detail:empty { display: none; }
.printing-status { font-size: var(--font-size-h5); }
.printing-actions { display: flex; align-items: center; gap: 12px; margin-left: auto; }
.screen-footer .printing-actions .payment-primary-button { min-width: clamp(200px, 30vh, 320px); }

/* ---------- 11. Thank you ---------- */
.thank-you-screen { align-items: center; justify-content: center; gap: clamp(10px, 2vh, 20px); padding: var(--pad-y) var(--pad-x); text-align: center; }
.thank-you-mark { display: grid; width: clamp(80px, 16vh, 140px); height: clamp(80px, 16vh, 140px); place-items: center; border-radius: 50%; background: var(--c-green); }
.thank-you-mark svg { display: block; width: 52%; height: 52%; fill: none; stroke: #fff; stroke-linecap: round; stroke-linejoin: round; stroke-width: 3; }
.thank-you-screen h2 { margin: 0; font-size: var(--font-size-h1); }
.thank-you-screen p { max-width: 44ch; margin: 0; color: var(--c-muted); font-size: var(--font-size-h5); line-height: var(--line-height-small); }
.thank-you-screen .payment-primary-button { width: auto; margin-top: clamp(4px, 1vh, 12px); min-width: clamp(240px, 38vh, 380px); }

/* ---------- 12. Dialogs ---------- */
.payment-eject-dialog,
.inactivity-dialog,
.bluetooth-received-dialog {
  width: min(580px, calc(100vw - 32px));
  max-height: calc(100dvh - 32px);
  padding: 0;
  overflow: auto;
  border: 0;
  border-radius: var(--r-lg);
  background: #fff;
  color: var(--c-ink);
  box-shadow: var(--shadow-pop);
}
.payment-eject-dialog::backdrop,
.inactivity-dialog::backdrop,
.bluetooth-received-dialog::backdrop { background: rgba(15, 23, 42, 0.72); }

.printer-attention-dialog {
  width: min(640px, calc(100vw - 32px));
  max-height: calc(100dvh - 32px);
  padding: 0;
  overflow: auto;
  border: 0;
  border-radius: var(--r-lg);
  background: #fff;
  color: var(--c-ink);
  box-shadow: var(--shadow-pop);
}
.printer-attention-dialog::backdrop { background: rgba(15, 23, 42, 0.78); }
.printer-attention-content {
  display: flex;
  align-items: center;
  flex-direction: column;
  gap: clamp(12px, 2vh, 20px);
  padding: clamp(20px, 4vh, 36px);
  text-align: center;
}
.printer-attention-icon {
  display: grid;
  width: clamp(52px, 8vh, 72px);
  aspect-ratio: 1;
  flex: 0 0 auto;
  place-items: center;
  border-radius: 50%;
  background: var(--c-danger-soft);
  color: var(--c-danger);
}
.printer-attention-icon svg {
  width: 70%;
  height: 70%;
  fill: none;
  stroke: currentColor;
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-width: 3;
}
.printer-attention-content h2,
.printer-attention-content p { margin: 0; }
.printer-attention-content h2 {
  color: var(--c-danger);
  font-size: var(--font-size-h2);
}
.printer-attention-content p {
  max-width: 52ch;
  color: var(--c-ink);
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-semibold);
  line-height: var(--line-height-body);
  overflow-wrap: anywhere;
}
.printer-attention-content p:last-child {
  color: var(--c-muted);
  font-size: var(--font-size-secondary);
  font-weight: var(--font-weight-regular);
}

.payment-eject-content,
.inactivity-dialog-content,
.bluetooth-received-content { display: flex; flex-direction: column; gap: 14px; padding: clamp(20px, 3.4vh, 32px); }

.payment-eject-content h2,
.inactivity-dialog-content h2,
.bluetooth-received-content h2 { margin: 0; font-size: var(--font-size-h2); }
.payment-eject-content p,
.inactivity-dialog-content p,
.bluetooth-received-content p { margin: 0; color: var(--c-muted); font-size: var(--font-size-body); line-height: var(--line-height-body); }

.inactivity-dialog-content .inactivity-countdown { color: var(--c-danger); font-weight: var(--font-weight-semibold); }
.inactivity-countdown strong { font-size: 1.5em; }
.bluetooth-received-content .bluetooth-received-filename { color: var(--c-ink); font-weight: var(--font-weight-semibold); overflow-wrap: anywhere; }
.bluetooth-received-content #bluetooth-received-countdown { color: var(--c-green-dark); font-weight: var(--font-weight-semibold); }
.session-cleanup-status:empty { display: none; }
.session-cleanup-status { font-size: var(--font-size-secondary); }

.payment-eject-actions { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 6px; }
.payment-eject-actions button { flex: 1 1 200px; }
.inactivity-dialog-content button { margin-top: 6px; width: 100%; }

/* ---------- 13. Motion + small screens ---------- */
@keyframes ks-pulse { 0%, 100% { opacity: 1; transform: scale(1); } 50% { opacity: 0.35; transform: scale(0.8); } }
@keyframes ks-slide { 0% { transform: translateX(-100%); } 100% { transform: translateX(250%); } }
@keyframes bluetooth-wave { 0% { opacity: 0.55; transform: scale(0.55); } 100% { opacity: 0; transform: scale(1.45); } }
@keyframes standby-options-enter {
  from { opacity: 0.45; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@media (max-width: 1100px) {
  .kiosk-header { grid-template-columns: 1fr auto; }
  .kiosk-steps { display: none !important; }
}

@media (max-width: 860px) {
  .step-list.two-up { grid-template-columns: 1fr; }
  .scan-layout { grid-template-columns: 1fr; }
  .scan-guide { display: none; }
  .document-list { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}

@media (max-width: 760px) {
  #retrieval.has-documents .screen-body {
    grid-template-columns: minmax(0, 1fr);
    grid-template-rows: auto minmax(0, 1fr) auto;
  }
  #retrieval.has-documents #bluetooth-panel { grid-column: 1; grid-row: 1; }
  #retrieval.has-documents #document-list { grid-column: 1; grid-row: 2; }
  #retrieval.has-documents #status-message { grid-column: 1; grid-row: 3; }
  .pricing-summary-layout {
    grid-template-columns: minmax(0, 1fr);
    grid-template-rows: minmax(320px, 1fr) auto;
  }
  .pricing-controls { grid-template-rows: auto auto; }
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation: none !important; transition: none !important; }
}
````

## File: README.md
````markdown
# Self-Service Printer Kiosk

Kiosk architecture implemented with PySide6, Qt WebEngine, HTML/CSS/JavaScript, and a modular Python backend.

## Run

Create and activate a virtual environment from the project root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

If PowerShell reports that script execution is disabled, allow scripts for the
current session and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Then start the kiosk:

```powershell
python -m app.main
```

## USB files

The USB option detects Windows removable drives and lets users browse folders.
It lists PDF, Word (`.doc`, `.docx`), OpenDocument (`.odt`), rich-text (`.rtf`),
and plain-text (`.txt`) files. Selecting a PDF, DOC, or DOCX opens the pricing
summary with per-page color detection and print estimates. PDFs are analyzed
directly; DOC/DOCX documents are converted using a local LibreOffice or
Microsoft Word installation. Bluetooth-received documents open the same
summary when they arrive.

## Scan a document

The Scan option uses Windows Image Acquisition (WIA) to capture a page from the
connected scanner, then opens the same per-page pricing summary used for USB
and Bluetooth documents. The scanned PDF is temporary and is removed when the
summary is closed. The Epson L3250 is supported when its Windows scanner driver
is installed.

## Print a document

After payment is confirmed, select **Print Document** to send the priced pages
to the configured Windows printer (the Windows default printer when
`KIOSK_PRINTER_NAME` is unset). Page range, orientation, and grayscale choices
from the pricing summary are applied to the print job. Set
`KIOSK_PRINTER_ADAPTER=mock` for development without physical printing.
After a Bluetooth print is submitted and the print screen is finished, completed
files in the Bluetooth receive folder are removed. In-progress `.part` transfers
are left untouched.

## Test

```powershell
pytest
```

Cash payment uses the ESP32 coin selector by default. The kiosk opens and monitors the serial reader automatically; no separate coin-reader script or MicroPython installation is needed on Windows. Configure `KIOSK_COIN_READER_PORT` and `KIOSK_COIN_READER_BAUDRATE` for the connected device. If the configured port is not present, the kiosk attempts to identify supported USB serial adapters and reconnects after disconnects. Automated tests use the mock payment adapter.
Document analysis and pricing use the demo's PDF analysis approach.
````

## File: app/ui/templates/index.html
````html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="stylesheet" href="../assets/css/base.css?v=ui-v1">
  <link rel="stylesheet" href="../assets/css/kiosk-ui.css?v=ui-v11">
  <title>Printer Kiosk</title>
</head>
<body>
  <main class="kiosk-shell" id="app" aria-live="polite">
    <header class="kiosk-header">
      <div class="kiosk-brand" aria-label="Printer Kiosk">
        <span class="kiosk-brand-mark" aria-hidden="true">
          <svg viewBox="0 0 48 48" focusable="false">
            <path d="M15 5h18v10H15zM11 15h26a4 4 0 0 1 4 4v13h-8v10H15V32H7V19a4 4 0 0 1 4-4zM16 28h16v10H16zM34 20h3" />
          </svg>
        </span>
        <span class="kiosk-brand-name"><strong>Printify</strong> Kiosk</span>
      </div>
      <ol class="kiosk-steps" aria-label="Printing steps">
        <li data-n="1">Source</li>
        <li data-n="2">Document</li>
        <li data-n="3">Review</li>
        <li data-n="4">Payment</li>
        <li data-n="5">Print</li>
      </ol>
      <span
        class="kiosk-header-label payment-system-indicator"
        id="payment-system-status"
        data-state="checking"
        role="status"
        aria-live="polite"
      >
        <span class="payment-system-indicator-dot" aria-hidden="true"></span>
        <span id="payment-system-status-label">Initializing payment system...</span>
      </span>
    </header>

    <div class="standby-screen hidden" id="standby-screen" aria-hidden="true">
      <div class="standby-content">
        <span class="standby-logo-mark" aria-hidden="true">
          <svg viewBox="0 0 48 48" focusable="false">
            <path d="M15 5h18v10H15zM11 15h26a4 4 0 0 1 4 4v13h-8v10H15V32H7V19a4 4 0 0 1 4-4zM16 28h16v10H16zM34 20h3" />
          </svg>
        </span>
        <h1>Printify Kiosk</h1>
        <p>Your self-service printing kiosk!</p>
        <span class="standby-wake-hint">Touch anywhere to begin</span>
      </div>
    </div>

    <!-- ============ 1. CHOOSE A SOURCE ============ -->
    <section class="selection-screen" id="selection" aria-labelledby="selection-title">
      <div class="selection-heading">
        <h1 id="selection-title">Print documents</h1>
        <p>Choose where your document is coming from.</p>
      </div>
      <div class="source-grid" aria-label="Choose a document source">
        <button class="source-button" data-source="usb" type="button">
          <span class="source-icon" aria-hidden="true">
            <img src="../assets/icons/usb-svgrepo-com.svg" alt="">
          </span>
          <span class="source-title">USB drive</span>
          <span class="source-description">Print PDF, DOC, or DOCX files from your USB flash drive.</span>
        </button>
        <button class="source-button" data-source="bluetooth" type="button">
          <span class="source-icon" aria-hidden="true">
            <img src="../assets/icons/bluetooth-svgrepo-com.svg" alt="">
          </span>
          <span class="source-title">Bluetooth</span>
          <span class="source-description">Send PDF, DOC, or DOCX files from your phone or laptop.</span>
        </button>
        <button class="source-button" data-source="scan" type="button">
          <span class="source-icon" aria-hidden="true">
            <img src="../assets/icons/printer-svgrepo-com.svg" alt="">
          </span>
          <span class="source-title">Scan</span>
          <span class="source-description">Place a page on the printer scanner.</span>
        </button>
      </div>
      <aside class="selection-help">
        <span class="selection-help-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" focusable="false">
            <path d="M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18Z" />
            <path d="M9.6 9a2.5 2.5 0 1 1 4.5 1.5c-1.1 1.1-2.1 1.4-2.1 3M12 17h.01" />
          </svg>
        </span>
        <span class="selection-help-copy">
          <strong>Need assistance?</strong>
          <span>Ask a kiosk attendant if you need help with a file or the scanner.</span>
        </span>
      </aside>
      <p class="selection-status hidden" id="selection-status" role="status" aria-live="polite"></p>
    </section>

    <!-- ============ 2a. BLUETOOTH ============ -->
    <section class="screen retrieval-screen hidden" id="retrieval">
      <header class="screen-header">
        <span class="screen-badge" aria-hidden="true"><img src="../assets/icons/bluetooth-svgrepo-com.svg" alt=""></span>
        <div class="screen-heading">
          <h2 id="retrieval-title">Bluetooth</h2>
          <p>Send PDF, DOC, or DOCX files from your phone or laptop.</p>
        </div>
        <button class="btn secondary-button" id="back-button" type="button" aria-label="Back to home">
          <img class="btn-icon" src="../assets/icons/home-svgrepo-com.svg" width="24" height="24" alt="">
          <span>Home</span>
        </button>
      </header>

      <div class="screen-body">
        <section class="bluetooth-panel hidden" id="bluetooth-panel" aria-label="How to send documents over Bluetooth">
          <ol class="step-list two-up" id="bluetooth-heading">
            <li><span>Turn on Bluetooth on your phone or computer.</span></li>
            <li><span><strong>Android:</strong> open the document, then tap <strong>Share &gt; Bluetooth</strong>. <strong>Windows:</strong> right-click the document, then choose <strong>Send to &gt; Bluetooth device</strong>.</span></li>
            <li><span>Select this kiosk and approve the transfer. The first time, Windows may ask you to confirm pairing.</span></li>
            <li><span>Keep this screen open. Your file appears here when the transfer finishes.</span></li>
          </ol>
          <div class="bluetooth-receiver-indicator" id="bluetooth-receiver-indicator" data-state="starting">
            <div class="bluetooth-signal" aria-hidden="true">
              <img src="../assets/icons/bluetooth-svgrepo-com.svg" alt="">
            </div>
            <p class="bluetooth-device-name">Send your files to the Bluetooth device named <strong>PRINTIFY</strong>.</p>
            <p class="bluetooth-receiver-message" id="bluetooth-receiver-message" role="status" aria-live="polite">
              Starting the Bluetooth receiver...
            </p>
          </div>
        </section>

        <div id="document-list" class="document-list"></div>
        <p id="status-message" class="status-banner status-message hidden" role="status" aria-live="polite"></p>
      </div>

      <footer class="screen-footer">
        <nav class="list-pagination hidden" id="bluetooth-pagination" aria-label="Bluetooth document pages">
          <button class="btn secondary-button" id="bluetooth-page-previous" type="button">Previous</button>
          <span id="bluetooth-page-indicator" aria-live="polite">Page 1 of 1</span>
          <button class="btn secondary-button" id="bluetooth-page-next" type="button">Next</button>
        </nav>
        <div class="screen-footer-actions">
          <button class="btn secondary-button hidden" id="retry-bluetooth-receiver" type="button">Retry Bluetooth</button>
        </div>
      </footer>
    </section>

    <!-- ============ 2b. SCAN ============ -->
    <section class="screen retrieval-screen scan-screen hidden" id="scan-retrieval">
      <header class="screen-header">
        <span class="screen-badge" aria-hidden="true"><img src="../assets/icons/printer-svgrepo-com.svg" alt=""></span>
        <div class="screen-heading">
          <h2>Scan a document</h2>
          <p>Place one page on the scanner glass, then select Done.</p>
        </div>
        <button class="btn secondary-button" id="scan-back-button" type="button" aria-label="Back to home">
          <img class="btn-icon" src="../assets/icons/home-svgrepo-com.svg" width="24" height="24" alt="">
          <span>Home</span>
        </button>
      </header>

      <div class="screen-body">
        <p class="status-banner scan-status" id="scan-status" role="status" aria-live="polite"></p>
        <div class="scan-layout">
          <ol class="step-list">
            <li><span>Make sure the Epson L3250 is turned on and connected.</span></li>
            <li><span>Lift the lid. Place the page <strong>face down in landscape orientation</strong>, aligning its lower-right corner with the marked lower-right corner of the glass. Then close the lid.</span></li>
            <li><span>Select <strong>Done</strong> to scan the page and preview it.</span></li>
          </ol>
          <figure class="scan-guide">
            <svg viewBox="0 0 240 170" role="img" aria-label="Top view of the scanner glass. The page is in landscape orientation with its lower-right corner aligned to the marked lower-right corner.">
              <rect x="4" y="4" width="232" height="162" rx="14" fill="#eef2f6" stroke="#cbd5e1" stroke-width="2"/>
              <rect x="22" y="22" width="196" height="126" rx="6" fill="#dbeafe" fill-opacity="0.55" stroke="#94a3b8" stroke-width="2"/>
              <rect x="68" y="48" width="150" height="100" rx="2" fill="#fff" stroke="#6d28d9" stroke-width="2.5" stroke-dasharray="6 4"/>
              <g stroke="#cbd5e1" stroke-width="3" stroke-linecap="round"><path d="M82 66h122M82 80h122M82 94h96M82 108h122M82 122h122M82 136h72"/></g>
              <path d="M218 118 L188 148 L218 148 Z" fill="#6d28d9"/>
              <text x="143" y="40" text-anchor="middle" font-size="11" fill="#536176" font-family="Inter, sans-serif">Scanner glass</text>
            </svg>
            <figcaption>Place the page in landscape with its lower-right corner against the marked corner.</figcaption>
          </figure>
        </div>
      </div>

      <footer class="screen-footer">
        <div class="screen-footer-actions">
          <button class="btn btn-primary screen-primary-button" id="scan-done-button" type="button">Done</button>
        </div>
      </footer>
    </section>

    <!-- ============ 2c. USB ============ -->
    <section class="screen retrieval-screen usb-screen hidden" id="usb-retrieval">
      <header class="screen-header">
        <span class="screen-badge" aria-hidden="true"><img src="../assets/icons/usb-svgrepo-com.svg" alt=""></span>
        <div class="screen-heading">
          <h2 id="usb-retrieval-title">Browse USB files</h2>
          <p id="usb-description">Choose a drive to browse folders. PDF, DOC, and DOCX files can be printed.</p>
        </div>
        <button class="btn secondary-button" id="usb-back-button" type="button" aria-label="Back to home">
          <img class="btn-icon" src="../assets/icons/home-svgrepo-com.svg" width="24" height="24" alt="">
          <span>Home</span>
        </button>
      </header>

      <div class="screen-body">
        <div class="usb-toolbar">
          <button class="btn secondary-button btn-icon-only hidden" id="usb-up-button" type="button" aria-label="Up one folder" title="Up one folder">
            <svg aria-hidden="true" viewBox="0 0 24 24"><path d="M12 19V5M5 12l7-7 7 7" /></svg>
          </button>
          <p class="usb-location hidden" id="usb-location"></p>
          <label class="usb-search hidden" id="usb-search-wrap" for="usb-search">
            <span>Search this drive</span>
            <input id="usb-search" type="search" placeholder="Search this drive" autocomplete="off">
          </label>
        </div>
        <p class="status-banner usb-status" id="usb-status" role="status" aria-live="polite"></p>
        <div id="usb-document-list" class="document-list"></div>
      </div>

      <footer class="screen-footer">
        <nav class="list-pagination hidden" id="usb-pagination" aria-label="USB item pages">
          <button class="btn secondary-button" id="usb-page-previous" type="button">Previous</button>
          <span id="usb-page-indicator" aria-live="polite">Page 1 of 1</span>
          <button class="btn secondary-button" id="usb-page-next" type="button">Next</button>
        </nav>
        <div class="screen-footer-actions">
          <button class="btn secondary-button hidden" id="usb-refresh-button" type="button">Refresh drives</button>
        </div>
      </footer>
    </section>

    <!-- ============ 3. REVIEW AND PRICE ============ -->
    <section class="screen pricing-summary-screen hidden" id="pricing-summary" aria-labelledby="pricing-summary-title">
      <header class="screen-header">
        <span class="screen-badge" aria-hidden="true">
          <svg viewBox="0 0 24 24"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg>
        </span>
        <div class="screen-heading">
          <h2 id="pricing-summary-title">Review and price</h2>
          <p id="pricing-document-name">Preparing document...</p>
        </div>
        <button class="btn secondary-button" id="pricing-back-button" type="button">Back to files</button>
      </header>

      <div class="screen-body">
        <p class="status-banner pricing-status" id="pricing-status" role="status" aria-live="polite"></p>
        <div class="pricing-layout pricing-summary-layout">
          <section class="panel pricing-preview" aria-label="Document page preview">
            <div class="pricing-toolbar pricing-preview-toolbar">
              <button class="btn secondary-button" id="pricing-previous" type="button">Previous</button>
              <span id="pricing-page-indicator" aria-live="polite">Page 0 of 0</span>
              <button class="btn secondary-button" id="pricing-next" type="button">Next</button>
            </div>
            <p class="pricing-preview-status" id="pricing-preview-status" role="status" aria-live="polite"></p>
            <div class="pricing-preview-stage" id="pricing-preview-stage">
              <img class="hidden" id="pricing-preview-image" alt="">
            </div>
            <div class="pricing-page-strip" id="pricing-page-strip" aria-label="Page detection and price details"></div>
            <p class="pricing-page-note" id="pricing-page-note">
              Black-only or grayscale pages cost ₱2.00. Color pages are priced from ₱3.00 to ₱7.00 based on detected color coverage.
            </p>
          </section>

          <div class="pricing-controls">
            <section class="panel pricing-options" aria-labelledby="pricing-options-title">
              <h3 id="pricing-options-title">Print options</h3>
              <label for="pricing-page-mode">Pages</label>
              <select id="pricing-page-mode">
                <option value="all">All pages</option>
                <option value="custom">Custom range</option>
                <option value="current">Current page only</option>
              </select>
              <label class="hidden" id="pricing-page-range-wrap" for="pricing-page-range">
                Page range
                <input id="pricing-page-range" type="text" inputmode="text" placeholder="1-3, 5" autocomplete="off">
              </label>
              <label for="pricing-orientation">Layout</label>
              <select id="pricing-orientation">
                <option value="portrait">Portrait</option>
                <option value="landscape">Landscape</option>
              </select>
              <label for="pricing-color-mode">Color mode</label>
              <select id="pricing-color-mode">
                <option value="color">Color (detected coverage)</option>
                <option value="grayscale">Grayscale (₱2 per page)</option>
              </select>
              <p class="note pricing-options-note">
                Color prices use each page's detected coverage. Grayscale applies the black-only rate to selected pages.
              </p>
            </section>

            <aside class="panel pricing-breakdown" aria-labelledby="pricing-breakdown-title">
              <h3 id="pricing-breakdown-title">Estimate</h3>
              <dl>
                <div><dt>Active pages</dt><dd id="pricing-active-page-count">0</dd></div>
                <div><dt>Black-only / grayscale</dt><dd id="pricing-black-page-count">0 pages</dd></div>
                <div><dt>Colored</dt><dd id="pricing-color-page-count">0 pages</dd></div>
                <div><dt>Black-only subtotal</dt><dd id="pricing-black-subtotal">₱0.00</dd></div>
                <div><dt>Color subtotal</dt><dd id="pricing-color-subtotal">₱0.00</dd></div>
              </dl>
              <h4>Color price tiers</h4>
              <div class="pricing-color-tiers" id="pricing-color-tiers"></div>
              <div class="pricing-cost-row">
                <span>Original printing cost</span>
                <strong id="pricing-original-total">₱0.00</strong>
              </div>
              <div class="pricing-cost-row">
                <span>Rounding adjustment</span>
                <strong id="pricing-rounding-adjustment">₱0.00</strong>
              </div>
            </aside>
          </div>
        </div>
      </div>

      <footer class="screen-footer">
        <div class="pricing-grand-total">
          <span>Final payable amount</span>
          <strong id="pricing-grand-total">₱0.00</strong>
        </div>
        <div class="screen-footer-actions">
          <button class="btn btn-primary payment-primary-button" id="pricing-continue-payment" type="button" disabled>
            Continue to payment
          </button>
        </div>
      </footer>
    </section>

    <!-- ============ 4. PAYMENT ============ -->
    <section class="screen payment-screen hidden" id="payment-screen" aria-labelledby="payment-title">
      <header class="screen-header payment-header">
        <span class="screen-badge" aria-hidden="true">
          <svg viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M6.5 9.5v.01M17.5 14.5v.01"/></svg>
        </span>
        <div class="screen-heading">
          <h2 id="payment-title">Insert coins</h2>
          <p>Insert the exact amount into the physical coin selector. This machine does not give change.</p>
        </div>
      </header>

      <div class="screen-body">
        <p class="status-banner payment-status" id="payment-status" role="status" aria-live="polite">
          Insert the required amount to continue.
        </p>
        <div class="payment-layout">
          <div class="payment-amounts">
            <div class="payment-amount-card">
              <span>Required amount</span>
              <strong id="payment-required-amount">₱0.00</strong>
            </div>
            <div class="payment-amount-card">
              <span>Amount inserted</span>
              <strong id="payment-inserted-amount">₱0.00</strong>
            </div>
            <div class="payment-amount-card payment-remaining-card" id="payment-remaining-card">
              <span id="payment-remaining-label">Remaining</span>
              <strong id="payment-remaining-amount">₱0.00</strong>
            </div>
          </div>

          <div class="payment-side">
            <dl class="payment-cost-breakdown" aria-label="Payment cost breakdown">
              <div><dt>Original printing cost</dt><dd id="payment-original-printing-cost">₱0.00</dd></div>
              <div><dt>Rounding adjustment</dt><dd id="payment-rounding-adjustment">₱0.00</dd></div>
              <div><dt>Final payable amount</dt><dd id="payment-final-payable">₱0.00</dd></div>
            </dl>
            <p class="payment-no-change-warning">
              Insert the exact amount only — this machine does not give change.
            </p>
            <p class="payment-no-change-warning hidden" id="payment-nonrefundable-warning">
              Accepted coins cannot be refunded if you cancel or the session times out.
            </p>
            <p class="payment-overpayment-warning hidden" id="payment-overpayment-warning">
              Extra funds are non-refundable after confirmation.
            </p>
            <p class="payment-confirmation-warning">
              Once you select <strong>Confirm &amp; Print</strong>, payment is final and money cannot be returned.
            </p>
          </div>
        </div>
      </div>

      <footer class="screen-footer">
        <p class="payment-eject-instructions">
          Press the physical Eject trigger to cancel.
        </p>
        <div class="screen-footer-actions">
          <button class="btn btn-primary payment-primary-button" id="payment-confirm-button" type="button" disabled>
            Confirm &amp; Print
          </button>
        </div>
      </footer>
    </section>

    <!-- ============ 5. PRINT ============ -->
    <section class="screen printing-screen hidden" id="printing-screen" aria-labelledby="printing-title">
      <header class="screen-header printing-header">
        <span class="screen-badge" aria-hidden="true"><img src="../assets/icons/printer-svgrepo-com.svg" alt=""></span>
        <div class="screen-heading">
          <h2 id="printing-title">Payment confirmed</h2>
          <p id="printing-document-name"></p>
        </div>
      </header>

      <div class="screen-body">
        <div class="printing-layout">
          <div class="printing-preview">
            <div class="printing-preview-stage">
              <img class="hidden" id="printing-preview-image" alt="">
            </div>
            <div class="printing-preview-toolbar">
              <button class="btn secondary-button" id="printing-previous-button" type="button">Previous</button>
              <span id="printing-page-indicator" aria-live="polite">Page 0 of 0</span>
              <button class="btn secondary-button" id="printing-next-button" type="button">Next</button>
            </div>
          </div>
          <div class="printing-side">
            <p class="printing-payment-detail" id="printing-payment-detail"></p>
            <p class="status-banner printing-status" id="printing-status" role="status" aria-live="polite"></p>
            <div class="progress" aria-hidden="true"><span></span></div>
          </div>
        </div>
      </div>

      <footer class="screen-footer">
        <div class="printing-actions">
          <button class="btn btn-primary payment-primary-button" id="printing-start-button" type="button">Print document</button>
          <button class="btn btn-primary payment-primary-button hidden" id="printing-finish-button" type="button">Finish</button>
        </div>
      </footer>
    </section>

    <!-- ============ 6. DONE ============ -->
    <section class="screen thank-you-screen hidden" id="thank-you-screen" aria-labelledby="thank-you-title">
      <span class="thank-you-mark" aria-hidden="true">
        <svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>
      </span>
      <h2 id="thank-you-title">Thank you!</h2>
      <p>Your print job is complete. Please collect your document from the tray. You’ll return to the home screen in 5 seconds.</p>
      <button class="btn btn-primary payment-primary-button" id="thank-you-another-button" type="button">
        Print another document
      </button>
    </section>

    <!-- ============ DIALOGS ============ -->
    <dialog
      class="bluetooth-received-dialog"
      id="bluetooth-received-dialog"
      aria-labelledby="bluetooth-received-title"
    >
      <div class="bluetooth-received-content">
        <h2 id="bluetooth-received-title">Bluetooth file received</h2>
        <p class="bluetooth-received-filename" id="bluetooth-received-filename"></p>
        <p id="bluetooth-received-countdown" role="status" aria-live="polite"></p>
      </div>
    </dialog>
    <dialog
      class="bluetooth-received-dialog"
      id="bluetooth-rejected-dialog"
      aria-labelledby="bluetooth-rejected-title"
    >
      <div class="bluetooth-received-content">
        <h2 id="bluetooth-rejected-title">Unsupported file type</h2>
        <p>This kiosk accepts PDF, DOC, and DOCX files over Bluetooth.</p>
        <p id="bluetooth-rejected-countdown" role="status" aria-live="polite"></p>
      </div>
    </dialog>
    <dialog class="payment-eject-dialog" id="payment-eject-dialog" aria-labelledby="payment-eject-title">
      <div class="payment-eject-content">
        <h2 id="payment-eject-title">Payment returned</h2>
        <p id="payment-eject-message"></p>
        <div class="payment-eject-actions">
          <button class="btn secondary-button" id="payment-retry-button" type="button">Retry payment</button>
          <button class="payment-cancel-button" id="payment-cancel-button" type="button">Cancel transaction</button>
        </div>
      </div>
    </dialog>
    <dialog class="inactivity-dialog" id="inactivity-dialog" aria-labelledby="inactivity-title">
      <div class="inactivity-dialog-content">
        <h2 id="inactivity-title">Are you still there?</h2>
        <p id="inactivity-message">Your session will return to the home screen in 5 seconds.</p>
        <p class="inactivity-countdown" id="inactivity-countdown" aria-live="assertive">
          Returning in <strong>5</strong> seconds.
        </p>
        <button class="btn btn-primary payment-primary-button" id="inactivity-continue-button" type="button">
          Continue using kiosk
        </button>
      </div>
    </dialog>
    <dialog
      class="inactivity-dialog"
      id="session-cleanup-dialog"
      aria-labelledby="session-cleanup-title"
    >
      <div class="inactivity-dialog-content">
        <h2 id="session-cleanup-title">Remove your USB drive</h2>
        <p id="session-cleanup-instructions">
          Please unplug all USB drives from the kiosk. This screen will remain until
          the drives are removed.
        </p>
        <p
          class="session-cleanup-status"
          id="session-cleanup-status"
          role="status"
          aria-live="polite"
        ></p>
      </div>
    </dialog>
    <dialog
      class="printer-attention-dialog"
      id="printer-attention-dialog"
      aria-labelledby="printer-attention-title"
      aria-describedby="printer-attention-message printer-attention-instructions"
      aria-modal="true"
    >
      <div class="printer-attention-content">
        <span class="printer-attention-icon" aria-hidden="true">
          <svg viewBox="0 0 48 48" focusable="false">
            <path d="M24 5 3.8 40h40.4L24 5Z" />
            <path d="M24 17v11m0 6h.01" />
          </svg>
        </span>
        <h2 id="printer-attention-title">Printer Attention Required</h2>
        <p id="printer-attention-message" role="alert" aria-live="assertive"></p>
        <p id="printer-attention-instructions">
          Please do not try to print again or troubleshoot the printer yourself.
          Contact the kiosk attendant for assistance.
        </p>
      </div>
    </dialog>
  </main>
  <script src="../assets/js/common.js"></script>
  <script src="qrc:///qtwebchannel/qwebchannel.js"></script>
  <script src="../assets/js/webchannel.js"></script>
  <script src="../../modules/pricing/ui/summary.js"></script>
  <script src="../../modules/retrieval/bluetooth/ui/bluetooth.js?v=ui-v6"></script>
  <script src="../../modules/retrieval/scan/ui/scan.js"></script>
  <script src="../../modules/retrieval/usb/ui/usb.js"></script>
  <script src="../../modules/payment/ui/payment.js"></script>
  <script src="../../modules/printing/ui/printing.js"></script>
  <script src="../assets/js/router.js"></script>
  <script src="../assets/js/inactivity.js?v=standby-v3"></script>
  <script src="../assets/js/session-cleanup.js"></script>
</body>
</html>
````

## File: app/ui/web_bridge.py
````python
import json
import logging
import uuid
from datetime import datetime
from decimal import Decimal
from pathlib import Path

from PySide6.QtCore import QObject, QThread, QTimer, Signal, Slot
from PySide6.QtWebChannel import QWebChannel

from app.config.settings import KioskSettings
from app.core.errors.exceptions import HardwareError, PrinterIssueError
from app.core.state_machine.states import KioskState
from app.core.transaction.manager import TransactionManager
from app.core.transaction.models import Transaction
from app.document_processing.models import PageAnalysis
from app.document_processing.pdf.analyzer import PDFAnalysisError
from app.hardware.scanner.windows import WindowsWIAScanner
from app.modules.payment.controller import PaymentController
from app.modules.payment.hardware.esp32_coin import (
    PAYMENT_UNAVAILABLE_MESSAGE,
    Esp32CoinPaymentHardware,
)
from app.modules.payment.hardware.factory import create_payment_hardware
from app.modules.payment.models import PaymentEvent, PaymentEventType
from app.modules.payment.service import PaymentService
from app.modules.pricing.controller import PricingController
from app.modules.pricing.summary import PricingSummary, parse_page_range
from app.modules.printing.controller import PrintingController
from app.modules.printing.hardware.factory import create_printer_hardware
from app.modules.printing.models import PrintOptions
from app.modules.printing.service import PrintingService
from app.modules.retrieval.bluetooth.service import (
    BLUETOOTH_ASSISTANCE_STATUS,
    BluetoothRetrievalService,
)
from app.modules.retrieval.scan.service import ScannedDocument, ScanRetrievalService
from app.modules.retrieval.usb.preview import PDFPreviewSession, USBDocumentPreviewService
from app.modules.retrieval.usb.service import USBRetrievalService
from app.modules.selection.controller import SelectionController
from app.services.idle_monitor import IdleMonitor
from app.storage.audit_storage import append_audit_event
from app.storage.transaction_csv import TransactionCsvLogger

logger = logging.getLogger(__name__)

_PRINTER_ISSUE_MESSAGES = {
    "paper_out": "The printer is out of paper. Please contact the kiosk attendant.",
    "paper_jam": "A paper jam has been detected. Please contact the kiosk attendant.",
    "offline": "The printer is currently unavailable. Please contact the kiosk attendant.",
    "cover_open": "The printer cover is open. Please contact the kiosk attendant.",
    "toner_low": "The printer's ink or toner is low. Please contact the kiosk attendant.",
    "toner_out": "The printer requires ink or toner. Please contact the kiosk attendant.",
    "not_responding": "The printer is not responding. Please contact the kiosk attendant.",
    "print_failed": (
        "We encountered a problem while printing your document. "
        "Please contact the kiosk attendant."
    ),
    "general": "The printer requires attention. Please contact the kiosk attendant.",
}


class ScanWorker(QThread):
    completed = Signal(object)
    failed = Signal(str)

    def __init__(self, service: ScanRetrievalService) -> None:
        super().__init__()
        self.service = service

    def run(self) -> None:
        try:
            self.completed.emit(self.service.scan_document())
        except HardwareError as error:
            self.failed.emit(str(error))
        except Exception:
            logger.exception("Unexpected scanner failure")
            self.failed.emit("The scanner encountered an unexpected error. Check the kiosk log.")


class KioskBridge(QObject):
    scanCompleted = Signal(str)
    paymentTimedOut = Signal(str)
    paymentConnectionChanged = Signal(str)

    def __init__(self, settings: KioskSettings) -> None:
        super().__init__()
        self.settings = settings
        self.transaction_csv_logger = TransactionCsvLogger(
            settings.transactions_directory / "transactions.csv"
        )
        self.channel = QWebChannel(self)
        self.transactions = TransactionManager()
        self.selection = SelectionController(self.transactions)
        self.usb = USBRetrievalService()
        self.scan = ScanRetrievalService(WindowsWIAScanner())
        self.document_preview = USBDocumentPreviewService(self.usb, settings.max_document_bytes)
        self.bluetooth = BluetoothRetrievalService(settings)
        self.pricing = PricingController(settings, self.transactions)
        payment_hardware = create_payment_hardware(
            settings.payment_adapter,
            settings.coin_reader_port,
            settings.coin_reader_baudrate,
        )
        self._esp32_coin_reader = (
            payment_hardware
            if isinstance(payment_hardware, Esp32CoinPaymentHardware)
            else None
        )
        self.payment_service = PaymentService(payment_hardware)
        self.payment = PaymentController(self.transactions, self.payment_service)
        self.printing = PrintingController(
            self.transactions,
            PrintingService(
                create_printer_hardware(settings.printer_adapter, settings.printer_name)
            ),
        )
        self.payment_idle_monitor = IdleMonitor(settings.idle_timeout_seconds)
        self.payment_idle_monitor.idle.connect(self._on_payment_timeout)
        self._preview_session: PDFPreviewSession | None = None
        self._preview_token: str | None = None
        self._preview_source: str | None = None
        self._scan_worker: ScanWorker | None = None
        self._summary_pages: tuple[PageAnalysis, ...] = ()
        self._summary_source: str | None = None
        self._summary_document_path: Path | None = None
        self._selected_print_pages: tuple[int, ...] = ()
        self._print_orientation = "portrait"
        self._print_color_mode = "color"
        self._last_payment_connection: tuple[object, ...] | None = None
        self._payment_connection_timer: QTimer | None = None
        if self._esp32_coin_reader is not None:
            self._esp32_coin_reader.start_monitoring()
            self._payment_connection_timer = QTimer(self)
            self._payment_connection_timer.setInterval(250)
            self._payment_connection_timer.timeout.connect(
                self._monitor_payment_connection
            )
            self._payment_connection_timer.start()
            self._emit_payment_connection_status()
        self.channel.registerObject("kiosk", self)

    def attach_to(self, page: object) -> None:
        page.setWebChannel(self.channel)

    def stop(self) -> None:
        self.payment_idle_monitor.stop()
        if self._payment_connection_timer is not None:
            self._payment_connection_timer.stop()
        transaction = self.transactions.current
        if transaction is not None and transaction.state is KioskState.PAYMENT:
            try:
                self.payment.cancel()
            except (HardwareError, ValueError):
                logger.exception("Could not abort payment during application shutdown")
        if self._esp32_coin_reader is not None:
            self._esp32_coin_reader.stop_monitoring()
        self.bluetooth.stop()
        if self._scan_worker is not None and self._scan_worker.isRunning():
            self._scan_worker.wait(185000)
        self._close_document_preview()
        try:
            self._cleanup_bluetooth_received_files()
        except OSError:
            logger.exception("Could not clean up Bluetooth files during application shutdown")

    @Slot(result=str)
    def listUsbDrives(self) -> str:
        try:
            drives = [
                {"path": str(path), "name": self.usb.get_volume_label(path)}
                for path in self.usb.list_devices()
            ]
            return json.dumps({"drives": drives, "error": None})
        except OSError as error:
            return json.dumps({"drives": [], "error": str(error)})

    @Slot(str, result=str)
    def listUsbEntries(self, path_text: str) -> str:
        try:
            entries = [
                {
                    "name": entry.name,
                    "path": str(entry.path),
                    "is_directory": entry.is_directory,
                }
                for entry in self.usb.list_entries(Path(path_text))
            ]
            return json.dumps({"entries": entries, "error": None})
        except (OSError, ValueError) as error:
            return json.dumps({"entries": [], "error": str(error)})

    @Slot(str, result=str)
    def openDocumentPreview(self, path_text: str) -> str:
        self._close_document_preview()
        try:
            session = self.document_preview.open(Path(path_text))
        except (OSError, ValueError) as error:
            return json.dumps({"token": None, "page_count": 0, "error": str(error)})

        self._preview_session = session
        self._preview_token = uuid.uuid4().hex
        self._preview_source = "usb"
        return json.dumps(
            {
                "token": self._preview_token,
                "page_count": session.page_count,
                "error": None,
            }
        )

    @Slot(str, str, result=str)
    def openPricingSummary(self, path_text: str, source: str) -> str:
        self._close_document_preview()
        session: PDFPreviewSession | None = None
        transaction = None
        moved_to_processing = False
        try:
            if source == "usb":
                document_path = self.usb.validate_document(Path(path_text))
                session = self.document_preview.open(document_path)
            elif source == "bluetooth":
                document_path = self._validate_bluetooth_document(Path(path_text))
                session = PDFPreviewSession(document_path)
            else:
                raise ValueError("This document source cannot open a pricing summary.")

            if self.transactions.current is None:
                self.selection.select(source)
            transaction = self.transactions.require_active()
            if transaction.state is KioskState.RETRIEVAL:
                self.transactions.transition(KioskState.PRICE_PROCESSING)
                moved_to_processing = True
            elif transaction.state is not KioskState.PRICE_PROCESSING:
                raise ValueError("The transaction is not ready for pricing.")
            result = self.pricing.analyze(session.pdf_path, document_path=document_path)
            self._preview_session = session
            self._preview_token = uuid.uuid4().hex
            self._summary_pages = result.page_results
            self._summary_source = source
            self._summary_document_path = document_path
            self._set_default_print_options()
            summary = self.pricing.quote(
                self._summary_pages,
                {page.page_number for page in self._summary_pages},
                "color",
            )
            return self._serialize_pricing_summary(summary)
        except (OSError, ValueError, PDFAnalysisError) as error:
            if session is not None:
                session.close()
            if (
                moved_to_processing
                and transaction is not None
                and transaction.state is KioskState.PRICE_PROCESSING
            ):
                self.transactions.transition(KioskState.RETRIEVAL)
            return json.dumps({"error": str(error)})

    def _build_pricing_summary(
        self,
        session: PDFPreviewSession,
        source: str,
        document_path: Path,
    ) -> str:
        if self.transactions.current is None:
            self.selection.select(source)
        result = self.pricing.analyze(session.pdf_path, document_path=document_path)
        pages = result.page_results
        summary = self.pricing.quote(
            pages,
            {page.page_number for page in pages},
            "color",
        )

        self._preview_session = session
        self._preview_token = uuid.uuid4().hex
        self._preview_source = source
        self._summary_pages = pages
        self._summary_source = source
        self._summary_document_path = document_path
        self._set_default_print_options()
        return self._serialize_pricing_summary(summary)

    @Slot(str, str, str, int, str, str, result=str)
    def updatePricingSummaryOptions(
        self,
        token: str,
        page_mode: str,
        page_range: str,
        current_page: int,
        orientation: str,
        color_mode: str,
    ) -> str:
        if token != self._preview_token or not self._summary_pages:
            return json.dumps({"error": "This pricing summary is no longer active."})
        if orientation not in {"portrait", "landscape"}:
            return json.dumps({"error": "Choose Portrait or Landscape layout."})
        try:
            if page_mode == "all":
                selected_pages = {page.page_number for page in self._summary_pages}
            elif page_mode == "custom":
                selected_pages = parse_page_range(page_range, len(self._summary_pages))
            elif page_mode == "current":
                if not 1 <= current_page <= len(self._summary_pages):
                    raise ValueError("The current page is outside this document.")
                selected_pages = {current_page}
            else:
                raise ValueError("Choose All pages, Custom range, or Current page.")

            summary = self.pricing.quote(self._summary_pages, selected_pages, color_mode)
            self._selected_print_pages = tuple(sorted(selected_pages))
            self._print_orientation = orientation
            self._print_color_mode = color_mode
            return self._serialize_pricing_summary(
                summary,
                orientation=orientation,
                page_mode=page_mode,
            )
        except ValueError as error:
            return json.dumps({"error": str(error)})

    @Slot(str, result=str)
    def closePricingSummary(self, token: str) -> str:
        if token != self._preview_token or not self._summary_pages:
            return json.dumps(
                {"closed": False, "error": "This pricing summary is no longer active."}
            )
        self._close_document_preview()
        return json.dumps({"closed": True, "error": None})

    @Slot(str, int, result=str)
    def renderDocumentPreviewPage(self, token: str, page_index: int) -> str:
        if token != self._preview_token or self._preview_session is None:
            return json.dumps({"image": None, "error": "This preview is no longer active."})
        try:
            image = self._preview_session.render_page(page_index)
        except (IndexError, ValueError) as error:
            return json.dumps({"image": None, "error": str(error)})
        return json.dumps({"image": image, "error": None})

    @Slot(str, result=str)
    def closeDocumentPreview(self, token: str) -> str:
        if token != self._preview_token or self._preview_session is None:
            return json.dumps({"closed": False, "error": "This preview is no longer active."})
        self._close_document_preview()
        return json.dumps({"closed": True, "error": None})

    @Slot(result=str)
    def startPayment(self) -> str:
        transaction = self.transactions.current
        if transaction is None or transaction.state is not KioskState.PRICE_PROCESSING:
            return json.dumps({"error": "A document must be ready before payment."})
        try:
            self.printing.check_ready()
        except PrinterIssueError as error:
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    error.issue_code,
                    str(error),
                )
            )
        except (HardwareError, OSError, RuntimeError, ValueError) as error:
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    "not_responding",
                    str(error),
                )
            )
        try:
            event = self.payment.start()
            self.payment_idle_monitor.start()
            return self._payment_response(event=event)
        except (HardwareError, RuntimeError, ValueError) as error:
            status = self._payment_connection_payload()
            message = (
                PAYMENT_UNAVAILABLE_MESSAGE
                if not status["available"]
                else str(error)
            )
            return json.dumps(
                {
                    "error": message,
                    "payment_system_available": status["available"],
                    "payment_system_message": status["message"],
                }
            )

    @Slot(result=str)
    def paymentConnectionStatus(self) -> str:
        return json.dumps(self._payment_connection_payload())

    def _payment_connection_payload(self) -> dict[str, object]:
        if self._esp32_coin_reader is None:
            return {
                "available": True,
                "port": None,
                "message": "Payment system ready.",
            }
        return self._esp32_coin_reader.connection_status

    def _monitor_payment_connection(self) -> None:
        reader = self._esp32_coin_reader
        if reader is None:
            return
        reader.monitor_connection()
        self._emit_payment_connection_status()

    def _emit_payment_connection_status(self) -> None:
        status = self._payment_connection_payload()
        connection = (
            bool(status["available"]),
            status["port"],
            status.get("phase"),
            status["message"],
        )
        if connection != self._last_payment_connection:
            self._last_payment_connection = connection
            self.paymentConnectionChanged.emit(json.dumps(status))

    @Slot(result=bool)
    def resetPaymentIdleTimeout(self) -> bool:
        transaction = self.transactions.current
        if transaction is None or transaction.state is not KioskState.PAYMENT:
            return False
        self.payment_idle_monitor.reset()
        return True

    @Slot(result=str)
    def paymentState(self) -> str:
        transaction = self.transactions.current
        if transaction is None or transaction.state is not KioskState.PAYMENT:
            return json.dumps({"active": False, "events": []})
        try:
            events = self.payment.poll_events()
        except (HardwareError, RuntimeError, ValueError) as error:
            status = self._payment_connection_payload()
            message = (
                PAYMENT_UNAVAILABLE_MESSAGE
                if not status["available"]
                else str(error)
            )
            return json.dumps(
                {
                    "active": True,
                    "error": message,
                    "events": [],
                    "payment_system_available": status["available"],
                    "payment_system_message": status["message"],
                }
            )

        for event in events:
            if event.event_type is PaymentEventType.CASH_INSERTED:
                self.payment_idle_monitor.reset()
            elif event.event_type is PaymentEventType.EJECTED:
                if event.returned_amount > 0:
                    self.payment_idle_monitor.reset()
                else:
                    self._clear_payment_view()
                    return json.dumps(
                        {
                            "active": False,
                            "cancelled": True,
                            "events": [self._payment_event_payload(item) for item in events],
                            **self._post_session_cleanup_status(),
                        }
                    )

        transaction = self.transactions.current
        if transaction is None:
            return json.dumps(
                {
                    "active": False,
                    "cancelled": True,
                    "events": [self._payment_event_payload(item) for item in events],
                    **self._post_session_cleanup_status(),
                }
            )
        return self._payment_response(events=events)

    @Slot(result=str)
    def triggerPaymentEject(self) -> str:
        try:
            event = self.payment.eject()
        except (HardwareError, RuntimeError, ValueError) as error:
            return json.dumps({"error": str(error)})

        if event.returned_amount > 0:
            self.payment_idle_monitor.reset()
            return self._payment_response(event=event)

        self._clear_payment_view()
        return json.dumps(
            {
                "active": False,
                "cancelled": True,
                "event": self._payment_event_payload(event),
                **self._post_session_cleanup_status(),
            }
        )

    @Slot(result=str)
    def retryPayment(self) -> str:
        try:
            event = self.payment.start()
            self.payment_idle_monitor.start()
            return self._payment_response(event=event)
        except (HardwareError, RuntimeError, ValueError) as error:
            status = self._payment_connection_payload()
            message = (
                PAYMENT_UNAVAILABLE_MESSAGE
                if not status["available"]
                else str(error)
            )
            return json.dumps(
                {
                    "error": message,
                    "payment_system_available": status["available"],
                    "payment_system_message": status["message"],
                }
            )

    @Slot(result=str)
    def cancelPaymentTransaction(self) -> str:
        try:
            event = self.payment.cancel()
        except (HardwareError, RuntimeError, ValueError) as error:
            return json.dumps({"error": str(error)})
        self._clear_payment_view()
        return json.dumps(
            {
                "active": False,
                "cancelled": True,
                "event": self._payment_event_payload(event),
                **self._post_session_cleanup_status(),
            }
        )

    @Slot(result=str)
    def confirmPayment(self) -> str:
        try:
            event = self.payment.confirm()
        except (HardwareError, RuntimeError, ValueError) as error:
            return json.dumps({"error": str(error)})
        self.payment_idle_monitor.stop()
        return json.dumps(
            {
                "confirmed": True,
                "event": self._payment_event_payload(event),
                "preview_token": self._preview_token,
                "page_count": self._preview_session.page_count if self._preview_session else 0,
                "selected_pages": list(self._selected_print_pages),
                "color_mode": self._print_color_mode,
                "document_name": (
                    self._summary_document_path.name
                    if self._summary_document_path is not None
                    else "Document"
                ),
                "amount_due": f"{self.transactions.require_active().amount_due:.2f}",
                "amount_received": (
                    f"{self.transactions.require_active().amount_received:.2f}"
                ),
            }
        )

    @Slot(result=str)
    def printDocument(self) -> str:
        transaction = self.transactions.current
        if transaction is None or transaction.state is not KioskState.PRINTING:
            return json.dumps({"error": "Payment must be confirmed before printing."})
        if transaction.printer_issue_code:
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    transaction.printer_issue_code,
                )
            )
        if transaction.print_status != "not_started":
            if transaction.print_status == "submitted" and transaction.print_job_token:
                return json.dumps(
                    {
                        "status": "submitted",
                        "job_token": transaction.print_job_token,
                        "message": "The print job is already in progress.",
                        "completed": False,
                    }
                )
            return json.dumps(
                self._printer_attention_payload(transaction, "print_failed")
            )
        if transaction.document_path is None:
            return json.dumps({"error": "The transaction has no document to print."})
        try:
            status = self.printing.print_document(
                transaction.document_path,
                PrintOptions(
                    page_numbers=self._selected_print_pages,
                    orientation=self._print_orientation,
                    color_mode=self._print_color_mode,
                    job_token=str(transaction.session_id),
                ),
            )
        except PrinterIssueError as error:
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    error.issue_code,
                    str(error),
                )
            )
        except (HardwareError, OSError, RuntimeError, ValueError) as error:
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    "print_failed",
                    str(error),
                )
            )
        if status.status == "completed":
            transaction.print_status = "completed"
            self.transactions.transition(KioskState.COMPLETION)
            return json.dumps(
                {
                    "status": status.status,
                    "progress": status.progress,
                    "message": status.message,
                    "completed": True,
                }
            )
        if status.status == "submitted" and status.job_token:
            transaction.print_status = "submitted"
            transaction.print_job_token = status.job_token
            return json.dumps(
                {
                    "status": "submitted",
                    "progress": status.progress,
                    "message": status.message,
                    "job_token": status.job_token,
                    "completed": False,
                }
            )
        return json.dumps(
            self._printer_attention_payload(
                transaction,
                status.issue_code or "print_failed",
                status.message,
            )
        )

    @Slot(result=str)
    def printJobStatus(self) -> str:
        transaction = self.transactions.current
        if (
            transaction is None
            or transaction.state is not KioskState.PRINTING
            or transaction.print_status != "submitted"
            or transaction.print_job_token is None
        ):
            return json.dumps({"error": "There is no active print job to monitor."})
        try:
            status = self.printing.get_status(transaction.print_job_token)
        except PrinterIssueError as error:
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    error.issue_code,
                    str(error),
                )
            )
        except (HardwareError, OSError, RuntimeError, ValueError) as error:
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    "not_responding",
                    str(error),
                )
            )

        if status.status == "completed":
            transaction.print_status = "completed"
            self.transactions.transition(KioskState.COMPLETION)
            return json.dumps(
                {
                    "status": "completed",
                    "progress": 100,
                    "message": status.message,
                    "completed": True,
                }
            )
        if status.status == "attention_required":
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    status.issue_code or "general",
                    status.message,
                )
            )
        if status.status != "submitted":
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    status.issue_code or "print_failed",
                    status.message,
                )
            )
        return json.dumps(
            {
                "status": status.status,
                "progress": status.progress,
                "message": status.message,
                "completed": False,
            }
        )

    @staticmethod
    def _printer_attention_payload(
        transaction: Transaction,
        issue_code: str,
        detail: str = "",
    ) -> dict[str, object]:
        transaction.print_status = "attention_required"
        transaction.printer_issue_code = issue_code
        if not transaction.printer_issue_logged:
            detail_message = detail or _PRINTER_ISSUE_MESSAGES.get(
                issue_code,
                _PRINTER_ISSUE_MESSAGES["general"],
            )
            logger.error(
                "Printer issue recorded_at=%s transaction_id=%s document=%s "
                "amount_due=%s amount_paid=%s job_token=%s issue=%s detail=%s",
                datetime.now().astimezone().isoformat(timespec="seconds"),
                transaction.session_id,
                transaction.document_name or "",
                transaction.amount_due,
                transaction.amount_received,
                transaction.print_job_token or "",
                issue_code,
                detail_message,
            )
            transaction.printer_issue_logged = True
        return {
            "status": "attention_required",
            "printer_attention_required": True,
            "issue_code": issue_code,
            "message": _PRINTER_ISSUE_MESSAGES.get(
                issue_code,
                _PRINTER_ISSUE_MESSAGES["general"],
            ),
            "completed": False,
        }

    @Slot(result=str)
    def finishTransaction(self) -> str:
        transaction = self.transactions.current
        if transaction is None or transaction.state is not KioskState.COMPLETION:
            return json.dumps({"error": "The print job has not completed."})
        if not transaction.sale_recorded:
            try:
                append_audit_event(
                    self.settings.temp_directory / "transactions.jsonl",
                    {
                        "event": "print_sale",
                        "transaction_id": str(transaction.session_id),
                        "document_name": transaction.document_name or "",
                        "source": self._summary_source or "",
                        "pages_printed": len(self._selected_print_pages),
                        "original_printing_cost": f"{transaction.original_printing_cost:.2f}",
                        "rounding_adjustment": f"{transaction.rounding_adjustment:.2f}",
                        "final_payable_amount": f"{transaction.amount_due:.2f}",
                        "amount_received": f"{transaction.amount_received:.2f}",
                    },
                )
                transaction.sale_recorded = True
            except OSError as error:
                logger.exception("Could not record completed print transaction")
                return json.dumps(
                    {
                        "error": (
                            "Printing finished, but the transaction could not be recorded: "
                            f"{error}"
                        )
                    }
                )
        if not transaction.csv_recorded:
            try:
                self.transaction_csv_logger.append_transaction(
                    transaction_id=transaction.session_id,
                    document_name=transaction.document_name or "",
                    total_pages=len(self._selected_print_pages),
                    print_mode=(
                        "Grayscale" if self._print_color_mode == "grayscale" else "Colored"
                    ),
                    total_amount=transaction.amount_due,
                    amount_paid=transaction.amount_received,
                    change_returned=Decimal("0.00"),
                )
                transaction.csv_recorded = True
            except OSError as error:
                logger.exception("Could not append completed print transaction to CSV")
                return json.dumps(
                    {
                        "error": (
                            "Printing finished, but the transaction could not be recorded: "
                            f"{error}"
                        )
                    }
                )
        cleanup_status = self._post_session_cleanup_status()
        if cleanup_status["bluetooth_cleanup_error"]:
            return json.dumps(
                {
                    "error": (
                        "Printing finished, but Bluetooth received files could not "
                        f"be removed: {cleanup_status['bluetooth_cleanup_error']}"
                    )
                }
            )
        self.payment_service.reset()
        self._clear_payment_view()
        self.transactions.reset()
        return json.dumps({"finished": True, **cleanup_status})

    @Slot(result=str)
    def checkPostSessionCleanup(self) -> str:
        cleanup_status = self._post_session_cleanup_status()
        return json.dumps(
            {
                **cleanup_status,
                "ready": not cleanup_status["usb_removal_required"]
                and not cleanup_status["bluetooth_cleanup_error"],
            }
        )

    @Slot(result=str)
    def expireInactiveSession(self) -> str:
        if self._scan_worker is not None:
            return json.dumps(
                {"error": "The document scan is still in progress. Please wait for it to finish."}
            )

        transaction = self.transactions.current
        if transaction is not None and transaction.state is KioskState.PRINTING:
            return json.dumps(
                {"error": "The confirmed print job must be submitted before leaving this screen."}
            )
        if transaction is not None and transaction.state is KioskState.COMPLETION:
            result = json.loads(self.finishTransaction())
            if result.get("finished"):
                return json.dumps(
                    {
                        "expired": True,
                        "returned_amount": "0.00",
                        "usb_removal_required": result["usb_removal_required"],
                        "usb_removal_error": result["usb_removal_error"],
                        "bluetooth_cleanup_error": result["bluetooth_cleanup_error"],
                    }
                )
            return json.dumps(result)
        if transaction is not None and transaction.state is KioskState.PAYMENT:
            try:
                event = self.payment.cancel()
            except (HardwareError, RuntimeError, ValueError) as error:
                logger.exception("Could not stop payment after kiosk inactivity")
                return json.dumps(
                    {
                        "error": (
                            "The kiosk could not safely stop payment. Please ask a "
                            f"kiosk attendant. Details: {error}"
                        )
                    }
                )
            returned_amount = f"{event.returned_amount:.2f}"
            message = (
                f"Session expired. ₱{event.returned_amount:.2f} was returned."
                if event.returned_amount > 0
                else event.message
            )
        else:
            returned_amount = "0.00"
            message = "Session expired due to inactivity."
            self.transactions.reset()

        self._clear_payment_view()
        return json.dumps(
            {
                "expired": True,
                "returned_amount": returned_amount,
                "message": message,
                **self._post_session_cleanup_status(),
            }
        )

    @Slot(result=str)
    def startDocumentScan(self) -> str:
        if self._scan_worker is not None and self._scan_worker.isRunning():
            return json.dumps({"started": False, "error": "A scan is already in progress."})

        self._close_document_preview()
        worker = ScanWorker(self.scan)
        worker.completed.connect(self._on_scan_completed)
        worker.failed.connect(self._on_scan_failed)
        worker.finished.connect(self._on_scan_worker_finished)
        self._scan_worker = worker
        worker.start()
        return json.dumps({"started": True, "error": None})

    @Slot(object)
    def _on_scan_completed(self, scanned_document: ScannedDocument) -> None:
        session: PDFPreviewSession | None = None
        transaction = self.transactions.current
        moved_to_processing = False
        try:
            session = PDFPreviewSession(
                scanned_document.pdf_path,
                scanned_document.temporary_directory,
            )
            if transaction is None:
                self.selection.select("scan")
                transaction = self.transactions.require_active()
            if transaction.state is KioskState.RETRIEVAL:
                self.transactions.transition(KioskState.PRICE_PROCESSING)
                moved_to_processing = True
            elif transaction.state is not KioskState.PRICE_PROCESSING:
                raise ValueError("The transaction is not ready for scan pricing.")
            result = self.pricing.analyze(session.pdf_path, document_path=session.pdf_path)
            self._preview_session = session
            self._preview_token = uuid.uuid4().hex
            self._preview_source = "scan"
            self._summary_pages = result.page_results
            self._summary_source = "scan"
            self._summary_document_path = session.pdf_path
            self._set_default_print_options()
            summary = self.pricing.quote(
                self._summary_pages,
                {page.page_number for page in self._summary_pages},
                "color",
            )
            summary_result = json.loads(self._serialize_pricing_summary(summary))
        except (OSError, ValueError, PDFAnalysisError) as error:
            if self._preview_session is session and session is not None:
                self._close_document_preview()
            elif session is not None:
                session.close()
            else:
                scanned_document.temporary_directory.cleanup()
            if (
                moved_to_processing
                and transaction is not None
                and transaction.state is KioskState.PRICE_PROCESSING
            ):
                self.transactions.transition(KioskState.RETRIEVAL)
            self.scanCompleted.emit(json.dumps({"summary": None, "error": str(error)}))
            return

        self.scanCompleted.emit(
            json.dumps(
                {
                    "summary": summary_result,
                    "error": None,
                }
            )
        )

    @Slot(str)
    def _on_scan_failed(self, message: str) -> None:
        self.scanCompleted.emit(
            json.dumps({"token": None, "page_count": 0, "error": message})
        )

    @Slot()
    def _on_scan_worker_finished(self) -> None:
        worker = self._scan_worker
        self._scan_worker = None
        if worker is not None:
            worker.deleteLater()

    def _payment_response(
        self,
        event: PaymentEvent | None = None,
        events: list[PaymentEvent] | None = None,
    ) -> str:
        transaction = self.transactions.require_active()
        snapshot = self.payment.snapshot()
        connection_status = self._payment_connection_payload()
        return json.dumps(
            {
                "active": transaction.state is KioskState.PAYMENT,
                "required_amount": f"{snapshot.required_amount:.2f}",
                "amount_inserted": f"{snapshot.amount_inserted:.2f}",
                "remaining_amount": f"{snapshot.remaining_amount:.2f}",
                "status": snapshot.status,
                "ready_to_confirm": snapshot.ready_to_confirm,
                "overpaid": snapshot.overpaid,
                "original_printing_cost": f"{transaction.original_printing_cost:.2f}",
                "rounding_adjustment": f"{transaction.rounding_adjustment:.2f}",
                "final_payable_amount": f"{transaction.amount_due:.2f}",
                "cash_return_supported": self.payment_service.supports_cash_return,
                "payment_system_available": connection_status["available"],
                "payment_system_message": connection_status["message"],
                "event": self._payment_event_payload(event) if event is not None else None,
                "events": [self._payment_event_payload(item) for item in events or []],
            }
        )

    @staticmethod
    def _payment_event_payload(event: PaymentEvent) -> dict[str, str]:
        return {
            "type": event.event_type.value,
            "status": event.status,
            "amount_received": f"{event.amount_received:.2f}",
            "amount": f"{event.amount:.2f}",
            "returned_amount": f"{event.returned_amount:.2f}",
            "message": event.message,
        }

    def _clear_payment_view(self) -> None:
        self.payment_idle_monitor.stop()
        self._close_document_preview()

    def _on_payment_timeout(self) -> None:
        transaction = self.transactions.current
        if (
            transaction is None
            or transaction.state not in {KioskState.PAYMENT, KioskState.PRICE_PROCESSING}
            or transaction.payment_status not in {"collecting", "ready", "ejected"}
        ):
            return
        try:
            event = self.payment.cancel()
        except (HardwareError, RuntimeError, ValueError) as error:
            logger.exception("Could not stop payment after inactivity timeout")
            self.paymentTimedOut.emit(
                json.dumps(
                    {
                        "returned_amount": "0.00",
                        "error": (
                            "Payment timed out, but the kiosk could not safely stop payment. "
                            f"Please ask kiosk staff. Details: {error}"
                        ),
                    }
                )
            )
            return

        self._clear_payment_view()
        cleanup_status = self._post_session_cleanup_status()
        self.paymentTimedOut.emit(
            json.dumps(
                {
                    "returned_amount": f"{event.returned_amount:.2f}",
                    "message": (
                        f"Payment timed out. ₱{event.returned_amount:.2f} was returned."
                        if event.returned_amount > 0
                        else event.message
                    ),
                    **cleanup_status,
                }
            )
        )

    def _close_document_preview(self) -> None:
        if self._preview_session is not None:
            self._preview_session.close()
        self._preview_session = None
        self._preview_token = None
        self._preview_source = None
        self._summary_pages = ()
        self._summary_source = None
        self._summary_document_path = None
        self._selected_print_pages = ()
        self._print_orientation = "portrait"
        self._print_color_mode = "color"

    def _set_default_print_options(self) -> None:
        self._selected_print_pages = tuple(page.page_number for page in self._summary_pages)
        self._print_orientation = "portrait"
        self._print_color_mode = "color"

    def _cleanup_bluetooth_received_files(self) -> None:
        directory = self.settings.uploads_directory
        self._close_document_preview()
        if not directory.exists():
            return
        files = tuple(
            path
            for path in directory.iterdir()
            if path.is_file()
            and not (path.name.startswith(".bluetooth-") and path.suffix == ".part")
        )
        failures = []
        for path in files:
            try:
                path.unlink(missing_ok=True)
            except OSError as error:
                failures.append(f"{path.name}: {error}")
        if failures:
            raise OSError("; ".join(failures))

    def _post_session_cleanup_status(self) -> dict[str, object]:
        bluetooth_cleanup_error = None
        try:
            self._cleanup_bluetooth_received_files()
        except OSError as error:
            logger.exception("Could not clean up Bluetooth received files")
            bluetooth_cleanup_error = str(error)

        usb_removal_error = None
        try:
            usb_removal_required = bool(self.usb.list_devices())
        except OSError as error:
            logger.exception("Could not check for connected USB drives")
            usb_removal_required = True
            usb_removal_error = str(error)

        return {
            "usb_removal_required": usb_removal_required,
            "usb_removal_error": usb_removal_error,
            "bluetooth_cleanup_error": bluetooth_cleanup_error,
        }

    def _validate_bluetooth_document(self, path: Path) -> Path:
        root = self.settings.uploads_directory.resolve(strict=True)
        document = path.resolve(strict=True)
        if not document.is_file() or not document.is_relative_to(root):
            raise ValueError("Selected document is not in the Bluetooth receive folder.")
        if document.suffix.lower() not in self.settings.supported_extensions:
            raise ValueError("Selected document type is not supported.")
        if document.stat().st_size > self.settings.max_document_bytes:
            raise ValueError("Selected document is too large.")
        return document

    def _serialize_pricing_summary(
        self,
        summary: PricingSummary,
        orientation: str = "portrait",
        page_mode: str = "all",
    ) -> str:
        return json.dumps(
            {
                "token": self._preview_token,
                "source": self._summary_source,
                "document_path": str(self._summary_document_path),
                "document_name": (
                    self._summary_document_path.name
                    if self._summary_document_path is not None
                    else ""
                ),
                "page_count": len(summary.pages),
                "orientation": orientation,
                "page_mode": page_mode,
                "pages": [
                    {
                        "page_number": page.page_number,
                        "color_coverage": page.color_coverage,
                        "detected_category": page.detected_category,
                        "pricing_category": page.pricing_category,
                        "price": f"{page.price:.2f}",
                        "page_width": page.page_width,
                        "page_height": page.page_height,
                        "active": page.active,
                    }
                    for page in summary.pages
                ],
                "summary": {
                    "total_active_pages": summary.total_active_pages,
                    "black_pages": summary.black_pages,
                    "colored_pages": summary.colored_pages,
                    "black_subtotal": f"{summary.black_subtotal:.2f}",
                    "color_subtotal": f"{summary.color_subtotal:.2f}",
                    "original_total": f"{summary.original_total:.2f}",
                    "rounding_adjustment": f"{summary.rounding_adjustment:.2f}",
                    "color_tiers": [
                        {
                            "label": tier.label,
                            "page_count": tier.page_count,
                            "subtotal": f"{tier.subtotal:.2f}",
                        }
                        for tier in summary.color_tiers
                    ],
                    "grand_total": f"{summary.grand_total:.2f}",
                },
                "error": None,
            },
            ensure_ascii=False,
        )

    @Slot(str, result=str)
    def selectSource(self, source: str) -> str:
        try:
            return self.selection.select(source)
        except ValueError as error:
            return f"ERROR:{error}"

    @Slot(result=list)
    def listBluetoothDocuments(self) -> list[str]:
        return [str(path) for path in self.bluetooth.list_documents()]

    @Slot(result=str)
    def bluetoothStatus(self) -> str:
        return self.bluetooth.status

    @Slot(result=str)
    def startBluetoothReceiver(self) -> str:
        self.bluetooth.start()
        return self.bluetooth.status

    @Slot(result=str)
    def stopBluetoothReceiver(self) -> str:
        self.bluetooth.stop()
        return self.bluetooth.status

    @Slot(result=str)
    def bluetoothReceiveDirectory(self) -> str:
        return str(self.settings.uploads_directory.resolve())

    @Slot(result=str)
    def restartBluetoothReceiver(self) -> str:
        try:
            self.bluetooth.restart()
        except HardwareError as error:
            logger.warning("Could not restart Bluetooth receiver: %s", error)
            return BLUETOOTH_ASSISTANCE_STATUS
        return self.bluetooth.status

    @Slot(str, result=str)
    def analyzeDocument(self, path_text: str) -> str:
        try:
            self.pricing.analyze(Path(path_text))
            return f"{self.transactions.require_active().amount_due:.2f}"
        except Exception as error:
            return f"ERROR:{error}"
````
