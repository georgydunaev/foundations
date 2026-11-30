"""Finite model iterators and countable ordinals must not imply stronger claims."""

import unittest

from foundations.type_semantics import (
    DunaevTaggedPair, Ordinal, is_regular_cardinal, is_strong_limit_cardinal,
    is_strongly_inaccessible_cardinal, model_satisfaction, models_zfc_fragment,
)


class TestModelInputs(unittest.TestCase):
    def test_axioms_reuse_the_same_carrier_and_relation(self):
        domain = [0, 1]
        edges = [DunaevTaggedPair(0, 1)]
        expected = models_zfc_fragment(domain, edges)
        self.assertTrue(expected["extensionality"])
        self.assertTrue(expected["empty_set"])
        self.assertFalse(expected["pairing"])
        self.assertEqual(models_zfc_fragment(iter(domain), edges), expected)
        self.assertEqual(models_zfc_fragment(domain, iter(edges)), expected)
        self.assertEqual(models_zfc_fragment(iter(domain), iter(edges)), expected)

    def test_model_uniqueness_counts_distinct_elements(self):
        phi = ("exists_unique", "x", ("eq", "x", "x"))
        self.assertTrue(model_satisfaction([[1], [1]], phi, {}))
        self.assertFalse(model_satisfaction([[1], [2]], phi, {}))
        self.assertFalse(model_satisfaction([], phi, {}))

    def test_finite_cardinal_conventions_and_zero_ordinal(self):
        for n in range(8):
            for value in (n, Ordinal.from_int(n)):
                self.assertEqual(is_regular_cardinal(value), n in (0, 1))
                self.assertEqual(is_strong_limit_cardinal(value), n == 0)
                self.assertFalse(is_strongly_inaccessible_cardinal(value))

    def test_countable_cnf_ordinals_are_not_inaccessible(self):
        omega = Ordinal.omega()
        self.assertTrue(is_regular_cardinal(omega))
        self.assertTrue(is_strong_limit_cardinal(omega))
        for value in [omega, omega + 1, omega * 2, omega ** 2, omega ** omega]:
            self.assertFalse(is_strongly_inaccessible_cardinal(value))
            if value != omega:
                self.assertFalse(is_regular_cardinal(value))
                self.assertFalse(is_strong_limit_cardinal(value))

    def test_symbolic_properties_require_explicit_assumptions(self):
        unknown = object()
        self.assertFalse(is_regular_cardinal(unknown))
        self.assertFalse(is_strong_limit_cardinal(unknown))
        self.assertFalse(is_strongly_inaccessible_cardinal(unknown))
        class AssumedInaccessible:
            is_regular = True
            is_strong_limit = True
            is_strongly_inaccessible = True
        assumed = AssumedInaccessible()
        self.assertTrue(is_regular_cardinal(assumed))
        self.assertTrue(is_strong_limit_cardinal(assumed))
        self.assertTrue(is_strongly_inaccessible_cardinal(assumed))


if __name__ == "__main__":
    unittest.main()
