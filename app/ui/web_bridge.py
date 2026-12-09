from pathlib import Path

from PySide6.QtCore import QObject, Slot
from PySide6.QtWebChannel import QWebChannel

from app.config.settings import KioskSettings
from app.core.errors.exceptions import HardwareError
from app.core.transaction.manager import TransactionManager
from app.modules.pricing.controller import PricingController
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
        self.usb = USBRetrievalService(settings)
        self.bluetooth = BluetoothRetrievalService(settings)
        self.pricing = PricingController(settings, self.transactions)
        self.channel.registerObject("kiosk", self)
        self.bluetooth.start()

    def attach_to(self, page: object) -> None:
        page.setWebChannel(self.channel)

    def stop(self) -> None:
        self.bluetooth.stop()

    @Slot(result=list)
    def listUsbDocuments(self) -> list[str]:
        return [str(path) for path in self.usb.list_documents()]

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
