from app.core.errors.exceptions import HardwareError


class ScanRetrievalService:
    def scan_document(self) -> None:
        raise HardwareError("Scanner adapter is not configured.")
