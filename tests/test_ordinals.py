"""Executable CNF arithmetic checks; these are not proofs about all ordinals."""

import unittest

from foundations.type_semantics import Ordinal


def omega_power(exponent):
    return Ordinal(((exponent, 1),))


class TestOrdinalArithmetic(unittest.TestCase):
    def test_successor_after_limit_keeps_the_finite_tail(self):
        w = Ordinal.omega()
        two = Ordinal.from_int(2)
        self.assertEqual(two ** (w + 1), w * 2)
        self.assertEqual(two ** (w * 3 + 4), omega_power(Ordinal.from_int(3)) * 16)
        self.assertEqual((w + 1) ** (w + 1), omega_power(w + 1) + omega_power(w))
        self.assertEqual((w * 2 + 3) ** (w + 2),
                         omega_power(w + 2) * 2 + omega_power(w + 1) * 6 + omega_power(w) * 3)

    def test_finite_base_at_higher_limits(self):
        w = Ordinal.omega()
        two = Ordinal.from_int(2)
        self.assertEqual(two ** (w * w), omega_power(w))
        self.assertEqual(two ** (omega_power(w)), omega_power(omega_power(w)))
        limit = omega_power(w + 1) * 2 + omega_power(Ordinal.from_int(3)) * 4 + w * 5
        quotient = omega_power(w + 1) * 2 + omega_power(Ordinal.from_int(2)) * 4 + 5
        self.assertEqual(w * quotient, limit)
        self.assertEqual(two ** limit, omega_power(quotient))

    def test_finite_arithmetic_matches_integers(self):
        for a in range(6):
            for b in range(8):
                with self.subTest(a=a, b=b):
                    left, right = Ordinal.from_int(a), Ordinal.from_int(b)
                    self.assertEqual((left + right).to_int(), a + b)
                    self.assertEqual((left * right).to_int(), a * b)
                    self.assertEqual((left ** right).to_int(), a ** b)

    def test_right_finite_multiplication_matches_repeated_addition(self):
        w = Ordinal.omega()
        for base in (w, w + 1, w * 3 + 2, omega_power(w) + w * 2 + 4):
            repeated = Ordinal.zero()
            for n in range(7):
                with self.subTest(base=base, n=n):
                    self.assertEqual(base * n, repeated)
                repeated = repeated + base
        # This coefficient should not require a trillion additions.
        self.assertEqual((w + 1) * 10**12, Ordinal(((Ordinal.one(), 10**12), (Ordinal.zero(), 1))))

    def test_exponent_laws_on_recursive_normal_forms(self):
        w = Ordinal.omega()
        samples = [Ordinal.from_int(n) for n in range(4)] + [
            w, w + 1, w * 2 + 3, w * w, omega_power(w), omega_power(w + 1) + w + 2
        ]
        for base in samples:
            for beta in samples:
                for gamma in samples:
                    with self.subTest(base=base, beta=beta, gamma=gamma):
                        self.assertEqual(base ** (beta + gamma), (base ** beta) * (base ** gamma))
                        self.assertEqual(base ** (beta * gamma), (base ** beta) ** gamma)

    def test_finite_ordinals_are_interchangeable_integer_keys(self):
        for n in range(5):
            ordinal = Ordinal.from_int(n)
            self.assertEqual(hash(ordinal), hash(n))
            self.assertEqual({ordinal: "value"}[n], "value")
            self.assertEqual({n: "value"}[ordinal], "value")
            self.assertEqual(len({ordinal, n}), 1)
        self.assertNotEqual(Ordinal.zero(), -1)

    def test_normal_forms_are_validated_and_immutable(self):
        z, one, w = Ordinal.zero(), Ordinal.one(), Ordinal.omega()
        for terms in (((z, 1), (one, 1)), ((one, 1), (one, 2)), ((z, -1),)):
            with self.subTest(terms=terms):
                with self.assertRaises(ValueError):
                    Ordinal(terms)
        for terms in (((1, 1),), ((z, 1.5),)):
            with self.assertRaises(TypeError):
                Ordinal(terms)
        with self.assertRaises(TypeError):
            Ordinal.from_int(1.5)
        self.assertEqual(Ordinal(((one, 0), (z, 2))), 2)
        with self.assertRaises(AttributeError):
            w.terms = ()


if __name__ == "__main__":
    unittest.main()
