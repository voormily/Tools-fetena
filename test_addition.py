import unittest

from addition import add


class TestAdd(unittest.TestCase):
    def test_positive_integers(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative_integers(self):
        self.assertEqual(add(-4, -6), -10)

    def test_mixed_signs(self):
        self.assertEqual(add(-3, 7), 4)
        self.assertEqual(add(5, -5), 0)

    def test_zero(self):
        self.assertEqual(add(0, 0), 0)
        self.assertEqual(add(0, 9), 9)
        self.assertEqual(add(9, 0), 9)

    def test_floats(self):
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)

    def test_large_integers(self):
        self.assertEqual(add(10**18, 10**18), 2 * 10**18)

    def test_incompatible_types_raise_type_error(self):
        with self.assertRaises(TypeError):
            add(2, "3")


if __name__ == "__main__":
    unittest.main()
