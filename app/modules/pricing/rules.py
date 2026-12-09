from decimal import Decimal, ROUND_HALF_UP
from enum import Enum
from math import isfinite


class PrintCategory(str, Enum):
    BW = "B&W"
    COLORED = "Colored"


BW_PAGE_PRICE = Decimal("2.00")
COLOR_MIN_PAGE_PRICE = Decimal("3.00")
COLOR_MAX_PAGE_PRICE = Decimal("7.00")
PRICE_CENT = Decimal("0.01")
PERCENT = Decimal("100")


def classify_color_coverage(coverage_percentage: float) -> PrintCategory:
    if not isfinite(coverage_percentage) or not 0 <= coverage_percentage <= 100:
        raise ValueError("Color coverage must be a finite percentage from 0 to 100.")
    return PrintCategory.BW if coverage_percentage == 0 else PrintCategory.COLORED


def price_for(coverage_percentage: float) -> Decimal:
    category = classify_color_coverage(coverage_percentage)
    if category is PrintCategory.BW:
        return BW_PAGE_PRICE

    coverage = Decimal(str(coverage_percentage))
    interpolated = COLOR_MIN_PAGE_PRICE + (
        coverage / PERCENT
    ) * (COLOR_MAX_PAGE_PRICE - COLOR_MIN_PAGE_PRICE)
    capped = min(max(interpolated, COLOR_MIN_PAGE_PRICE), COLOR_MAX_PAGE_PRICE)
    return capped.quantize(PRICE_CENT, rounding=ROUND_HALF_UP)
