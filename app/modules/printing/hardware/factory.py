from app.modules.printing.hardware.interface import PrinterHardwareInterface
from app.modules.printing.hardware.mock import MockPrinterHardware


def create_printer_hardware(adapter: str) -> PrinterHardwareInterface:
    if adapter == "mock":
        return MockPrinterHardware()
    raise ValueError(f"Unknown printer adapter: {adapter}")
