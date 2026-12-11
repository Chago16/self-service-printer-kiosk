from app.modules.payment.hardware.esp32_coin import Esp32CoinPaymentHardware
from app.modules.payment.hardware.interface import PaymentHardwareInterface
from app.modules.payment.hardware.mock import MockPaymentHardware


def create_payment_hardware(
    adapter: str,
    coin_reader_port: str = "COM3",
    coin_reader_baudrate: int = 115200,
) -> PaymentHardwareInterface:
    if adapter == "esp32":
        return Esp32CoinPaymentHardware(coin_reader_port, coin_reader_baudrate)
    if adapter == "mock":
        return MockPaymentHardware()
    raise ValueError(f"Unknown payment adapter: {adapter}")
