from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class PageAnalysis:
    page_number: int
    color_coverage: float
    category: str
    price: Decimal
