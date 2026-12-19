"""Lexical analyzer (tokenizer) for mathematical expressions."""

from calculator.exceptions import CalculatorSyntaxError
from calculator.operators import OPERATORS
from calculator.tokens import Token, TokenType

_DIGITS = "0123456789"
_WHITESPACE = " \t"


def _read_number(expression: str, start: int) -> tuple[Token, int]:
    """Read a numeric literal from `start` and return (Token, next_index)."""
    index = start
    length = len(expression)

    while index < length and expression[index] in _DIGITS:
        index += 1

    if index < length and expression[index] == ".":
        index += 1
        if index >= length or expression[index] not in _DIGITS:
            raise CalculatorSyntaxError(f"Invalid number at position {start}")
        while index < length and expression[index] in _DIGITS:
            index += 1

    return Token(TokenType.NUMBER, expression[start:index], start), index


def tokenize(expression: str) -> list[Token]:
    """Convert a mathematical expression string into a sequence of tokens."""
    index = 0
    tokens: list[Token] = []

    while index < len(expression):
        char = expression[index]

        if char in _WHITESPACE:
            index += 1
            continue

        if char in _DIGITS:
            token, index = _read_number(expression, index)
            tokens.append(token)
            continue

        if char == "(":
            tokens.append(Token(TokenType.LPAREN, char, index))
            index += 1
            continue

        if char == ")":
            tokens.append(Token(TokenType.RPAREN, char, index))
            index += 1
            continue

        if char in OPERATORS:
            tokens.append(Token(TokenType.OPERATOR, char, index))
            index += 1
            continue

        raise CalculatorSyntaxError(
            f"Unexpected character {char!r} at position {index}"
        )

    tokens.append(Token(TokenType.EOF, "", len(expression)))
    return tokens
