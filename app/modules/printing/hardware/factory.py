from app.modules.printing.hardware.interface import PrinterHardwareInterface
from app.modules.printing.hardware.mock import MockPrinterHardware
from app.modules.printing.hardware.windows import WindowsPrinterHardware


def create_printer_hardware(
    adapter: str,
    printer_name: str | None = None,
) -> PrinterHardwareInterface:
    if adapter == "mock":
        return MockPrinterHardware()
    if adapter == "windows":
        return WindowsPrinterHardware(printer_name)
    raise ValueError(f"Unknown printer adapter: {adapter}")
