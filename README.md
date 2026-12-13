# Python CLI Calculator

A command-line calculator written in Python that performs basic arithmetic operations with input validation and error handling.

## Problem
Beginners often write calculator scripts that crash when a user types text instead of a number or divides by zero. This project provides a clean, modular command-line calculator that handles invalid inputs and division by zero safely.

## Setup
- Python 3.x installed on your computer.
- No external packages required.

## Methodology
- Separated core math operations (`add`, `subtract`, `multiply`, `divide`) into individual functions.
- Added a loop to re-prompt the user when invalid numbers or unsupported operations are entered.
- Raised and caught `ZeroDivisionError` when the second number in a division is zero.

## Key Findings
- Separating input validation from calculation logic keeps functions short and easy to test.
- Explicit error messages make command-line tools much easier for users to follow than raw Python tracebacks.

## How to Run
1. Download or clone the repository.
2. Open a terminal or command prompt inside the project folder.
3. Run:
   ```bash
   python calculator.py
