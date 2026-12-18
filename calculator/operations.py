"""Operator definitions and the registry used by the parser."""

from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum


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
}