from decimal import Decimal

from app.document_processing.models import PageAnalysis
from app.modules.pricing.models import PricingResult


def calculate_pricing(page_results: list[PageAnalysis]) -> PricingResult:
    total = sum((page.price for page in page_results), Decimal("0.00"))
    return PricingResult(page_results=tuple(page_results), amount_due=total)
