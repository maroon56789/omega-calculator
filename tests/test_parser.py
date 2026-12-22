"""Unit tests for the parser, using hand-built tokens (no tokenizer)."""

import pytest

from calculator.exceptions import CalculatorSyntaxError
from calculator.operators import OPERATORS, Associativity, Fixity, Operator
from calculator.parser import Parser
from calculator.tokens import Token, TokenType


def _tokens(*values):
    """Build a token list; operators are given by their registry key."""
    tokens = []
    for position, value in enumerate(values):
        if value == "(":
            kind = TokenType.LPAREN
        elif value == ")":
            kind = TokenType.RPAREN
        elif value[0] in "0123456789":
            kind = TokenType.NUMBER
        else:
            kind = TokenType.OPERATOR
        tokens.append(Token(kind, value, position))
    tokens.append(Token(TokenType.EOF, "", len(values)))
    return tokens


def _parse(*values):
    return Parser(_tokens(*values)).parse()


@pytest.mark.parametrize("values, expected", [
    (("7",), 7),
    (("2", "+", "3"), 5),
    (("2", "+", "3", "*", "4"), 14),        # precedence
    (("2", "*", "3", "+", "4"), 10),
    (("2", "^", "3", "^", "2"), 64),        # left associativity
    (("8", "-", "3", "-", "2"), 3),
    (("u-", "2", "^", "2"), -4),            # weak unary minus
    (("2", "+", "s-", "2", "^", "2"), 6),   # strong sign minus
    (("3", "!"), 6),                        # postfix
    (("~", "s-", "3", "!"), 6),             # equal precedence, left to right
    (("(", "2", "+", "3", ")", "*", "4"), 20),
    (("(", "(", "1", ")", ")"), 1),
])
def test_parse_valid(values, expected):
    assert _parse(*values) == pytest.approx(expected)


@pytest.mark.parametrize("values", [
    (),                     # empty
    ("(", ")"),             # empty parentheses
    ("2", "3"),             # missing operator
    ("2", "+"),             # missing right operand
    ("+", "2"),             # binary operator without left operand
    ("(", "2"),             # unclosed parenthesis
    ("2", ")"),             # unexpected closing parenthesis
    ("4", "~", "@", "3"),   # prefix operator where an operator is expected
])
def test_parse_syntax_error(values):
    with pytest.raises(CalculatorSyntaxError):
        _parse(*values)


def test_parsers_do_not_share_state():
    first = Parser(_tokens("2", "+", "3"))
    second = Parser(_tokens("4", "*", "5"))
    assert first.parse() == 5
    assert second.parse() == 20


def test_new_right_associative_operator(monkeypatch):
    """A new operator needs only a registry entry (Open/Closed)."""
    power_right = Operator(3, Fixity.BINARY, lambda a, b: a ** b,
                           Associativity.RIGHT)
    monkeypatch.setitem(OPERATORS, "R", power_right)
    assert _parse("2", "R", "3", "R", "2") == 512
