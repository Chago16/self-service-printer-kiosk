from abc import ABC, abstractmethod


class BluetoothHardwareInterface(ABC):
    @abstractmethod
    async def discover_devices(self) -> list[str]:
        pass
