"""Regression tests for the explicit Pleccative v1.0 operation model.

These tests are finite implementation checks. The general associativity theorem
is proved in research/ASSOCIATIVITY_CLASSIFICATION.md.
"""

from itertools import permutations, product
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from pleccative_sandbox import add, elements, mul  # noqa: E402


class PleccativeOperationsTest(unittest.TestCase):
    def test_addition_commutative_and_zero_identity(self):
        universe = elements(6)
        for x, y in product(universe, repeat=2):
            self.assertEqual(add(x, y), add(y, x))
            self.assertEqual(add(None, x), x)
            self.assertEqual(add(x, None), x)

    def test_multiplication_commutative_associative_and_zero_absorbing(self):
        universe = elements(5)
        for x, y in product(universe, repeat=2):
            self.assertEqual(mul(x, y), mul(y, x))
            self.assertIsNone(mul(None, x))
            self.assertIsNone(mul(x, None))
        for x, y, z in product(universe, repeat=3):
            self.assertEqual(mul(mul(x, y), z), mul(x, mul(y, z)))

    def test_distributivity_on_finite_universe(self):
        universe = elements(5)
        for x, y, z in product(universe, repeat=3):
            self.assertEqual(mul(x, add(y, z)), add(mul(x, y), mul(x, z)))
            self.assertEqual(mul(add(x, y), z), add(mul(x, z), mul(y, z)))

    def test_no_zero_divisors_on_finite_universe(self):
        universe = elements(8)
        for x, y in product(universe, repeat=2):
            self.assertEqual(mul(x, y) is None, x is None or y is None)

    def test_all_triples_using_at_most_two_signs_associate(self):
        universe = elements(7)
        for x, y, z in product(universe, repeat=3):
            signs = {item[0] for item in (x, y, z) if item is not None}
            if len(signs) <= 2:
                self.assertEqual(add(add(x, y), z), add(x, add(y, z)))

    def test_three_sign_criterion_for_every_sign_order(self):
        # The middle position is significant: compare b with a + c.
        magnitudes = range(1, 13)
        for sign_order in permutations((0, 1, 2)):
            s, t, u = sign_order
            for a, b, c in product(magnitudes, repeat=3):
                x, y, z = (s, a), (t, b), (u, c)
                left = add(add(x, y), z)
                right = add(x, add(y, z))
                self.assertEqual(left == right, b >= a + c,
                                 msg=f"signs={sign_order}, magnitudes={(a, b, c)}")

    def test_exact_boundary_and_strict_region(self):
        # Equality at b = a + c gives zero on both sides.
        x, y, z = (0, 2), (1, 5), (2, 3)
        self.assertIsNone(add(add(x, y), z))
        self.assertIsNone(add(x, add(y, z)))

        # Moving the middle magnitude one step higher gives the same
        # nonzero result on both sides.
        x, y, z = (0, 2), (1, 6), (2, 3)
        self.assertEqual(add(add(x, y), z), (1, 1))
        self.assertEqual(add(x, add(y, z)), (1, 1))

    def test_magnitude_eight_counts(self):
        n = 8
        universe = elements(n)
        equal_count = 0
        for x, y, z in product(universe, repeat=3):
            equal_count += add(add(x, y), z) == add(x, add(y, z))
        self.assertEqual(len(universe) ** 3, 15_625)
        self.assertEqual(equal_count, 13_057)


if __name__ == "__main__":
    unittest.main()
