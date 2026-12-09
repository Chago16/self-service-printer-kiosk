from pathlib import Path

from app.config.settings import KioskSettings
from app.core.transaction.manager import TransactionManager
from app.document_processing.pdf.analyzer import analyze_pdf
from app.document_processing.pdf.validator import validate_pdf_path
from app.modules.pricing.calculator import calculate_pricing
from app.modules.pricing.models import PricingResult


class PricingController:
    def __init__(self, settings: KioskSettings, transactions: TransactionManager) -> None:
        self.settings = settings
        self.transactions = transactions

    def analyze(self, path: Path) -> PricingResult:
        validate_pdf_path(path, self.settings.max_document_bytes, self.settings.supported_extensions)
        pages = analyze_pdf(
            path,
            render_dpi=self.settings.render_dpi,
            min_color_saturation=self.settings.min_color_saturation,
            min_color_value=self.settings.min_color_value,
        )
        result = calculate_pricing(pages)
        transaction = self.transactions.require_active()
        transaction.document_path = path
        transaction.document_name = path.name
        transaction.amount_due = result.amount_due
        return result
