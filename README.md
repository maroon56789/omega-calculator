# Omega Calculator

A modular mathematical expression interpreter written in Python 3.14.

## Features
- Evaluates real-number expressions with custom operator precedence and left-to-right evaluation of equal-precedence operators.
- Binary operators: `+`, `-`, `*`, `/`, `^`, `%`, `$` (max), `&` (min), `@` (average).
- Unary operators: `~` (negation, prefix), `!` (factorial, postfix), `#` (digit sum, postfix).
- Distinguishes contextually between binary subtraction, unary minus and sign minus.
- Handles nested parentheses, spaces and tabs, and reports descriptive errors for invalid syntax or undefined results instead of crashing.

## Requirements
- Python 3.11 or later (developed and tested on 3.14)
- `pytest` and `flake8`, for development only (see `requirements.txt`)

The calculator itself uses only the Python standard library.

## Running
```bash
python -m pip install -r requirements.txt
python main.py
```
Type an expression and press Enter. Type `exit` or `quit` (or press Ctrl+C) to leave.

## Operators
A higher precedence is evaluated first. Operators with equal precedence are evaluated from left to right.

| Operator | Meaning | Precedence | Example | Result |
|:--------:|---------|:----------:|---------|-------:|
| `+` | Addition | 1 | `2+3` | 5 |
| `-` | Subtraction | 1 | `7-2` | 5 |
| `-` | Unary minus, at the start of an expression | 1 | `-2^2` | -4 |
| `*` | Multiplication | 2 | `3*4` | 12 |
| `/` | Division | 2 | `8/2` | 4 |
| `^` | Power | 3 | `2^3` | 8 |
| `%` | Modulo (remainder) | 4 | `8%3` | 2 |
| `$` | Maximum of two numbers | 5 | `7$2` | 7 |
| `&` | Minimum of two numbers | 5 | `7&2` | 2 |
| `@` | Average of two numbers | 5 | `4@2` | 3 |
| `~` | Negation, written before the number | 6 | `~3` | -3 |
| `!` | Factorial, written after the number | 6 | `3!` | 6 |
| `#` | Digit sum, written after the number | 6 | `123#` | 6 |
| `-` | Sign minus, right after another operator | 7 | `2*-3` | -6 |

Use parentheses to change the order of evaluation. Spaces and tabs are ignored.

| Expression | Result |
|------------|-------:|
| `2+3*4` | 14 |
| `(2+3)*4` | 20 |
| `2^3^2` | 64 |
| `3!@7` | 6.5 |
| `(100+23)#` | 6 |

## Running Tests and Lint
```bash
python -m pytest
python -m flake8
```
Both run automatically on every push through GitHub Actions (`.github/workflows/ci.yml`).

## Architecture
```
main.py                 input/output loop
calculator/
  evaluator.py          evaluate(): connects the tokenizer and the parser
  tokenizer.py          string -> list of Token (numbers, operators, parentheses)
  tokens.py             Token and TokenType: the contract between the two stages
  parser.py             precedence-climbing parser that evaluates the tokens
  operators.py          OPERATORS registry: precedence, fixity, function
  formatting.py         shared 12-significant-digit decimal representation
  exceptions.py         CalculatorError hierarchy
```
The parser knows no specific operator: it reads precedence, fixity and associativity from `OPERATORS`. Adding a new operator with a single meaning is one line in `operators.py`.

## Design Decisions
- **Three kinds of minus:** the tokenizer classifies each `-` by the token before it and emits a different registry key: `-` (subtraction, precedence 1), `u-` (unary minus at the start of an expression or after `(`, precedence 1) and `s-` (sign minus after an operator, precedence 7). The parser treats them like any other operator.
- **Unary minus precedence:** `u-` is weaker than `^` and every operator above it, as required by `-2^2 = -4`. As a consequence, `-3$2 = -(3$2) = -3`.
- **Tilde:** `~` may be applied to parentheses (`~(3+4) = -7`) but may not follow another prefix operator (`~~3`, `-~3` are errors). This is expressed as the `can_follow_prefix` property of the operator, not as a special case in the code.
- **Number format:** numbers must start with a digit, and a decimal point must be followed by at least one digit (`3.5` is valid; `.5` and `3.` are not). This keeps the rule symmetric and lets the tokenizer report a malformed number such as `3.5.2` at the exact character that breaks it. Scientific notation (`1e5`) is not supported, since its minus sign would conflict with the minus rules.
- **Whitespace:** only spaces and tabs are allowed between tokens.
- **Modulo:** follows Python's definition: the result has the sign of the divisor (`-7 % 3 = 2`).
- **Factorial:** defined for non-negative integers up to 170; `171!` already exceeds the largest float.
- **Digit sum (`#`):** postfix, precedence 6, like `!`. It sums the digits of the number as it would be displayed (`12.5# = 8`, `(0.1+0.2)# = 3`). It is undefined for negative numbers and for numbers that can only be written in scientific notation.
- **Output precision:** results are shown with 12 significant digits to hide binary floating-point rounding (`3.3*3+0.1` shows `10`). Calculations themselves keep full precision, because rounding every step would introduce new errors (`1/3*3` would become `0.999999999999`).
- **Errors:** Python errors are translated in one place (`parser._apply`): division by zero, overflow, infinite results and complex results each become a calculator error. Very deep nesting, which exceeds Python's recursion limit, is reported as `CalculatorError`.
