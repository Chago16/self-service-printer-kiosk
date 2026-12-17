import json
import logging
import uuid
from datetime import datetime
from decimal import Decimal
from pathlib import Path

from PySide6.QtCore import QObject, QThread, QTimer, Signal, Slot
from PySide6.QtWebChannel import QWebChannel

from app.config.settings import KioskSettings
from app.core.errors.exceptions import HardwareError, PrinterIssueError
from app.core.state_machine.states import KioskState
from app.core.transaction.manager import TransactionManager
from app.core.transaction.models import Transaction
from app.document_processing.models import PageAnalysis
from app.document_processing.pdf.analyzer import PDFAnalysisError
from app.hardware.scanner.windows import WindowsWIAScanner
from app.modules.payment.controller import PaymentController
from app.modules.payment.hardware.esp32_coin import (
    PAYMENT_UNAVAILABLE_MESSAGE,
    Esp32CoinPaymentHardware,
)
from app.modules.payment.hardware.factory import create_payment_hardware
from app.modules.payment.models import PaymentEvent, PaymentEventType
from app.modules.payment.service import PaymentService
from app.modules.pricing.controller import PricingController
from app.modules.pricing.summary import PricingSummary, parse_page_range
from app.modules.printing.controller import PrintingController
from app.modules.printing.hardware.factory import create_printer_hardware
from app.modules.printing.models import PrintOptions
from app.modules.printing.service import PrintingService
from app.modules.retrieval.bluetooth.service import (
    BLUETOOTH_ASSISTANCE_STATUS,
    BluetoothRetrievalService,
)
from app.modules.retrieval.scan.service import ScannedDocument, ScanRetrievalService
from app.modules.retrieval.usb.preview import PDFPreviewSession, USBDocumentPreviewService
from app.modules.retrieval.usb.service import USBRetrievalService
from app.modules.selection.controller import SelectionController
from app.services.idle_monitor import IdleMonitor
from app.storage.audit_storage import append_audit_event
from app.storage.transaction_csv import TransactionCsvLogger

logger = logging.getLogger(__name__)

_PRINTER_ISSUE_MESSAGES = {
    "paper_out": "The printer is out of paper. Please contact the kiosk attendant.",
    "paper_jam": "A paper jam has been detected. Please contact the kiosk attendant.",
    "offline": "The printer is currently unavailable. Please contact the kiosk attendant.",
    "cover_open": "The printer cover is open. Please contact the kiosk attendant.",
    "toner_low": "The printer's ink or toner is low. Please contact the kiosk attendant.",
    "toner_out": "The printer requires ink or toner. Please contact the kiosk attendant.",
    "not_responding": "The printer is not responding. Please contact the kiosk attendant.",
    "print_failed": (
        "We encountered a problem while printing your document. "
        "Please contact the kiosk attendant."
    ),
    "general": "The printer requires attention. Please contact the kiosk attendant.",
}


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
    paymentTimedOut = Signal(str)
    paymentConnectionChanged = Signal(str)

    def __init__(self, settings: KioskSettings) -> None:
        super().__init__()
        self.settings = settings
        self.transaction_csv_logger = TransactionCsvLogger(
            settings.transactions_directory / "transactions.csv"
        )
        self.channel = QWebChannel(self)
        self.transactions = TransactionManager()
        self.selection = SelectionController(self.transactions)
        self.usb = USBRetrievalService()
        self.scan = ScanRetrievalService(WindowsWIAScanner())
        self.document_preview = USBDocumentPreviewService(self.usb, settings.max_document_bytes)
        self.bluetooth = BluetoothRetrievalService(settings)
        self.pricing = PricingController(settings, self.transactions)
        payment_hardware = create_payment_hardware(
            settings.payment_adapter,
            settings.coin_reader_port,
            settings.coin_reader_baudrate,
        )
        self._esp32_coin_reader = (
            payment_hardware
            if isinstance(payment_hardware, Esp32CoinPaymentHardware)
            else None
        )
        self.payment_service = PaymentService(payment_hardware)
        self.payment = PaymentController(self.transactions, self.payment_service)
        self.printing = PrintingController(
            self.transactions,
            PrintingService(
                create_printer_hardware(settings.printer_adapter, settings.printer_name)
            ),
        )
        self.payment_idle_monitor = IdleMonitor(settings.idle_timeout_seconds)
        self.payment_idle_monitor.idle.connect(self._on_payment_timeout)
        self._preview_session: PDFPreviewSession | None = None
        self._preview_token: str | None = None
        self._preview_source: str | None = None
        self._scan_worker: ScanWorker | None = None
        self._summary_pages: tuple[PageAnalysis, ...] = ()
        self._summary_source: str | None = None
        self._summary_document_path: Path | None = None
        self._selected_print_pages: tuple[int, ...] = ()
        self._print_orientation = "portrait"
        self._print_color_mode = "color"
        self._last_payment_connection: tuple[object, ...] | None = None
        self._payment_connection_timer: QTimer | None = None
        if self._esp32_coin_reader is not None:
            self._esp32_coin_reader.start_monitoring()
            self._payment_connection_timer = QTimer(self)
            self._payment_connection_timer.setInterval(250)
            self._payment_connection_timer.timeout.connect(
                self._monitor_payment_connection
            )
            self._payment_connection_timer.start()
            self._emit_payment_connection_status()
        self.channel.registerObject("kiosk", self)

    def attach_to(self, page: object) -> None:
        page.setWebChannel(self.channel)

    def stop(self) -> None:
        self.payment_idle_monitor.stop()
        if self._payment_connection_timer is not None:
            self._payment_connection_timer.stop()
        transaction = self.transactions.current
        if transaction is not None and transaction.state is KioskState.PAYMENT:
            try:
                self.payment.cancel()
            except (HardwareError, ValueError):
                logger.exception("Could not abort payment during application shutdown")
        if self._esp32_coin_reader is not None:
            self._esp32_coin_reader.stop_monitoring()
        self.bluetooth.stop()
        if self._scan_worker is not None and self._scan_worker.isRunning():
            self._scan_worker.wait(185000)
        self._close_document_preview()
        try:
            self._cleanup_bluetooth_received_files()
        except OSError:
            logger.exception("Could not clean up Bluetooth files during application shutdown")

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
        transaction = None
        moved_to_processing = False
        try:
            if source == "usb":
                document_path = self.usb.validate_document(Path(path_text))
                session = self.document_preview.open(document_path)
            elif source == "bluetooth":
                document_path = self._validate_bluetooth_document(Path(path_text))
                session = PDFPreviewSession(document_path)
            else:
                raise ValueError("This document source cannot open a pricing summary.")

            if self.transactions.current is None:
                self.selection.select(source)
            transaction = self.transactions.require_active()
            if transaction.state is KioskState.RETRIEVAL:
                self.transactions.transition(KioskState.PRICE_PROCESSING)
                moved_to_processing = True
            elif transaction.state is not KioskState.PRICE_PROCESSING:
                raise ValueError("The transaction is not ready for pricing.")
            result = self.pricing.analyze(session.pdf_path, document_path=document_path)
            self._preview_session = session
            self._preview_token = uuid.uuid4().hex
            self._summary_pages = result.page_results
            self._summary_source = source
            self._summary_document_path = document_path
            self._set_default_print_options()
            summary = self.pricing.quote(
                self._summary_pages,
                {page.page_number for page in self._summary_pages},
                "color",
            )
            return self._serialize_pricing_summary(summary)
        except (OSError, ValueError, PDFAnalysisError) as error:
            if session is not None:
                session.close()
            if (
                moved_to_processing
                and transaction is not None
                and transaction.state is KioskState.PRICE_PROCESSING
            ):
                self.transactions.transition(KioskState.RETRIEVAL)
            return json.dumps({"error": str(error)})

    @Slot(str, result=str)
    def openUsbBatchPricingSummary(self, paths_json: str) -> str:
        self._close_document_preview()

        session: PDFPreviewSession | None = None
        transaction = None
        moved_to_processing = False

        try:
            paths = json.loads(paths_json)

            if (
                not isinstance(paths, list)
                or len(paths) < 2
                or not all(
                    isinstance(path, str) and path.strip()
                    for path in paths
                )
            ):
                raise ValueError(
                    "Select at least two valid documents."
                )

            import inspect

            print("========== PREVIEW DEBUG ==========")
            print("INSTANCE:", self.document_preview)
            print("CLASS:", type(self.document_preview))
            print("MODULE:", type(self.document_preview).__module__)
            print("FILE:", inspect.getfile(type(self.document_preview)))
            print("HAS open_many:", hasattr(self.document_preview, "open_many"))
            print("METHODS:", [
                name for name in dir(self.document_preview)
                if "open" in name.lower()
            ])
            print("===================================")
            
            session = self.document_preview.open_many(
                [Path(path) for path in paths]
            )

            document_path = session.pdf_path

            if self.transactions.current is None:
                self.selection.select("usb")

            transaction = self.transactions.require_active()

            if transaction.state is KioskState.RETRIEVAL:
                self.transactions.transition(
                    KioskState.PRICE_PROCESSING
                )
                moved_to_processing = True

            elif transaction.state is not KioskState.PRICE_PROCESSING:
                raise ValueError(
                    "The transaction is not ready for pricing."
                )

            result = self.pricing.analyze(
                session.pdf_path,
                document_path=document_path,
            )

            self._preview_session = session
            self._preview_token = uuid.uuid4().hex
            self._preview_source = "usb"

            self._summary_pages = result.page_results
            self._summary_source = "usb"
            self._summary_document_path = document_path

            self._set_default_print_options()

            summary = self.pricing.quote(
                self._summary_pages,
                {
                    page.page_number
                    for page in self._summary_pages
                },
                "color",
            )

            return self._serialize_pricing_summary(summary)

        except (OSError, ValueError, PDFAnalysisError) as error:
            if session is not None:
                session.close()

            if (
                moved_to_processing
                and transaction is not None
                and transaction.state is KioskState.PRICE_PROCESSING
            ):
                self.transactions.transition(KioskState.RETRIEVAL)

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
        self._set_default_print_options()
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
            self._selected_print_pages = tuple(sorted(selected_pages))
            self._print_orientation = orientation
            self._print_color_mode = color_mode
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
    def startPayment(self) -> str:
        transaction = self.transactions.current
        if transaction is None or transaction.state is not KioskState.PRICE_PROCESSING:
            return json.dumps({"error": "A document must be ready before payment."})
        try:
            self.printing.check_ready()
        except PrinterIssueError as error:
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    error.issue_code,
                    str(error),
                )
            )
        except (HardwareError, OSError, RuntimeError, ValueError) as error:
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    "not_responding",
                    str(error),
                )
            )
        try:
            event = self.payment.start()
            self.payment_idle_monitor.start()
            return self._payment_response(event=event)
        except (HardwareError, RuntimeError, ValueError) as error:
            status = self._payment_connection_payload()
            message = (
                PAYMENT_UNAVAILABLE_MESSAGE
                if not status["available"]
                else str(error)
            )
            return json.dumps(
                {
                    "error": message,
                    "payment_system_available": status["available"],
                    "payment_system_message": status["message"],
                }
            )

    @Slot(result=str)
    def paymentConnectionStatus(self) -> str:
        return json.dumps(self._payment_connection_payload())

    def _payment_connection_payload(self) -> dict[str, object]:
        if self._esp32_coin_reader is None:
            return {
                "available": True,
                "port": None,
                "message": "Payment system ready.",
            }
        return self._esp32_coin_reader.connection_status

    def _monitor_payment_connection(self) -> None:
        reader = self._esp32_coin_reader
        if reader is None:
            return
        reader.monitor_connection()
        self._emit_payment_connection_status()

    def _emit_payment_connection_status(self) -> None:
        status = self._payment_connection_payload()
        connection = (
            bool(status["available"]),
            status["port"],
            status.get("phase"),
            status["message"],
        )
        if connection != self._last_payment_connection:
            self._last_payment_connection = connection
            self.paymentConnectionChanged.emit(json.dumps(status))

    @Slot(result=bool)
    def resetPaymentIdleTimeout(self) -> bool:
        transaction = self.transactions.current
        if transaction is None or transaction.state is not KioskState.PAYMENT:
            return False
        self.payment_idle_monitor.reset()
        return True

    @Slot(result=str)
    def paymentState(self) -> str:
        transaction = self.transactions.current
        if transaction is None or transaction.state is not KioskState.PAYMENT:
            return json.dumps({"active": False, "events": []})
        try:
            events = self.payment.poll_events()
        except (HardwareError, RuntimeError, ValueError) as error:
            status = self._payment_connection_payload()
            message = (
                PAYMENT_UNAVAILABLE_MESSAGE
                if not status["available"]
                else str(error)
            )
            return json.dumps(
                {
                    "active": True,
                    "error": message,
                    "events": [],
                    "payment_system_available": status["available"],
                    "payment_system_message": status["message"],
                }
            )

        for event in events:
            if event.event_type is PaymentEventType.CASH_INSERTED:
                self.payment_idle_monitor.reset()
            elif event.event_type is PaymentEventType.EJECTED:
                if event.returned_amount > 0:
                    self.payment_idle_monitor.reset()
                else:
                    self._clear_payment_view()
                    return json.dumps(
                        {
                            "active": False,
                            "cancelled": True,
                            "events": [self._payment_event_payload(item) for item in events],
                            **self._post_session_cleanup_status(),
                        }
                    )

        transaction = self.transactions.current
        if transaction is None:
            return json.dumps(
                {
                    "active": False,
                    "cancelled": True,
                    "events": [self._payment_event_payload(item) for item in events],
                    **self._post_session_cleanup_status(),
                }
            )
        return self._payment_response(events=events)

    @Slot(result=str)
    def triggerPaymentEject(self) -> str:
        try:
            event = self.payment.eject()
        except (HardwareError, RuntimeError, ValueError) as error:
            return json.dumps({"error": str(error)})

        if event.returned_amount > 0:
            self.payment_idle_monitor.reset()
            return self._payment_response(event=event)

        self._clear_payment_view()
        return json.dumps(
            {
                "active": False,
                "cancelled": True,
                "event": self._payment_event_payload(event),
                **self._post_session_cleanup_status(),
            }
        )

    @Slot(result=str)
    def retryPayment(self) -> str:
        try:
            event = self.payment.start()
            self.payment_idle_monitor.start()
            return self._payment_response(event=event)
        except (HardwareError, RuntimeError, ValueError) as error:
            status = self._payment_connection_payload()
            message = (
                PAYMENT_UNAVAILABLE_MESSAGE
                if not status["available"]
                else str(error)
            )
            return json.dumps(
                {
                    "error": message,
                    "payment_system_available": status["available"],
                    "payment_system_message": status["message"],
                }
            )

    @Slot(result=str)
    def cancelPaymentTransaction(self) -> str:
        try:
            event = self.payment.cancel()
        except (HardwareError, RuntimeError, ValueError) as error:
            return json.dumps({"error": str(error)})
        self._clear_payment_view()
        return json.dumps(
            {
                "active": False,
                "cancelled": True,
                "event": self._payment_event_payload(event),
                **self._post_session_cleanup_status(),
            }
        )

    @Slot(result=str)
    def confirmPayment(self) -> str:
        try:
            event = self.payment.confirm()
        except (HardwareError, RuntimeError, ValueError) as error:
            return json.dumps({"error": str(error)})
        self.payment_idle_monitor.stop()
        return json.dumps(
            {
                "confirmed": True,
                "event": self._payment_event_payload(event),
                "preview_token": self._preview_token,
                "page_count": self._preview_session.page_count if self._preview_session else 0,
                "selected_pages": list(self._selected_print_pages),
                "color_mode": self._print_color_mode,
                "document_name": (
                    self._summary_document_path.name
                    if self._summary_document_path is not None
                    else "Document"
                ),
                "amount_due": f"{self.transactions.require_active().amount_due:.2f}",
                "amount_received": (
                    f"{self.transactions.require_active().amount_received:.2f}"
                ),
            }
        )

    @Slot(result=str)
    def printDocument(self) -> str:
        transaction = self.transactions.current
        if transaction is None or transaction.state is not KioskState.PRINTING:
            return json.dumps({"error": "Payment must be confirmed before printing."})
        if transaction.printer_issue_code:
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    transaction.printer_issue_code,
                )
            )
        if transaction.print_status != "not_started":
            if transaction.print_status == "submitted" and transaction.print_job_token:
                return json.dumps(
                    {
                        "status": "submitted",
                        "job_token": transaction.print_job_token,
                        "message": "The print job is already in progress.",
                        "completed": False,
                    }
                )
            return json.dumps(
                self._printer_attention_payload(transaction, "print_failed")
            )
        if transaction.document_path is None:
            return json.dumps({"error": "The transaction has no document to print."})
        try:
            status = self.printing.print_document(
                transaction.document_path,
                PrintOptions(
                    page_numbers=self._selected_print_pages,
                    orientation=self._print_orientation,
                    color_mode=self._print_color_mode,
                    job_token=str(transaction.session_id),
                ),
            )
        except PrinterIssueError as error:
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    error.issue_code,
                    str(error),
                )
            )
        except (HardwareError, OSError, RuntimeError, ValueError) as error:
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    "print_failed",
                    str(error),
                )
            )
        if status.status == "completed":
            transaction.print_status = "completed"
            self.transactions.transition(KioskState.COMPLETION)
            return json.dumps(
                {
                    "status": status.status,
                    "progress": status.progress,
                    "message": status.message,
                    "completed": True,
                }
            )
        if status.status == "submitted" and status.job_token:
            transaction.print_status = "submitted"
            transaction.print_job_token = status.job_token
            return json.dumps(
                {
                    "status": "submitted",
                    "progress": status.progress,
                    "message": status.message,
                    "job_token": status.job_token,
                    "completed": False,
                }
            )
        return json.dumps(
            self._printer_attention_payload(
                transaction,
                status.issue_code or "print_failed",
                status.message,
            )
        )

    @Slot(result=str)
    def printJobStatus(self) -> str:
        transaction = self.transactions.current
        if (
            transaction is None
            or transaction.state is not KioskState.PRINTING
            or transaction.print_status != "submitted"
            or transaction.print_job_token is None
        ):
            return json.dumps({"error": "There is no active print job to monitor."})
        try:
            status = self.printing.get_status(transaction.print_job_token)
        except PrinterIssueError as error:
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    error.issue_code,
                    str(error),
                )
            )
        except (HardwareError, OSError, RuntimeError, ValueError) as error:
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    "not_responding",
                    str(error),
                )
            )

        if status.status == "completed":
            transaction.print_status = "completed"
            self.transactions.transition(KioskState.COMPLETION)
            return json.dumps(
                {
                    "status": "completed",
                    "progress": 100,
                    "message": status.message,
                    "completed": True,
                }
            )
        if status.status == "attention_required":
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    status.issue_code or "general",
                    status.message,
                )
            )
        if status.status != "submitted":
            return json.dumps(
                self._printer_attention_payload(
                    transaction,
                    status.issue_code or "print_failed",
                    status.message,
                )
            )
        return json.dumps(
            {
                "status": status.status,
                "progress": status.progress,
                "message": status.message,
                "completed": False,
            }
        )

    @staticmethod
    def _printer_attention_payload(
        transaction: Transaction,
        issue_code: str,
        detail: str = "",
    ) -> dict[str, object]:
        transaction.print_status = "attention_required"
        transaction.printer_issue_code = issue_code
        if not transaction.printer_issue_logged:
            detail_message = detail or _PRINTER_ISSUE_MESSAGES.get(
                issue_code,
                _PRINTER_ISSUE_MESSAGES["general"],
            )
            logger.error(
                "Printer issue recorded_at=%s transaction_id=%s document=%s "
                "amount_due=%s amount_paid=%s job_token=%s issue=%s detail=%s",
                datetime.now().astimezone().isoformat(timespec="seconds"),
                transaction.session_id,
                transaction.document_name or "",
                transaction.amount_due,
                transaction.amount_received,
                transaction.print_job_token or "",
                issue_code,
                detail_message,
            )
            transaction.printer_issue_logged = True
        return {
            "status": "attention_required",
            "printer_attention_required": True,
            "issue_code": issue_code,
            "message": _PRINTER_ISSUE_MESSAGES.get(
                issue_code,
                _PRINTER_ISSUE_MESSAGES["general"],
            ),
            "completed": False,
        }

    @Slot(result=str)
    def finishTransaction(self) -> str:
        transaction = self.transactions.current
        if transaction is None or transaction.state is not KioskState.COMPLETION:
            return json.dumps({"error": "The print job has not completed."})
        if not transaction.sale_recorded:
            try:
                append_audit_event(
                    self.settings.temp_directory / "transactions.jsonl",
                    {
                        "event": "print_sale",
                        "transaction_id": str(transaction.session_id),
                        "document_name": transaction.document_name or "",
                        "source": self._summary_source or "",
                        "pages_printed": len(self._selected_print_pages),
                        "original_printing_cost": f"{transaction.original_printing_cost:.2f}",
                        "rounding_adjustment": f"{transaction.rounding_adjustment:.2f}",
                        "final_payable_amount": f"{transaction.amount_due:.2f}",
                        "amount_received": f"{transaction.amount_received:.2f}",
                    },
                )
                transaction.sale_recorded = True
            except OSError as error:
                logger.exception("Could not record completed print transaction")
                return json.dumps(
                    {
                        "error": (
                            "Printing finished, but the transaction could not be recorded: "
                            f"{error}"
                        )
                    }
                )
        if not transaction.csv_recorded:
            try:
                self.transaction_csv_logger.append_transaction(
                    transaction_id=transaction.session_id,
                    document_name=transaction.document_name or "",
                    total_pages=len(self._selected_print_pages),
                    print_mode=(
                        "Grayscale" if self._print_color_mode == "grayscale" else "Colored"
                    ),
                    total_amount=transaction.amount_due,
                    amount_paid=transaction.amount_received,
                    change_returned=Decimal("0.00"),
                )
                transaction.csv_recorded = True
            except OSError as error:
                logger.exception("Could not append completed print transaction to CSV")
                return json.dumps(
                    {
                        "error": (
                            "Printing finished, but the transaction could not be recorded: "
                            f"{error}"
                        )
                    }
                )
        cleanup_status = self._post_session_cleanup_status()
        if cleanup_status["bluetooth_cleanup_error"]:
            return json.dumps(
                {
                    "error": (
                        "Printing finished, but Bluetooth received files could not "
                        f"be removed: {cleanup_status['bluetooth_cleanup_error']}"
                    )
                }
            )
        self.payment_service.reset()
        self._clear_payment_view()
        self.transactions.reset()
        return json.dumps({"finished": True, **cleanup_status})

    @Slot(result=str)
    def checkPostSessionCleanup(self) -> str:
        cleanup_status = self._post_session_cleanup_status()
        return json.dumps(
            {
                **cleanup_status,
                "ready": not cleanup_status["usb_removal_required"]
                and not cleanup_status["bluetooth_cleanup_error"],
            }
        )

    @Slot(result=str)
    def expireInactiveSession(self) -> str:
        if self._scan_worker is not None:
            return json.dumps(
                {"error": "The document scan is still in progress. Please wait for it to finish."}
            )

        transaction = self.transactions.current
        if transaction is not None and transaction.state is KioskState.PRINTING:
            return json.dumps(
                {"error": "The confirmed print job must be submitted before leaving this screen."}
            )
        if transaction is not None and transaction.state is KioskState.COMPLETION:
            result = json.loads(self.finishTransaction())
            if result.get("finished"):
                return json.dumps(
                    {
                        "expired": True,
                        "returned_amount": "0.00",
                        "usb_removal_required": result["usb_removal_required"],
                        "usb_removal_error": result["usb_removal_error"],
                        "bluetooth_cleanup_error": result["bluetooth_cleanup_error"],
                    }
                )
            return json.dumps(result)
        if transaction is not None and transaction.state is KioskState.PAYMENT:
            try:
                event = self.payment.cancel()
            except (HardwareError, RuntimeError, ValueError) as error:
                logger.exception("Could not stop payment after kiosk inactivity")
                return json.dumps(
                    {
                        "error": (
                            "The kiosk could not safely stop payment. Please ask a "
                            f"kiosk attendant. Details: {error}"
                        )
                    }
                )
            returned_amount = f"{event.returned_amount:.2f}"
            message = (
                f"Session expired. ₱{event.returned_amount:.2f} was returned."
                if event.returned_amount > 0
                else event.message
            )
        else:
            returned_amount = "0.00"
            message = "Session expired due to inactivity."
            self.transactions.reset()

        self._clear_payment_view()
        return json.dumps(
            {
                "expired": True,
                "returned_amount": returned_amount,
                "message": message,
                **self._post_session_cleanup_status(),
            }
        )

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
        transaction = self.transactions.current
        moved_to_processing = False
        try:
            session = PDFPreviewSession(
                scanned_document.pdf_path,
                scanned_document.temporary_directory,
            )
            if transaction is None:
                self.selection.select("scan")
                transaction = self.transactions.require_active()
            if transaction.state is KioskState.RETRIEVAL:
                self.transactions.transition(KioskState.PRICE_PROCESSING)
                moved_to_processing = True
            elif transaction.state is not KioskState.PRICE_PROCESSING:
                raise ValueError("The transaction is not ready for scan pricing.")
            result = self.pricing.analyze(session.pdf_path, document_path=session.pdf_path)
            self._preview_session = session
            self._preview_token = uuid.uuid4().hex
            self._preview_source = "scan"
            self._summary_pages = result.page_results
            self._summary_source = "scan"
            self._summary_document_path = session.pdf_path
            self._set_default_print_options()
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
            if (
                moved_to_processing
                and transaction is not None
                and transaction.state is KioskState.PRICE_PROCESSING
            ):
                self.transactions.transition(KioskState.RETRIEVAL)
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

    def _payment_response(
        self,
        event: PaymentEvent | None = None,
        events: list[PaymentEvent] | None = None,
    ) -> str:
        transaction = self.transactions.require_active()
        snapshot = self.payment.snapshot()
        connection_status = self._payment_connection_payload()
        return json.dumps(
            {
                "active": transaction.state is KioskState.PAYMENT,
                "required_amount": f"{snapshot.required_amount:.2f}",
                "amount_inserted": f"{snapshot.amount_inserted:.2f}",
                "remaining_amount": f"{snapshot.remaining_amount:.2f}",
                "status": snapshot.status,
                "ready_to_confirm": snapshot.ready_to_confirm,
                "overpaid": snapshot.overpaid,
                "original_printing_cost": f"{transaction.original_printing_cost:.2f}",
                "rounding_adjustment": f"{transaction.rounding_adjustment:.2f}",
                "final_payable_amount": f"{transaction.amount_due:.2f}",
                "cash_return_supported": self.payment_service.supports_cash_return,
                "payment_system_available": connection_status["available"],
                "payment_system_message": connection_status["message"],
                "event": self._payment_event_payload(event) if event is not None else None,
                "events": [self._payment_event_payload(item) for item in events or []],
            }
        )

    @staticmethod
    def _payment_event_payload(event: PaymentEvent) -> dict[str, str]:
        return {
            "type": event.event_type.value,
            "status": event.status,
            "amount_received": f"{event.amount_received:.2f}",
            "amount": f"{event.amount:.2f}",
            "returned_amount": f"{event.returned_amount:.2f}",
            "message": event.message,
        }

    def _clear_payment_view(self) -> None:
        self.payment_idle_monitor.stop()
        self._close_document_preview()

    def _on_payment_timeout(self) -> None:
        transaction = self.transactions.current
        if (
            transaction is None
            or transaction.state not in {KioskState.PAYMENT, KioskState.PRICE_PROCESSING}
            or transaction.payment_status not in {"collecting", "ready", "ejected"}
        ):
            return
        try:
            event = self.payment.cancel()
        except (HardwareError, RuntimeError, ValueError) as error:
            logger.exception("Could not stop payment after inactivity timeout")
            self.paymentTimedOut.emit(
                json.dumps(
                    {
                        "returned_amount": "0.00",
                        "error": (
                            "Payment timed out, but the kiosk could not safely stop payment. "
                            f"Please ask kiosk staff. Details: {error}"
                        ),
                    }
                )
            )
            return

        self._clear_payment_view()
        cleanup_status = self._post_session_cleanup_status()
        self.paymentTimedOut.emit(
            json.dumps(
                {
                    "returned_amount": f"{event.returned_amount:.2f}",
                    "message": (
                        f"Payment timed out. ₱{event.returned_amount:.2f} was returned."
                        if event.returned_amount > 0
                        else event.message
                    ),
                    **cleanup_status,
                }
            )
        )

    def _close_document_preview(self) -> None:
        if self._preview_session is not None:
            self._preview_session.close()
        self._preview_session = None
        self._preview_token = None
        self._preview_source = None
        self._summary_pages = ()
        self._summary_source = None
        self._summary_document_path = None
        self._selected_print_pages = ()
        self._print_orientation = "portrait"
        self._print_color_mode = "color"

    def _set_default_print_options(self) -> None:
        self._selected_print_pages = tuple(page.page_number for page in self._summary_pages)
        self._print_orientation = "portrait"
        self._print_color_mode = "color"

    def _cleanup_bluetooth_received_files(self) -> None:
        directory = self.settings.uploads_directory
        self._close_document_preview()
        if not directory.exists():
            return
        files = tuple(
            path
            for path in directory.iterdir()
            if path.is_file()
            and not (path.name.startswith(".bluetooth-") and path.suffix == ".part")
        )
        failures = []
        for path in files:
            try:
                path.unlink(missing_ok=True)
            except OSError as error:
                failures.append(f"{path.name}: {error}")
        if failures:
            raise OSError("; ".join(failures))

    def _post_session_cleanup_status(self) -> dict[str, object]:
        bluetooth_cleanup_error = None
        try:
            self._cleanup_bluetooth_received_files()
        except OSError as error:
            logger.exception("Could not clean up Bluetooth received files")
            bluetooth_cleanup_error = str(error)

        usb_removal_error = None
        try:
            usb_removal_required = bool(self.usb.list_devices())
        except OSError as error:
            logger.exception("Could not check for connected USB drives")
            usb_removal_required = True
            usb_removal_error = str(error)

        return {
            "usb_removal_required": usb_removal_required,
            "usb_removal_error": usb_removal_error,
            "bluetooth_cleanup_error": bluetooth_cleanup_error,
        }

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
                    "original_total": f"{summary.original_total:.2f}",
                    "rounding_adjustment": f"{summary.rounding_adjustment:.2f}",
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
    def startBluetoothReceiver(self) -> str:
        self.bluetooth.start()
        return self.bluetooth.status

    @Slot(result=str)
    def stopBluetoothReceiver(self) -> str:
        self.bluetooth.stop()
        return self.bluetooth.status

    @Slot(result=str)
    def bluetoothReceiveDirectory(self) -> str:
        return str(self.settings.uploads_directory.resolve())

    @Slot(result=str)
    def restartBluetoothReceiver(self) -> str:
        try:
            self.bluetooth.restart()
        except HardwareError as error:
            logger.warning("Could not restart Bluetooth receiver: %s", error)
            return BLUETOOTH_ASSISTANCE_STATUS
        return self.bluetooth.status

    @Slot(str, result=str)
    def analyzeDocument(self, path_text: str) -> str:
        try:
            self.pricing.analyze(Path(path_text))
            return f"{self.transactions.require_active().amount_due:.2f}"
        except Exception as error:
            return f"ERROR:{error}"
