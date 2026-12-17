import pytest

from calculator.evaluator import evaluate
from calculator.exceptions import CalculatorError


@pytest.mark.parametrize("expression, expected", [
    ("7$2", 7),
    ("4@2", 3),
    ("2^3^2", 64),
    ("2+-2", 0),
    ("-2^2", -4),
    ("((2+3)*4)-(6/2)+5^2", 42),
])
def test_valid_expressions(expression, expected):
    assert evaluate(expression) == pytest.approx(expected)


@pytest.mark.parametrize("expression", [
    "+2",
    "2++2",
    "3*^2",
    "2/0",
    "",
    "   \t  ",
])
def test_invalid_expressions(expression):
    with pytest.raises(CalculatorError):
        evaluate(expression)
