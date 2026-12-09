from PySide6.QtCore import QObject, QTimer, Signal


class IdleMonitor(QObject):
    idle = Signal()

    def __init__(self, timeout_seconds: int) -> None:
        super().__init__()
        self.timer = QTimer(self)
        self.timer.setInterval(timeout_seconds * 1000)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.idle.emit)

    def start(self) -> None:
        self.timer.start()

    def reset(self) -> None:
        self.timer.start()

    def stop(self) -> None:
        self.timer.stop()
