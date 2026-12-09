from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtWidgets import QApplication

from app.config.settings import load_settings
from app.services.logging import configure_logging
from app.ui.main_window import KioskMainWindow


def create_application() -> QApplication:
    import sys

    configure_logging()
    settings = load_settings()
    app = QApplication(sys.argv)
    app.setApplicationName("Self-Service Printer Kiosk")

    window = KioskMainWindow(settings)
    app.aboutToQuit.connect(window.bridge.stop)
    window.resize(1280, 800)
    if settings.fullscreen:
        window.showFullScreen()
    else:
        window.show()

    app._kiosk_window = window
    return app

