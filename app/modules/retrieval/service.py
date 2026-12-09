from pathlib import Path

from app.modules.retrieval.models import RetrievedDocument


class RetrievalService:
    def usb_document(self, path: Path) -> RetrievedDocument:
        return RetrievedDocument(path=path, name=path.name, source="usb")
