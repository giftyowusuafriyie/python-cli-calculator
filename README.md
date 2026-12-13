# Python CLI Calculator

A command-line calculator written in Python that performs basic arithmetic operations (`+`, `-`, `*`, `/`) with input validation and custom error handling.

## Problem
Beginners often write calculator scripts that crash when a user types text instead of a number or divides by zero. This project provides a modular command-line calculator that validates inputs and handles division by zero or invalid values safely.

## Setup
- Python 3.x installed on your computer (or a browser-based Python runner).
- No external packages required (uses Python's built-in `math` and `unittest` modules).

## Methodology
- Separated core math functions (`add`, `subtract`, `multiply`, `divide`) from input parsing (`parse_number`) and orchestration (`calculate`).
- Raised a custom `CalculatorError` for invalid numbers, unsupported operators, `NaN`/`inf`, and division by zero.
- Added an interactive CLI loop (`run_cli`) that prompts users repeatedly until they enter `q` to quit, along with unit tests in `test_calculator.py`.

## Key Findings
- Separating input validation and calculation logic from interactive prompts keeps functions short and straightforward to unit test.
- Clear, user-friendly error messages make CLI tools much easier to use than raw Python tracebacks.

## How to Run
1. Download or clone the repository.
2. Open a terminal or command prompt inside the project folder.
3. Run the calculator:
   ```bash
   python calculator.py
