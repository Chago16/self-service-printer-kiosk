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
