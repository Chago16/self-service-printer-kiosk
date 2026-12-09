import json
import logging
import uuid
from pathlib import Path

from PySide6.QtCore import QObject, QThread, Signal, Slot
from PySide6.QtWebChannel import QWebChannel

from app.config.settings import KioskSettings
from app.core.errors.exceptions import HardwareError
from app.core.transaction.manager import TransactionManager
from app.document_processing.models import PageAnalysis
from app.document_processing.pdf.analyzer import PDFAnalysisError
from app.hardware.scanner.windows import WindowsWIAScanner
from app.modules.pricing.controller import PricingController
from app.modules.pricing.summary import PricingSummary, parse_page_range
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
        self._preview_source: str | None = None
        self._scan_worker: ScanWorker | None = None
        self._summary_pages: tuple[PageAnalysis, ...] = ()
        self._summary_source: str | None = None
        self._summary_document_path: Path | None = None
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
        try:
            if source == "usb":
                document_path = self.usb.validate_document(Path(path_text))
                session = self.document_preview.open(document_path)
            elif source == "bluetooth":
                document_path = self._validate_bluetooth_document(Path(path_text))
                session = PDFPreviewSession(document_path)
            else:
                raise ValueError("This document source cannot open a pricing summary.")

            return self._build_pricing_summary(session, source, document_path)
        except (OSError, ValueError, PDFAnalysisError) as error:
            if session is not None:
                session.close()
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
        try:
            session = PDFPreviewSession(
                scanned_document.pdf_path,
                scanned_document.temporary_directory,
            )
            if self.transactions.current is None:
                self.selection.select("scan")
            result = self.pricing.analyze(session.pdf_path, document_path=session.pdf_path)
            self._preview_session = session
            self._preview_token = uuid.uuid4().hex
            self._preview_source = "scan"
            self._summary_pages = result.page_results
            self._summary_source = "scan"
            self._summary_document_path = session.pdf_path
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

    def _close_document_preview(self) -> None:
        if self._preview_session is not None:
            self._preview_session.close()
        self._preview_session = None
        self._preview_token = None
        self._preview_source = None
        self._summary_pages = ()
        self._summary_source = None
        self._summary_document_path = None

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
