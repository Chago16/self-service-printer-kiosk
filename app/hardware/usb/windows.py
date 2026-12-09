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
