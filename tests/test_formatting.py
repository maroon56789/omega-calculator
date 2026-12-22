"""Unit tests for the shared decimal formatting."""

import pytest

from calculator.formatting import to_decimal_string


@pytest.mark.parametrize("value, expected", [
    (6.0, "6"),
    (5.5, "5.5"),
    (-3.0, "-3"),
    (0.1 + 0.2, "0.3"),
    (3.3 * 3 + 0.1, "10"),
    (1 / 3, "0.333333333333"),
    (0.0, "0"),
    (-0.0, "0"),
    (1e20, "1e+20"),
    (999999999999.0, "999999999999"),
])
def test_to_decimal_string(value, expected):
    assert to_decimal_string(value) == expected
