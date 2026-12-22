"""Integration tests: expression string in, result or error out.

The groups follow part B of the assignment: simple expressions (every
operator and all three kinds of minus), the examples from the spec,
complex expressions of at least 20 characters, and invalid input.
"""

import pytest

from calculator.evaluator import evaluate
from calculator.exceptions import (
    CalculationOverflowError,
    CalculatorError,
    CalculatorSyntaxError,
    DivisionByZeroError,
    MathDomainError,
)

SIMPLE = [
    ("2+3", 5),
    ("7-2", 5),
    ("3*4", 12),
    ("8/2", 4),
    ("2^3", 8),
    ("7%3", 1),
    ("7$2", 7),
    ("7&2", 2),
    ("4@2", 3),
    ("~3", -3),
    ("3!", 6),
    ("123#", 6),
    ("-2^2", -4),       # unary minus
    ("2-3", -1),        # subtraction minus
    ("2*-3", -6),       # sign minus
    ("2--3", 5),        # subtraction followed by sign minus
    (" 2 +\t3 ", 5),    # spaces and tabs
]

SPEC_EXAMPLES = [
    ("2+3*5", 17),
    ("3!@7", 6.5),
    ("2^3^2", 64),
    ("2*8/4", 4),
    ("--2^2", 4),
    ("-3!", -6),
    ("2+-2", 0),
    ("2+--3", 5),
    ("2+---3", -1),
    ("2--2", 4),
    ("2---2", 0),
    ("2^-3", 0.125),
    ("2*-(3+4)", -14),
    ("2+-(3+4)", -5),
    ("2--(3+4)", 9),
    ("2+--(3+4)", 9),
    ("(-2^2)", -4),
    ("2+(-2)^2", 6),
    ("2*(-3)^2", 18),
    ("~-3!", 6),
    ("3+~-3", 6),
    ("2---3!", -4),
    ("~-3", 3),
    ("~--3", -3),
    ("-5-3*5", -20),
]

COMPLEX = [
    ("2 + --(3 + 4) * 2^2 - 6 / 3", 28),
    ("((2 + 3) * 4) - (6 / 2) + 5^2", 42),
    ("10 + 2 * (3 + 4) - (8 % 3)^2", 20),
    ("2 + (-2)^2 * (3 + 1)", 18),
    ("(5$3) * (2&9) + (4@8) - 1", 15),
    ("3! + 4! - (2^3)! / 8!", 29),
    ("~(3 + 4) * -2 + 10 % 4", 16),
    ("-(2 + 3)^2 + 100 / 4", 0),
    ("\t(1.5 + 2.5) * 3 - 0.5 @ 1.5", 11),
    ("123# + 45# * 2 - 6#!", -696),
    ("2^3^2 - 8 * 8 + 7$5$9", 9),
    ("((((1 + 2) * 3) - 4) / 5) ^ 2", 1),
    ("3 + ~-3 * 2 - 2---3!", 1),
    ("(7 & 3 $ 5) @ (10 % 3 + 1)", 3.5),
    ("1000 / 10 / 10 / 10 * 2^-1", 0.5),
    ("--(4!) / ((3 + 3) * 2) @ 0", 4),
    ("  0.1 + 0.2 + (0.1 + 0.2)#  ", 3.3),
    ("2 * (3 + (4 * (5 - (6 / 2))))", 22),
    ("5! / 5 % 7 + 3 & 1 - 2", 23),
    ("~2 ^ 2 + -(-3) * (2 @ 4)", 13),
]

INVALID = [
    ("", CalculatorSyntaxError),
    ("   \t  ", CalculatorSyntaxError),
    ("abc", CalculatorSyntaxError),
    ("+2", CalculatorSyntaxError),
    ("2++2", CalculatorSyntaxError),
    ("2-+2", CalculatorSyntaxError),
    ("3*^2", CalculatorSyntaxError),
    ("-~3", CalculatorSyntaxError),
    ("--~3", CalculatorSyntaxError),
    ("~~3", CalculatorSyntaxError),
    ("~-~3", CalculatorSyntaxError),
    ("4~@3", CalculatorSyntaxError),
    ("()", CalculatorSyntaxError),
    ("2+[3]", CalculatorSyntaxError),
    ("2 3", CalculatorSyntaxError),
    ("(3", CalculatorSyntaxError),
    ("(1))", CalculatorSyntaxError),
    ("3.5.2", CalculatorSyntaxError),
    ("2--3!", MathDomainError),
    ("~--3!", MathDomainError),
    ("(-3)!", MathDomainError),
    ("2.5!", MathDomainError),
    ("(-123)#", MathDomainError),
    ("(10^20)#", MathDomainError),
    ("(-8)^0.5", MathDomainError),
    ("2/0", DivisionByZeroError),
    ("5%0", DivisionByZeroError),
    ("0^-1", DivisionByZeroError),
    ("171!", CalculationOverflowError),
    ("170!*170!", CalculationOverflowError),
    ("10^1000", CalculationOverflowError),
    ("9" * 400, CalculationOverflowError),
    ("(" * 3000 + "1" + ")" * 3000, CalculatorError),
]


@pytest.mark.parametrize("expression, expected", SIMPLE)
def test_simple_expressions(expression, expected):
    assert evaluate(expression) == pytest.approx(expected)


@pytest.mark.parametrize("expression, expected", SPEC_EXAMPLES)
def test_spec_examples(expression, expected):
    assert evaluate(expression) == pytest.approx(expected)


@pytest.mark.parametrize("expression, expected", COMPLEX)
def test_complex_expressions(expression, expected):
    assert len(expression) >= 20
    assert evaluate(expression) == pytest.approx(expected)


@pytest.mark.parametrize("expression, error", INVALID)
def test_invalid_expressions(expression, error):
    with pytest.raises(error):
        evaluate(expression)
