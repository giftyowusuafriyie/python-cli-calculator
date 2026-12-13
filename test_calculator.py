import unittest

from calculator import CalculatorError, calculate, parse_number


class TestParseNumber(unittest.TestCase):
    def test_valid_integer_and_decimal(self):
        # Normal numbers (even with spaces around them) should become floats.
        self.assertEqual(parse_number("5"), 5.0)
        self.assertEqual(parse_number("  2.5 "), 2.5)

    def test_negative_number(self):
        # Negative numbers are allowed.
        self.assertEqual(parse_number("-3"), -3.0)

    def test_text_is_rejected(self):
        # Letters are not numbers, so we expect our custom error.
        with self.assertRaises(CalculatorError):
            parse_number("abc")

    def test_empty_string_is_rejected(self):
        # Pressing Enter without typing anything must not crash the program.
        with self.assertRaises(CalculatorError):
            parse_number("")

    def test_nan_and_infinity_are_rejected(self):
        # Python's float() accepts these, but they would give nonsense results.
        for bad in ("nan", "inf", "-inf"):
            with self.subTest(value=bad):
                with self.assertRaises(CalculatorError):
                    parse_number(bad)


class TestCalculate(unittest.TestCase):
    def test_basic_operations(self):
        # One check per operator, using inputs where the answer is easy to see.
        self.assertEqual(calculate("2", "+", "3"), 5.0)
        self.assertEqual(calculate("5", "-", "3"), 2.0)
        self.assertEqual(calculate("4", "*", "3"), 12.0)
        self.assertEqual(calculate("6", "/", "3"), 2.0)

    def test_negative_and_padded_inputs(self):
        # Extra spaces and negative values should work cleanly.
        self.assertEqual(calculate(" -4 ", "*", "2"), -8.0)
        self.assertEqual(calculate(" 10 ", "+", " 5 "), 15.0)

    def test_decimal_math(self):
        # Floats are slightly inexact in Python (0.1 + 0.2 != 0.3),
        # so we use assertAlmostEqual instead of assertEqual.
        self.assertAlmostEqual(calculate("0.1", "+", "0.2"), 0.3)

    def test_divide_by_zero(self):
        # Dividing by zero should give our friendly error, not a raw crash.
        with self.assertRaises(CalculatorError):
            calculate("5", "/", "0")

    def test_unknown_operator(self):
        # "%" is not supported, so it should be rejected clearly.
        with self.assertRaises(CalculatorError):
            calculate("5", "%", "2")

    def test_invalid_operand(self):
        # A bad number on either side should be caught.
        with self.assertRaises(CalculatorError):
            calculate("five", "+", "2")
        with self.assertRaises(CalculatorError):
            calculate("2", "+", "five")


if __name__ == "__main__":
    unittest.main()
