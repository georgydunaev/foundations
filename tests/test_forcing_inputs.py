"""Finite forcing examples must respect their carriers and iterable inputs."""

import unittest

from foundations.type_semantics import (
    cohen_poset, forcing_poset_check, compat, incompat, is_antichain, is_dense, is_dense_below,
    is_generic, mk_poset,
)


class TestForcingInputs(unittest.TestCase):
    def setUp(self):
        self.poset = mk_poset([0, 1], lambda p, q: p <= q, 1)

    def test_dense_subset_and_bound_must_belong_to_carrier(self):
        self.assertTrue(is_dense([0], self.poset))
        self.assertTrue(is_dense_below([0], 1, self.poset))
        for outside in ([-1], [0, 2]):
            with self.subTest(outside=outside):
                self.assertFalse(is_dense(outside, self.poset))
                self.assertFalse(is_dense_below(outside, 1, self.poset))
        self.assertFalse(is_dense_below([0], 2, self.poset))

    def test_compatibility_is_a_relation_on_conditions(self):
        self.assertTrue(compat(0, 1, self.poset))
        for p, q in ((2, 1), (1, 2), (-1, 1), (1, -1)):
            with self.subTest(p=p, q=q):
                self.assertFalse(compat(p, q, self.poset))
                self.assertFalse(incompat(p, q, self.poset))
                self.assertFalse(self.poset.is_stronger_or_equal(p, q))

    def test_generic_filter_accepts_one_shot_iterables(self):
        self.assertTrue(is_generic(iter([0, 1]), self.poset, iter([iter([0])])))
        self.assertFalse(is_generic(iter([1]), self.poset, iter([iter([0])])))

    def test_antichains_are_subsets_not_lists_with_multiplicity(self):
        self.assertTrue(is_antichain(iter([0, 0]), self.poset))
        self.assertFalse(is_antichain(iter([0, 1, 0]), self.poset))

    def test_exact_antichain_bound_across_previous_cutoff(self):
        for n in (14, 15):
            top = n - 1
            star = mk_poset(range(n), lambda p, q: p == q or q == top, top)
            chain = mk_poset(range(n), lambda p, q: p <= q, top)
            for poset, width in ((star, n - 1), (chain, 1)):
                with self.subTest(n=n, width=width):
                    result = forcing_poset_check(poset, ccc_bound=width)
                    self.assertEqual(result["max_antichain_size"], width)
                    self.assertTrue(result["ccc_holds"])
                    self.assertFalse(forcing_poset_check(poset, ccc_bound=width - 1)["ccc_holds"])

    def test_duplicate_cohen_domain_points_cannot_create_multivalued_conditions(self):
        poset = cohen_poset(iter(["x", "x"]), iter([0, 1, 1]))
        self.assertEqual(len(poset), 3)
        for condition in poset:
            self.assertEqual(len({pair.first for pair in condition}), len(condition))
        self.assertEqual(poset.carrier, cohen_poset(["x"], [0, 1]).carrier)


if __name__ == "__main__":
    unittest.main()
