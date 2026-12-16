"""Custom exception hierarchy for the Omega calculator."""


class CalculatorError(Exception):
    """Base exception for all controlled calculator errors."""


class CalculatorSyntaxError(CalculatorError):
    """Raised when an expression contains invalid syntax."""


class CalculationError(CalculatorError):
    """Base exception for errors occurring during mathematical evaluation."""
