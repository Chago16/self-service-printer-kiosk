from PySide6.QtCore import QUrl
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import QMainWindow

from app.config.settings import KioskSettings
from app.ui.web_bridge import KioskBridge


class KioskMainWindow(QMainWindow):
    def __init__(self, settings: KioskSettings) -> None:
        super().__init__()
        self.settings = settings
        self.setWindowTitle("Self-Service Printer Kiosk")

        self.web = QWebEngineView(self)
        self.bridge = KioskBridge(settings)
        self.web.page().setWebChannel(self.bridge.channel)
        self.bridge.attach_to(self.web.page())
        self.setCentralWidget(self.web)

        from pathlib import Path

        index = (Path(__file__).parent / "templates" / "index.html").resolve()
        self.web.setUrl(QUrl.fromLocalFile(str(index)))
