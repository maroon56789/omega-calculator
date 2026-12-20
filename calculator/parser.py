"""Precedence-climbing parser that evaluates a list of tokens."""
import operator

from calculator.exceptions import (
    CalculationOverflowError,
    CalculatorSyntaxError,
    DivisionByZeroError,
    MathDomainError,
)
from calculator.operators import OPERATORS, Associativity, Fixity, Operator
from calculator.tokens import Token, TokenType

_INFINITY = float("inf")


def _apply(operator: Operator, *operands: float) -> float:
    """Run an operator's function and translate Python errors."""
    try:
        result = operator.function(*operands)
    except ZeroDivisionError as error:
        raise DivisionByZeroError("Division by zero") from error
    except OverflowError as error:
        raise CalculationOverflowError("Result is too large") from error
    if isinstance(result, complex):
        raise MathDomainError("Result is not a real number")
    if result != result or result in (_INFINITY, -_INFINITY):
        raise CalculationOverflowError("Result is too large")
    return result


def _describe(token: Token) -> str:
    """Build a readable error message for an unexpected token."""
    if token.type is TokenType.EOF:
        return "Unexpected end of expression"
    if token.type is TokenType.OPERATOR:
        return f"Unexpected operator at position {token.position}"
    return f"Unexpected {token.value!r} at position {token.position}"


class Parser:
    """Evaluate a token list using the data in OPERATORS."""

    def __init__(self, tokens: list[Token]) -> None:
        self._tokens = tokens
        self._position = 0

    def parse(self) -> float:
        """Evaluate the whole token list and return the result."""
        result = self._parse_expression(0)
        self._expect(TokenType.EOF)
        return result

    def _parse_expression(self, min_precedence: int) -> float:
        """Evaluate operators whose precedence is at least min_precedence."""
        left = self._parse_operand()
        while True:
            operator = self._peek_operator()
            if operator is None or operator.precedence < min_precedence:
                break
            if operator.fixity is Fixity.POSTFIX:
                self._advance()
                left = _apply(operator, left)
                continue
            if operator.fixity is Fixity.BINARY:
                self._advance()
                if operator.associativity is Associativity.LEFT:
                    next_min = operator.precedence + 1
                else:
                    next_min = operator.precedence
                right = self._parse_expression(next_min)
                left = _apply(operator, left, right)
                continue
            break
        return left



    def _parse_operand(self) -> float:
        """Parse a number, a parenthesized expression or a prefix operator."""
        token = self._advance()
        if token.type is TokenType.NUMBER:
            value = float(token.value)
            if value == _INFINITY:
                raise CalculationOverflowError("Number is too large")
            return value
        if token.type is TokenType.LPAREN:
            value = self._parse_expression(0)
            self._expect(TokenType.RPAREN)
            return value
        if token.type is TokenType.OPERATOR:
            operator = OPERATORS[token.value]
            if operator.fixity is Fixity.PREFIX:
                operand = self._parse_expression(operator.precedence + 1)
                return _apply(operator, operand)
        raise CalculatorSyntaxError(_describe(token))

    def _peek(self) -> Token:
        """Return the current token without consuming it."""
        return self._tokens[self._position]

    def _peek_operator(self) -> Operator | None:
        """Return the current token's Operator, or None if it is not one."""
        token = self._peek()
        if token.type is TokenType.OPERATOR:
            return OPERATORS[token.value]
        return None

    def _advance(self) -> Token:
        """Consume and return the current token (EOF is never passed)."""
        token = self._tokens[self._position]
        if token.type is not TokenType.EOF:
            self._position += 1
        return token

    def _expect(self, token_type: TokenType) -> None:
        """Consume a token of the given type or raise a syntax error."""
        token = self._peek()
        if token.type is not token_type:
            raise CalculatorSyntaxError(_describe(token))
        self._advance()
