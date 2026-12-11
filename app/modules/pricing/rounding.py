from decimal import ROUND_HALF_UP, Decimal

HALF_PESO = Decimal("0.50")


def round_to_nearest_half_peso(amount: Decimal) -> Decimal:
    if amount < 0:
        raise ValueError("The payable amount cannot be negative.")
    half_pesos = (amount / HALF_PESO).quantize(Decimal(1), rounding=ROUND_HALF_UP)
    return half_pesos * HALF_PESO
