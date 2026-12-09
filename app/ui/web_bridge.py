import json
import uuid
from pathlib import Path

from PySide6.QtCore import QObject, Slot
from PySide6.QtWebChannel import QWebChannel

from app.config.settings import KioskSettings
from app.core.errors.exceptions import HardwareError
from app.core.transaction.manager import TransactionManager
from app.modules.pricing.controller import PricingController
from app.modules.retrieval.usb.preview import PDFPreviewSession, USBDocumentPreviewService
from app.modules.retrieval.bluetooth.service import BluetoothRetrievalService
from app.modules.retrieval.usb.service import USBRetrievalService
from app.modules.selection.controller import SelectionController


class KioskBridge(QObject):
    def __init__(self, settings: KioskSettings) -> None:
        super().__init__()
        self.settings = settings
        self.channel = QWebChannel(self)
        self.transactions = TransactionManager()
        self.selection = SelectionController(self.transactions)
        self.usb = USBRetrievalService()
        self.document_preview = USBDocumentPreviewService(self.usb, settings.max_document_bytes)
        self.bluetooth = BluetoothRetrievalService(settings)
        self.pricing = PricingController(settings, self.transactions)
        self._preview_session: PDFPreviewSession | None = None
        self._preview_token: str | None = None
        self.channel.registerObject("kiosk", self)
        self.bluetooth.start()

    def attach_to(self, page: object) -> None:
        page.setWebChannel(self.channel)

    def stop(self) -> None:
        self.bluetooth.stop()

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
        return json.dumps(
            {
                "token": self._preview_token,
                "page_count": session.page_count,
                "error": None,
            }
        )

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

    def _close_document_preview(self) -> None:
        if self._preview_session is not None:
            self._preview_session.close()
        self._preview_session = None
        self._preview_token = None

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
    def bluetoothReceiveDirectory(self) -> str:
        return str(self.settings.uploads_directory.resolve())

    @Slot(result=str)
    def restartBluetoothReceiver(self) -> str:
        try:
            self.bluetooth.restart()
        except HardwareError as error:
            return f"ERROR:{error}"
        return self.bluetooth.status

    @Slot(str, result=str)
    def analyzeDocument(self, path_text: str) -> str:
        try:
            result = self.pricing.analyze(Path(path_text))
            return f"{result.amount_due:.2f}"
        except Exception as error:
            return f"ERROR:{error}"
