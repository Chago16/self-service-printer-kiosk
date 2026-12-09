from app.config.settings import KioskSettings
from app.core.transaction.manager import TransactionManager
from app.modules.pricing.controller import PricingController


def test_pricing_controller_requires_existing_pdf(tmp_path) -> None:
    settings = KioskSettings(temp_directory=tmp_path)
    transactions = TransactionManager()
    transactions.create()
    controller = PricingController(settings, transactions)

    missing = tmp_path / "missing.pdf"
    try:
        controller.analyze(missing)
    except ValueError:
        return
    raise AssertionError("Missing document must raise ValueError")
