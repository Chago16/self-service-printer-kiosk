from dataclasses import dataclass
from decimal import Decimal

from app.document_processing.models import PageAnalysis


@dataclass(frozen=True)
class PricingResult:
    page_results: tuple[PageAnalysis, ...]
    amount_due: Decimal
