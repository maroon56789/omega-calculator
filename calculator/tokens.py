"""Token definitions produced by the tokenizer and consumed by the parser."""

from dataclasses import dataclass
from enum import Enum


class TokenType(Enum):
    """Categories of lexical tokens in a calculator expression."""

    NUMBER = "number"
    OPERATOR = "operator"
    LPAREN = "lparen"
    RPAREN = "rparen"
    EOF = "eof"


@dataclass(frozen=True, slots=True)
class Token:
    """A single lexical token and its position in the input.

    For operators, value is the key in OPERATORS (e.g. "u-"), which may
    differ from the original character. For EOF, value is "" and
    position equals the input length.
    """

    type: TokenType
    value: str
    position: int
