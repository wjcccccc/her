import unittest
from mymath import add, subtract, multiply, divide 

class TestMath(unittest.TestCase):

    def test_add(self):
        test_cases = [
            (2, 3, 5),
            (-1, 1, 0),
            (0, 0, 0),
            (1_000_000, 2_000_000, 3_000_000),
            (0.1, 0.2, 0.3),
        ]
        for a, b, expected in test_cases:
            with self.subTest(a=a, b=b):
                
                if isinstance(a, float) or isinstance(b, float):
                    self.assertAlmostEqual(add(a, b), expected, places=7)
                else:
                    self.assertEqual(add(a, b), expected)

    def test_subtract(self):
        test_cases = [
            (5, 3, 2),
            (0, 3, -3),
            (-1, -1, 0),
            (999, 999, 0),
        ]
        for a, b, expected in test_cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(subtract(a, b), expected)

    def test_multiply(self):
        test_cases = [
            (4, 5, 20),
            (0, 100, 0),
            (-2, 3, -6),
            (-3, -4, 12),
            (1.5, 2, 3.0),
        ]
        for a, b, expected in test_cases:
            with self.subTest(a=a, b=b):
                if isinstance(a, float) or isinstance(b, float):
                    self.assertAlmostEqual(multiply(a, b), expected, places=7)
                else:
                    self.assertEqual(multiply(a, b), expected)

    def test_divide(self):
        test_cases = [
            (10, 2, 5),
            (-6, 3, -2),
            (6, -2, -3),
            (-6, -2, 3),
            (1, 3, 1/3),
            (1, 1e-10, 1e10),
        ]
        for a, b, expected in test_cases:
            with self.subTest(a=a, b=b):
                self.assertAlmostEqual(divide(a, b), expected, places=7)

        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)

    def test_combined_operations(self):
        result = add(multiply(2, 3), subtract(10, 4))
        self.assertEqual(result, 12)

    def test_type_error(self):
        with self.assertRaises(TypeError):
            add("a", 2)
        with self.assertRaises(TypeError):
            subtract(3, "b")
        with self.assertRaises(TypeError):
            multiply("x", "y")
        with self.assertRaises(TypeError):
            divide(4, "z")

if __name__ == '__main__':
    unittest.main()
