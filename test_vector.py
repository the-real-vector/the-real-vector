"""Tests for the public vector API."""
import unittest
from vector import Vector


class TestVector(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(Vector(1, 2) + Vector(3, 4), Vector(4, 6))

    def test_scalar_multiplication(self):
        self.assertEqual(3 * Vector(2, -1), Vector(6, -3))

    def test_length(self):
        self.assertAlmostEqual(Vector(3, 4).length(), 5)

    def test_immutable(self):
        with self.assertRaises(AttributeError):
            Vector(1, 2).x = 3


if __name__ == "__main__":
    unittest.main()
