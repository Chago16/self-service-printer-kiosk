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
