import re
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from decimal import Decimal

from app.document_processing.models import PageAnalysis
from app.modules.pricing.calculator import calculate_pricing
from app.modules.pricing.rounding import round_to_nearest_half_peso
from app.modules.pricing.rules import PrintCategory, classify_color_coverage, price_for

_COLOR_TIERS = (
    ("₱3.00–₱3.99", Decimal("3.00"), Decimal("4.00")),
    ("₱4.00–₱4.99", Decimal("4.00"), Decimal("5.00")),
    ("₱5.00–₱5.99", Decimal("5.00"), Decimal("6.00")),
    ("₱6.00–₱7.00", Decimal("6.00"), Decimal("7.00")),
)


@dataclass(frozen=True)
class PricingPageQuote:
    page_number: int
    color_coverage: float
    detected_category: str
    pricing_category: str
    price: Decimal
    page_width: float
    page_height: float
    active: bool


@dataclass(frozen=True)
class ColorTierSubtotal:
    label: str
    page_count: int
    subtotal: Decimal


@dataclass(frozen=True)
class PricingSummary:
    pages: tuple[PricingPageQuote, ...]
    total_active_pages: int
    black_pages: int
    colored_pages: int
    black_subtotal: Decimal
    color_subtotal: Decimal
    color_tiers: tuple[ColorTierSubtotal, ...]
    original_total: Decimal
    rounding_adjustment: Decimal
    grand_total: Decimal


def parse_page_range(value: str, page_count: int) -> set[int]:
    if page_count < 1:
        raise ValueError("This document has no pages to select.")
    if not value.strip():
        raise ValueError("Enter a page range, for example 1-3, 5.")

    selected: set[int] = set()
    for item in value.split(","):
        match = re.fullmatch(r"\s*(\d+)(?:\s*-\s*(\d+))?\s*", item)
        if match is None:
            raise ValueError("Use page numbers and ranges such as 1-3, 5.")
        start = int(match.group(1))
        end = int(match.group(2) or start)
        if start < 1 or end > page_count:
            raise ValueError(f"Page numbers must be between 1 and {page_count}.")
        if start > end:
            raise ValueError("Page ranges must be in ascending order.")
        selected.update(range(start, end + 1))

    if not selected:
        raise ValueError("Select at least one page.")
    return selected


def build_pricing_summary(
    page_results: Sequence[PageAnalysis],
    selected_page_numbers: Iterable[int],
    color_mode: str,
) -> PricingSummary:
    if color_mode not in {"color", "grayscale"}:
        raise ValueError("Choose Color or Grayscale mode.")
    if not page_results:
        raise ValueError("This document has no pages to price.")

    selected = set(selected_page_numbers)
    if not selected:
        raise ValueError("Select at least one page.")
    available_pages = {page.page_number for page in page_results}
    if selected - available_pages:
        raise ValueError("A selected page is outside this document.")

    page_quotes: list[PricingPageQuote] = []
    active_priced_pages: list[PageAnalysis] = []
    black_subtotal = Decimal("0.00")
    color_subtotal = Decimal("0.00")
    tier_counts = [0] * len(_COLOR_TIERS)
    tier_subtotals = [Decimal("0.00")] * len(_COLOR_TIERS)
    black_pages = 0
    colored_pages = 0

    for page in page_results:
        coverage = 0.0 if color_mode == "grayscale" else page.color_coverage
        category = classify_color_coverage(coverage)
        price = price_for(coverage)
        active = page.page_number in selected
        page_quotes.append(
            PricingPageQuote(
                page_number=page.page_number,
                color_coverage=page.color_coverage,
                detected_category=page.category,
                pricing_category=category.value,
                price=price,
                page_width=page.page_width,
                page_height=page.page_height,
                active=active,
            )
        )

        if not active:
            continue
        active_priced_pages.append(
            PageAnalysis(
                page_number=page.page_number,
                color_coverage=page.color_coverage,
                category=category.value,
                price=price,
                page_width=page.page_width,
                page_height=page.page_height,
            )
        )
        if category is PrintCategory.BW:
            black_pages += 1
            black_subtotal += price
            continue

        colored_pages += 1
        color_subtotal += price
        tier_index = next(
            (
                index
                for index, (_, lower, upper) in enumerate(_COLOR_TIERS)
                if lower <= price < upper or index == len(_COLOR_TIERS) - 1 and price == upper
            ),
            len(_COLOR_TIERS) - 1,
        )
        tier_counts[tier_index] += 1
        tier_subtotals[tier_index] += price

    original_total = calculate_pricing(active_priced_pages).amount_due
    grand_total = round_to_nearest_half_peso(original_total)
    return PricingSummary(
        pages=tuple(page_quotes),
        total_active_pages=len(active_priced_pages),
        black_pages=black_pages,
        colored_pages=colored_pages,
        black_subtotal=black_subtotal,
        color_subtotal=color_subtotal,
        color_tiers=tuple(
            ColorTierSubtotal(label, count, subtotal)
            for (label, _, _), count, subtotal in zip(
                _COLOR_TIERS,
                tier_counts,
                tier_subtotals,
                strict=True,
            )
        ),
        original_total=original_total,
        rounding_adjustment=grand_total - original_total,
        grand_total=grand_total,
    )
