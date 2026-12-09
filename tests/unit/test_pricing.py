from decimal import Decimal

from app.modules.pricing.rules import PrintCategory, classify_color_coverage, price_for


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
