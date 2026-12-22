"""Custom exception hierarchy for the Omega calculator."""


class CalculatorError(Exception):
    """Base exception for all controlled calculator errors."""


class CalculatorSyntaxError(CalculatorError):
    """Raised when an expression contains invalid syntax."""


class CalculationError(CalculatorError):
    """Base exception for errors occurring during mathematical evaluation."""


class MathDomainError(CalculationError):
    """Raised when an operand is outside an operator's domain."""


class CalculationOverflowError(CalculationError):
    """Raised when a result is too large to represent."""


class DivisionByZeroError(CalculationError):
    """Raised when dividing (or taking modulo) by zero."""
