import math


def ceil_div(numerator: int, denominator: int) -> int:
    if denominator <= 0:
        raise ValueError("Denominator must be positive.")
    if numerator <= 0:
        return 0
    return math.ceil(numerator / denominator)


def round_currency(amount: float) -> float:
    return round(float(amount), 2)


def format_pkr(amount: float) -> str:
    return f"PKR {amount:,.2f}"