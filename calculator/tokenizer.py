"""Lexical analyzer (tokenizer) for mathematical expressions."""

from calculator.exceptions import CalculatorSyntaxError
from calculator.operators import OPERATORS, Fixity
from calculator.tokens import Token, TokenType

_DIGITS = "0123456789"
_WHITESPACE = " \t"
_PARENTHESES = {
    "(": TokenType.LPAREN,
    ")": TokenType.RPAREN,
}


def _minus_key(tokens: list[Token]) -> str:
    """Return the registry key for a '-' based on the preceding token."""
    if not tokens:
        return "u-"
    last = tokens[-1]
    if last.type in (TokenType.NUMBER, TokenType.RPAREN):
        return "-"
    if last.type is TokenType.LPAREN or last.value == "u-":
        return "u-"
    if OPERATORS[last.value].fixity is Fixity.POSTFIX:
        return "-"
    return "s-"


def _check_prefix_chain(tokens: list[Token], key: str, index: int) -> None:
    """Reject an operator that may not follow a prefix operator."""
    if OPERATORS[key].can_follow_prefix or not tokens:
        return
    last = tokens[-1]
    if (last.type is TokenType.OPERATOR
            and OPERATORS[last.value].fixity is Fixity.PREFIX):
        raise CalculatorSyntaxError(
            f"Operator at position {index} cannot follow a prefix operator"
        )


def _read_number(expression: str, start: int) -> tuple[Token, int]:
    """Read a numeric literal from `start` and return (Token, next_index)."""
    index = start
    length = len(expression)

    while index < length and expression[index] in _DIGITS:
        index += 1

    if index < length and expression[index] == ".":
        index += 1
        if index >= length or expression[index] not in _DIGITS:
            text = expression[start:index]
            raise CalculatorSyntaxError(
                f"Invalid number {text!r} at position {start}"
            )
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

        if char in _PARENTHESES:
            tokens.append(Token(_PARENTHESES[char], char, index))
            index += 1
            continue

        if char in OPERATORS:
            key = _minus_key(tokens) if char == "-" else char
            _check_prefix_chain(tokens, key, index)
            tokens.append(Token(TokenType.OPERATOR, key, index))
            index += 1
            continue

        raise CalculatorSyntaxError(
            f"Unexpected character {char!r} at position {index}"
        )

    tokens.append(Token(TokenType.EOF, "", len(expression)))
    return tokens
