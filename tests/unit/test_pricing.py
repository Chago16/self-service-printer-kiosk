from decimal import Decimal
from unittest.mock import Mock

import pytest

from app.config.settings import KioskSettings
from app.core.state_machine.states import KioskState
from app.core.transaction.manager import TransactionManager
from app.document_processing.models import PageAnalysis
from app.modules.payment.controller import PaymentController
from app.modules.pricing.controller import PricingController
from app.modules.pricing.rounding import round_to_nearest_half_peso
from app.modules.pricing.rules import PrintCategory, classify_color_coverage, price_for
from app.modules.pricing.summary import build_pricing_summary, parse_page_range


def test_black_and_white_page_price() -> None:
    assert classify_color_coverage(0) is PrintCategory.BW
    assert price_for(0) == Decimal("2.00")


def test_colored_page_is_capped_at_maximum() -> None:
    assert classify_color_coverage(100) is PrintCategory.COLORED
    assert price_for(100) == Decimal("7.00")


def test_invalid_coverage_is_rejected() -> None:
    try:
        classify_color_coverage(-1)
    except ValueError:
        return
    raise AssertionError("Invalid coverage must raise ValueError")


@pytest.mark.parametrize(
    ("page_range", "expected"),
    [
        ("1-3, 5", {1, 2, 3, 5}),
        ("2, 2-4", {2, 3, 4}),
        (" 1 - 2 ", {1, 2}),
    ],
)
def test_parse_page_ranges(page_range: str, expected: set[int]) -> None:
    assert parse_page_range(page_range, 5) == expected


@pytest.mark.parametrize(
    ("page_range", "page_count", "message"),
    [
        ("", 5, "Enter a page range"),
        ("0, 2", 5, "between 1 and 5"),
        ("4-2", 5, "ascending order"),
        ("1-6", 5, "between 1 and 5"),
        ("1,,3", 5, "page numbers and ranges"),
        ("1", 0, "no pages"),
    ],
)
def test_rejects_invalid_page_ranges(page_range: str, page_count: int, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        parse_page_range(page_range, page_count)


def test_pricing_summary_reuses_dynamic_pricing_for_selected_pages() -> None:
    pages = [
        PageAnalysis(1, 0, PrintCategory.BW.value, Decimal("2.00"), 612, 792),
        PageAnalysis(2, 50, PrintCategory.COLORED.value, Decimal("5.00"), 612, 792),
        PageAnalysis(3, 100, PrintCategory.COLORED.value, Decimal("7.00"), 792, 612),
    ]

    summary = build_pricing_summary(pages, {2, 3}, "color")

    assert summary.total_active_pages == 2
    assert summary.black_pages == 0
    assert summary.colored_pages == 2
    assert summary.black_subtotal == Decimal("0.00")
    assert summary.color_subtotal == Decimal("12.00")
    assert summary.grand_total == Decimal("12.00")
    assert summary.pages[0].active is False
    assert summary.color_tiers[2].page_count == 1
    assert summary.color_tiers[2].subtotal == Decimal("5.00")
    assert summary.color_tiers[3].subtotal == Decimal("7.00")


def test_grayscale_mode_prices_selected_pages_as_black_only() -> None:
    pages = [
        PageAnalysis(1, 0, PrintCategory.BW.value, Decimal("2.00")),
        PageAnalysis(2, 50, PrintCategory.COLORED.value, Decimal("5.00")),
    ]

    summary = build_pricing_summary(pages, {1, 2}, "grayscale")

    assert summary.black_pages == 2
    assert summary.colored_pages == 0
    assert summary.black_subtotal == Decimal("4.00")
    assert summary.color_subtotal == Decimal("0.00")
    assert summary.grand_total == Decimal("4.00")
    assert summary.pages[1].color_coverage == 50
    assert summary.pages[1].detected_category == PrintCategory.COLORED.value
    assert summary.pages[1].pricing_category == PrintCategory.BW.value
    assert summary.pages[1].price == Decimal("2.00")


def test_pricing_summary_rejects_empty_or_out_of_range_selection() -> None:
    pages = [PageAnalysis(1, 0, PrintCategory.BW.value, Decimal("2.00"))]

    with pytest.raises(ValueError, match="at least one page"):
        build_pricing_summary(pages, set(), "color")
    with pytest.raises(ValueError, match="outside this document"):
        build_pricing_summary(pages, {2}, "color")


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        ("10.01", "10.00"),
        ("10.24", "10.00"),
        ("10.25", "10.50"),
        ("10.49", "10.50"),
        ("10.50", "10.50"),
        ("10.75", "11.00"),
    ],
)
def test_round_to_nearest_half_peso_uses_half_up(
    amount: str,
    expected: str,
) -> None:
    assert round_to_nearest_half_peso(Decimal(amount)) == Decimal(expected)


def test_pricing_rounds_selected_total_and_payment_uses_the_payable_amount() -> None:
    pages = [
        PageAnalysis(1, 31.25, PrintCategory.COLORED.value, Decimal("4.25")),
        PageAnalysis(2, 75, PrintCategory.COLORED.value, Decimal("6.00")),
    ]
    transactions = TransactionManager()
    transaction = transactions.create()
    pricing = PricingController(KioskSettings(), transactions)

    summary = pricing.quote(pages, {1, 2}, "color")

    assert summary.original_total == Decimal("10.25")
    assert summary.rounding_adjustment == Decimal("0.25")
    assert summary.grand_total == Decimal("10.50")
    assert transaction.original_printing_cost == Decimal("10.25")
    assert transaction.rounding_adjustment == Decimal("0.25")
    assert transaction.amount_due == Decimal("10.50")

    transactions.transition(KioskState.RETRIEVAL)
    transactions.transition(KioskState.PRICE_PROCESSING)
    payment_service = Mock()
    PaymentController(transactions, payment_service).start()

    payment_service.start.assert_called_once_with(Decimal("10.50"))
