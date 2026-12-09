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
