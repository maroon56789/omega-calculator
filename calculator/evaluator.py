"""Entry point for evaluating calculator expressions."""

from calculator.exceptions import CalculatorError
from calculator.parser import Parser
from calculator.tokenizer import tokenize


def evaluate(expression: str) -> float:
    """Evaluate a mathematical expression and return its result."""
    tokens = tokenize(expression)
    try:
        return Parser(tokens).parse()
    except RecursionError as error:
        raise CalculatorError("Expression is nested too deeply") from error
