from app.core.errors.exceptions import HardwareError


class BluetoothRetrievalService:
    async def discover_and_receive(self) -> None:
        raise HardwareError("Bluetooth adapter is not configured.")
