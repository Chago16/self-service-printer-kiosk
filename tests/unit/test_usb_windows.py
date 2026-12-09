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
