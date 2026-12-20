"""Entry point for evaluating calculator expressions."""

from calculator.parser import Parser
from calculator.tokenizer import tokenize


def evaluate(expression: str) -> float:
    """Evaluate a mathematical expression and return its result."""
    return Parser(tokenize(expression)).parse()