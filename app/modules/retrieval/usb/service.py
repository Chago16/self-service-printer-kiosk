from pathlib import Path

from app.config.settings import KioskSettings
from app.modules.retrieval.models import RetrievedDocument


class USBRetrievalService:
    def __init__(self, settings: KioskSettings) -> None:
        self.settings = settings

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

    def retrieve(self, path: Path) -> RetrievedDocument:
        if not path.is_file():
            raise FileNotFoundError(path)
        return RetrievedDocument(path=path, name=path.name, source="usb")
