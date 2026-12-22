"""Unit tests for the operator registry."""

import pytest

from calculator.exceptions import CalculationOverflowError, MathDomainError
from calculator.operators import OPERATORS, Fixity


@pytest.mark.parametrize("symbol, a, b, expected", [
    ("+", 2, 3, 5),
    ("+", -2, 2, 0),
    ("+", 1.5, 2.25, 3.75),
    ("-", 2, 3, -1),       # spec
    ("-", 2, -3, 5),       # spec
    ("-", -5, -5, 0),
    ("*", 3, 2, 6),        # spec
    ("*", 2, -7, -14),     # spec
    ("*", 0.5, 4, 2),
    ("/", 8, 4, 2),
    ("/", 16, 4, 4),       # spec
    ("/", 1, 4, 0.25),
    ("^", 2, 3, 8),
    ("^", 8, 2, 64),       # spec
    ("^", 2, -2, 0.25),
    ("%", 8, 3, 2),        # spec
    ("%", 9, 3, 0),
    ("%", 7.5, 2, 1.5),
    ("$", 7, 2, 7),        # spec
    ("$", 2, 7, 7),
    ("$", -2, -5, -2),
    ("&", 7, 2, 2),
    ("&", 2, 7, 2),
    ("&", -2, -5, -5),
    ("@", 4, 2, 3),        # spec
    ("@", 7, 6, 6.5),      # spec
    ("@", -4, 4, 0),
])
def test_binary_operator(symbol, a, b, expected):
    operator = OPERATORS[symbol]
    assert operator.function(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("symbol, precedence", [
    ("+", 1),
    ("-", 1),
    ("*", 2),
    ("/", 2),
    ("^", 3),
    ("%", 4),
    ("$", 5),
    ("&", 5),
    ("@", 5),
])
def test_binary_operator_precedence(symbol, precedence):
    assert OPERATORS[symbol].precedence == precedence


@pytest.mark.parametrize("n, expected", [
    (0, 1), (1, 1), (3, 6), (5, 120), (3.0, 6),
])
def test_factorial(n, expected):
    assert OPERATORS["!"].function(n) == expected


@pytest.mark.parametrize("n", [-3, 2.5])
def test_factorial_domain_error(n):
    with pytest.raises(MathDomainError):
        OPERATORS["!"].function(n)


def test_factorial_overflow():
    with pytest.raises(CalculationOverflowError):
        OPERATORS["!"].function(171)


def test_tilde_negates():
    assert OPERATORS["~"].function(3) == -3


@pytest.mark.parametrize("n, expected", [
    (123, 6),
    (0, 0),
    (12.5, 8),
    (999999999999, 108),
    (0.1 + 0.2, 3),
])
def test_digit_sum(n, expected):
    assert OPERATORS["#"].function(n) == expected


@pytest.mark.parametrize("n", [-123, 1e20, 0.00001])
def test_digit_sum_domain_error(n):
    with pytest.raises(MathDomainError):
        OPERATORS["#"].function(n)


@pytest.mark.parametrize("key, precedence, fixity", [
    ("~", 6, Fixity.PREFIX),
    ("!", 6, Fixity.POSTFIX),
    ("#", 6, Fixity.POSTFIX),
    ("u-", 1, Fixity.PREFIX),
    ("s-", 7, Fixity.PREFIX),
])
def test_unary_operator_definitions(key, precedence, fixity):
    assert OPERATORS[key].precedence == precedence
    assert OPERATORS[key].fixity is fixity
