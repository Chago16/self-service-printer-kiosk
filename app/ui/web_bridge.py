import json
import logging
import uuid
from pathlib import Path

from PySide6.QtCore import QObject, QThread, Signal, Slot
from PySide6.QtWebChannel import QWebChannel

from app.config.settings import KioskSettings
from app.core.errors.exceptions import HardwareError
from app.core.transaction.manager import TransactionManager
from app.hardware.scanner.windows import WindowsWIAScanner
from app.modules.pricing.controller import PricingController
from app.modules.retrieval.bluetooth.service import BluetoothRetrievalService
from app.modules.retrieval.scan.service import ScannedDocument, ScanRetrievalService
from app.modules.retrieval.usb.preview import PDFPreviewSession, USBDocumentPreviewService
from app.modules.retrieval.usb.service import USBRetrievalService
from app.modules.selection.controller import SelectionController

logger = logging.getLogger(__name__)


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

    def __init__(self, settings: KioskSettings) -> None:
        super().__init__()
        self.settings = settings
        self.channel = QWebChannel(self)
        self.transactions = TransactionManager()
        self.selection = SelectionController(self.transactions)
        self.usb = USBRetrievalService()
        self.scan = ScanRetrievalService(WindowsWIAScanner())
        self.document_preview = USBDocumentPreviewService(self.usb, settings.max_document_bytes)
        self.bluetooth = BluetoothRetrievalService(settings)
        self.pricing = PricingController(settings, self.transactions)
        self._preview_session: PDFPreviewSession | None = None
        self._preview_token: str | None = None
        self._scan_worker: ScanWorker | None = None
        self.channel.registerObject("kiosk", self)
        self.bluetooth.start()

    def attach_to(self, page: object) -> None:
        page.setWebChannel(self.channel)

    def stop(self) -> None:
        self.bluetooth.stop()
        if self._scan_worker is not None and self._scan_worker.isRunning():
            self._scan_worker.wait(185000)
        self._close_document_preview()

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
        try:
            session = PDFPreviewSession(
                scanned_document.pdf_path,
                scanned_document.temporary_directory,
            )
        except ValueError as error:
            scanned_document.temporary_directory.cleanup()
            self.scanCompleted.emit(
                json.dumps({"token": None, "page_count": 0, "error": str(error)})
            )
            return

        self._preview_session = session
        self._preview_token = uuid.uuid4().hex
        self.scanCompleted.emit(
            json.dumps(
                {
                    "token": self._preview_token,
                    "page_count": session.page_count,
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
