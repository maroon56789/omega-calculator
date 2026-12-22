"""Unit tests for the tokenizer."""

import pytest

from calculator.exceptions import CalculatorSyntaxError

from calculator.tokenizer import tokenize

from calculator.tokens import Token, TokenType


def test_simple_addition():
    assert tokenize("2+3") == [
        Token(TokenType.NUMBER, "2", 0),
        Token(TokenType.OPERATOR, "+", 1),
        Token(TokenType.NUMBER, "3", 2),
        Token(TokenType.EOF, "", 3),
    ]


@pytest.mark.parametrize("expression", ["7", "42", "3.5", "12.75", "100.0"])
def test_single_number(expression):
    assert tokenize(expression) == [
        Token(TokenType.NUMBER, expression, 0),
        Token(TokenType.EOF, "", len(expression)),
    ]


def test_multi_digit_number_followed_by_operator():
    assert tokenize("12.75*2") == [
        Token(TokenType.NUMBER, "12.75", 0),
        Token(TokenType.OPERATOR, "*", 5),
        Token(TokenType.NUMBER, "2", 6),
        Token(TokenType.EOF, "", 7),
    ]


def test_whitespace_and_tabs_are_skipped():
    assert tokenize(" 2 +\t3 ") == [
        Token(TokenType.NUMBER, "2", 1),
        Token(TokenType.OPERATOR, "+", 3),
        Token(TokenType.NUMBER, "3", 5),
        Token(TokenType.EOF, "", 7),
    ]


def test_parentheses():
    assert tokenize("(1)") == [
        Token(TokenType.LPAREN, "(", 0),
        Token(TokenType.NUMBER, "1", 1),
        Token(TokenType.RPAREN, ")", 2),
        Token(TokenType.EOF, "", 3),
    ]


def test_empty_expression_returns_only_eof():
    assert tokenize("") == [Token(TokenType.EOF, "", 0)]


@pytest.mark.parametrize("symbol", list("+-*/^%$&@"))
def test_binary_operators_are_recognized(symbol):
    assert tokenize(f"2{symbol}3")[1] == Token(TokenType.OPERATOR, symbol, 1)


@pytest.mark.parametrize("expression", [
    ".5",       # number must start with a digit
    "3.",       # decimal point must be followed by a digit
    "3.5.2",    # second decimal point
    "1e5",      # scientific notation is not supported
    "2a",       # letters
    "[3]",      # only round parentheses are allowed
    "2\u00b2",  # Unicode superscript two is not a digit
    "2\n3",     # only spaces and tabs count as whitespace
    "~~3",      # tilde cannot follow tilde
    "-~3",      # tilde cannot follow unary minus
    "2*-~3",    # tilde cannot follow sign minus
])
def test_invalid_input_raises_syntax_error(expression):
    with pytest.raises(CalculatorSyntaxError):
        tokenize(expression)


def _operator_keys(expression):
    return [token.value for token in tokenize(expression)
            if token.type is TokenType.OPERATOR]


@pytest.mark.parametrize("expression, expected", [
    ("-2", ["u-"]),
    ("--2^2", ["u-", "u-", "^"]),
    ("(-2)", ["u-"]),
    ("-5-3*5", ["u-", "-", "*"]),
    ("2-3", ["-"]),
    ("2--3", ["-", "s-"]),
    ("2---3", ["-", "s-", "s-"]),
    ("2+-2", ["+", "s-"]),
    ("2*-(3+4)", ["*", "s-", "+"]),
    ("(3+4)-2", ["+", "-"]),
    ("~-3", ["~", "s-"]),
    ("3!-1", ["!", "-"]),
    ("~(3+4)", ["~", "+"]),
    ("123#-1", ["#", "-"]),
])
def test_minus_classification(expression, expected):
    assert _operator_keys(expression) == expected
