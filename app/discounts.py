"""Discount calculation helpers."""


def calculate_discount(price: float, percent: float) -> float:
    """Return discounted price rounded to 2 decimals, validating inputs."""
    if price < 0:
        raise ValueError("Price must be non-negative.")
    if not 0 <= percent <= 100:
        raise ValueError("Discount percent must be between 0 and 100.")
    return round(price * (1.0 - percent / 100.0), 2)
