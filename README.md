# Omega Calculator

A modular mathematical expression interpreter written in Python 3.14.

## Features
- Evaluates real-number arithmetic expressions with custom operator precedence (levels 1–6) and left-to-right associativity.
- Supports binary operators (`+`, `-`, `*`, `/`, `^`, `%`, `$`, `&`, `@`) and unary operators (`~`, `!`).
- Distinguishes contextually between binary subtraction, unary minus, and sign minus.
- Handles nested parentheses, whitespace/tabs, and raises descriptive errors for invalid syntax or undefined math operations.

## Running Tests
```bash
pytest
