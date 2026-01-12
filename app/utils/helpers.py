"""
General helper functions
"""
from typing import Optional
from decimal import Decimal


def format_currency(amount: Decimal, currency: str = "USD") -> str:
    """Format decimal amount as currency string"""
    return f"{currency} {amount:,.2f}"


def calculate_discount(price: Decimal, discount_percent: Decimal) -> Decimal:
    """Calculate discounted price"""
    discount_amount = price * (discount_percent / 100)
    return price - discount_amount


def truncate_string(text: str, max_length: int = 100) -> str:
    """Truncate string to max length with ellipsis"""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."
