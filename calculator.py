"""Core calculator logic plus a simple interactive CLI runner."""
import math


class CalculatorError(Exception):
    """Raised for any user-facing calculation problem."""


def parse_number(text: str) -> float:
    """Convert text to a finite float, or raise CalculatorError."""
    try:
        value = float(text.strip())
    except (ValueError, AttributeError):
        raise CalculatorError(f"'{text}' is not a valid number.") from None
    if not math.isfinite(value):
        raise CalculatorError("NaN and infinity are not allowed.")
    return value


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise CalculatorError("Cannot divide by zero.")
    return a / b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculate(a_text: str, operator: str, b_text: str) -> float:
    """Validate raw inputs and run the operation."""
    if operator not in OPERATIONS:
        raise CalculatorError(
            f"Unknown operator '{operator}'. Use one of: {' '.join(OPERATIONS)}"
        )
    a = parse_number(a_text)
    b = parse_number(b_text)
    return OPERATIONS[operator](a, b)


def run_cli() -> None:
    """Run an interactive calculation loop in the terminal/output window."""
    print("Simple Calculator (type 'q' as the first number to quit)")
    while True:
        a_text = input("\nFirst number: ").strip()
        if a_text.lower() == "q":
            print("Goodbye!")
            break

        operator = input("Operator (+, -, *, /): ").strip()
        b_text = input("Second number: ").strip()

        try:
            result = calculate(a_text, operator, b_text)
            print(f"Result: {result}")
        except CalculatorError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    run_cli()
