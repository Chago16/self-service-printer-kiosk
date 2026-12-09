from pathlib import Path

from PySide6.QtCore import QObject, Slot
from PySide6.QtWebChannel import QWebChannel

from app.config.settings import KioskSettings
from app.core.transaction.manager import TransactionManager
from app.modules.pricing.controller import PricingController
from app.modules.retrieval.usb.service import USBRetrievalService


class KioskBridge(QObject):
    def __init__(self, settings: KioskSettings) -> None:
        super().__init__()
        self.settings = settings
        self.channel = QWebChannel(self)
        self.transactions = TransactionManager()
        self.usb = USBRetrievalService(settings)
        self.pricing = PricingController(settings, self.transactions)
        self.channel.registerObject("kiosk", self)

    def attach_to(self, page: object) -> None:
        page.setWebChannel(self.channel)

    @Slot(result=list)
    def listUsbDocuments(self) -> list[str]:
        return [str(path) for path in self.usb.list_documents()]

    @Slot(str, result=str)
    def analyzeDocument(self, path_text: str) -> str:
        try:
            result = self.pricing.analyze(Path(path_text))
            return f"{result.amount_due:.2f}"
        except Exception as error:
            return f"ERROR:{error}"
