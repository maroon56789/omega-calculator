"""Command-line interface for the Omega calculator."""

from calculator.evaluator import evaluate
from calculator.exceptions import (
    CalculationError,
    CalculatorError,
    CalculatorSyntaxError,
)

_PROMPT = "> "
_EXIT_COMMANDS = {"exit", "quit"}
_PRECISION = ".12g"


def _format(result: float) -> str:
    """Format a result, hiding tiny floating-point rounding errors."""
    if result == 0:
        return "0"
    return format(result, _PRECISION)


def main() -> None:
    """Read expressions from the user until they choose to exit."""
    print("Omega calculator. Type 'exit' to quit.")
    while True:
        try:
            expression = input(_PROMPT)
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if expression.strip().lower() in _EXIT_COMMANDS:
            break
        try:
            print(_format(evaluate(expression)))
        except CalculatorSyntaxError as error:
            print(f"Syntax error: {error}")
        except CalculationError as error:
            print(f"Math error: {error}")
        except CalculatorError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
