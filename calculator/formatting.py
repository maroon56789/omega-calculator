"""Decimal representation of numbers, shared by output and digit sum."""

SIGNIFICANT_DIGITS = 12
_FORMAT_SPEC = f".{SIGNIFICANT_DIGITS}g"


def to_decimal_string(value: float) -> str:
    """Return value rounded to SIGNIFICANT_DIGITS significant digits.

    Hides binary floating-point noise (0.1 + 0.2 becomes "0.3") and
    never returns "-0". Very large or small values use scientific
    notation, e.g. "1e+20".
    """
    if value == 0:
        return "0"
    return format(value, _FORMAT_SPEC)
