from abc import ABC, abstractmethod
from pathlib import Path


class USBHardwareInterface(ABC):
    @abstractmethod
    def list_devices(self) -> list[Path]:
        pass

    @abstractmethod
    def get_volume_label(self, root: Path) -> str:
        pass
