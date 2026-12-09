from app.modules.payment.hardware.interface import PaymentHardwareInterface
from app.modules.payment.hardware.mock import MockPaymentHardware


def create_payment_hardware(adapter: str) -> PaymentHardwareInterface:
    if adapter == "mock":
        return MockPaymentHardware()
    raise ValueError(f"Unknown payment adapter: {adapter}")
