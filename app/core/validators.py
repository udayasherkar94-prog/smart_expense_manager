
from decimal import Decimal, InvalidOperation


def validate_string(value, field_name):
    """Validate that a value is a non-empty string."""

    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} cannot be empty")

    return value.strip()


def validate_decimal(value, field_name, allow_zero=False):
    """Convert a value into Decimal and validate it."""

    try:
        value = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise ValueError(f"{field_name} must be a valid number")

    if not value.is_finite():
        raise ValueError(f"{field_name} must be finite")

    if allow_zero:
        if value < 0:
            raise ValueError(f"{field_name} cannot be negative")
    else:
        if value <= 0:
            raise ValueError(f"{field_name} must be greater than zero")

    return value
