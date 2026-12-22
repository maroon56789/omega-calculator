"""Operator definitions and the registry used by the parser."""

from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum

from calculator.exceptions import CalculationOverflowError, MathDomainError
from calculator.formatting import to_decimal_string


class Fixity(Enum):
    """Where an operator stands relative to its operands."""

    BINARY = "binary"
    PREFIX = "prefix"
    POSTFIX = "postfix"


class Associativity(Enum):
    """Evaluation order for operators with equal precedence."""

    LEFT = "left"
    RIGHT = "right"


@dataclass(frozen=True)
class Operator:
    """Describe a single calculator operator."""

    precedence: int
    fixity: Fixity
    function: Callable[..., float]
    associativity: Associativity = Associativity.LEFT
    can_follow_prefix: bool = True


_MAX_FACTORIAL = 170


def _factorial(n: float) -> float:
    """Return n! for a non-negative integer n."""
    if n < 0 or n != int(n):
        raise MathDomainError(f"Factorial is undefined for {n}")
    if n > _MAX_FACTORIAL:
        raise CalculationOverflowError(f"Factorial of {n} is too large")
    result = 1
    for k in range(2, int(n) + 1):
        result *= k
    return float(result)


def _digit_sum(n: float) -> float:
    """Return the sum of the decimal digits of a non-negative number."""
    if n < 0:
        raise MathDomainError(f"Digit sum is undefined for {n}")
    text = to_decimal_string(n)
    if "e" in text:
        raise MathDomainError(f"Digit sum is undefined for {text}")
    return float(sum(int(char) for char in text if char != "."))


OPERATORS = {
    "+": Operator(1, Fixity.BINARY, lambda a, b: a + b),
    "-": Operator(1, Fixity.BINARY, lambda a, b: a - b),
    "*": Operator(2, Fixity.BINARY, lambda a, b: a * b),
    "/": Operator(2, Fixity.BINARY, lambda a, b: a / b),
    "^": Operator(3, Fixity.BINARY, lambda a, b: a ** b),
    "%": Operator(4, Fixity.BINARY, lambda a, b: a % b),
    "$": Operator(5, Fixity.BINARY, max),
    "&": Operator(5, Fixity.BINARY, min),
    "@": Operator(5, Fixity.BINARY, lambda a, b: (a + b) / 2),
    "~": Operator(6, Fixity.PREFIX, lambda a: -a, can_follow_prefix=False),
    "!": Operator(6, Fixity.POSTFIX, _factorial),
    "#": Operator(6, Fixity.POSTFIX, _digit_sum),
    # Internal keys produced by the tokenizer; never typed by the user.
    "u-": Operator(1, Fixity.PREFIX, lambda a: -a),
    "s-": Operator(7, Fixity.PREFIX, lambda a: -a),
}
