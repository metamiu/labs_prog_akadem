import unittest

from src.lab1.calculator import add, divide, multiply, power, subtraction


class CalculatorTestCase(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(2.5, 1.5), 4.0)

    def test_subtraction(self):
        self.assertEqual(subtraction(10, 3), 7)
        self.assertEqual(subtraction(0, 5), -5)
        self.assertEqual(subtraction(2.5, 1.0), 1.5)

    def test_multiply(self):
        self.assertEqual(multiply(4, 5), 20)
        self.assertEqual(multiply(-2, 3), -6)
        self.assertEqual(multiply(2.5, 2), 5.0)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(7, 2), 3.5)

    def test_divide_by_zero(self):
        self.assertIsNone(divide(10, 0))

    def test_power(self):
        self.assertEqual(power(2, 3), 8)
        self.assertEqual(power(5, 0), 1)
        self.assertEqual(power(2, 1), 2)


if __name__ == "__main__":
    unittest.main()
