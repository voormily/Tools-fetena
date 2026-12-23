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
        self.assertAlmostEqual(add(-1.25, 0.5), -0.75)
        self.assertAlmostEqual(add(2, 0.5), 2.5)

    def test_large_integers(self):
        self.assertEqual(add(10**18, 10**18), 2 * 10**18)

    def test_complex_numbers(self):
        self.assertEqual(add(1 + 2j, 3 - 4j), 4 - 2j)

    def test_string_concatenation(self):
        self.assertEqual(add("hello, ", "world"), "hello, world")
        self.assertEqual(add("", "text"), "text")

    def test_list_concatenation_does_not_modify_inputs(self):
        left = [1, 2]
        right = [3]

        result = add(left, right)

        self.assertEqual(result, [1, 2, 3])
        self.assertEqual(left, [1, 2])
        self.assertEqual(right, [3])
        self.assertIsNot(result, left)
        self.assertIsNot(result, right)

    def test_tuple_concatenation(self):
        self.assertEqual(add((1, 2), (3,)), (1, 2, 3))

    def test_incompatible_types_raise_type_error(self):
        with self.assertRaises(TypeError):
            add(2, "3")
        with self.assertRaises(TypeError):
            add("3", 2)


if __name__ == "__main__":
    unittest.main()
