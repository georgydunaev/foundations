"""Finite forcing examples must respect their carriers and iterable inputs."""

import unittest

from foundations.type_semantics import (
    canonical_check_name, cohen_poset, eval_regular_open_completion, forces, forcing_poset_check, compat, incompat, is_antichain, is_dense, is_dense_below,
    is_generic, mk_poset, verify_truth_lemma,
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

    def test_poset_summary_reuses_dense_iterators(self):
        for candidate, expected in (([0, 1], True), ([1], False)):
            single_pass = forcing_poset_check(self.poset, candidate, [iter([0])])
            self.assertEqual(single_pass, forcing_poset_check(self.poset, candidate, [{0}]))
            self.assertTrue(single_pass["all_dense_subsets_valid"])
            self.assertEqual(single_pass["is_m_generic_filter"], expected)

    def test_antichains_are_subsets_not_lists_with_multiplicity(self):
        self.assertTrue(is_antichain(iter([0, 0]), self.poset))
        self.assertFalse(is_antichain(iter([0, 1, 0]), self.poset))

    def test_truth_and_forcing_use_the_same_atoms(self):
        poset = mk_poset([0], lambda p, q: p == q, 0)
        g = frozenset({0})
        empty = frozenset()
        names = {"x": empty, "y": canonical_check_name(frozenset({empty}), 0)}
        for atom, expected in ((("eq", "x", "x"), True), (("eq", "x", "y"), False),
                               (("in", "x", "y"), True), (("in", "y", "x"), False)):
            with self.subTest(atom=atom):
                self.assertEqual(forces(0, atom, poset, names, [g]), expected)
                result = verify_truth_lemma(g, poset, atom, names, iter([g]))
                self.assertEqual(result["sat_in_mg"], expected)
                self.assertTrue(result["truth_lemma_holds"])
                self.assertEqual(result["forcing_condition"], 0 if expected else None)
        self.assertTrue(forces(0, ("eq", "x", "x"), poset, names))
        with self.assertRaises(ValueError):
            forces(0, ("in", "x", "y"), poset, names)

    def test_malformed_forcing_atoms_are_rejected_before_sampling(self):
        p = self.poset
        g = frozenset({0, 1})
        for atom in ((), ("eq", "x"), ("unknown", "x", "x"), ("eq", "x", "absent")):
            with self.subTest(atom=atom):
                for sample in (None, [], [g]):
                    with self.assertRaises(ValueError):
                        forces(1, atom, p, {"x": frozenset()}, sample)
                with self.assertRaises(ValueError):
                    verify_truth_lemma(g, p, atom, {"x": frozenset()}, [g])

    def test_dense_completion_map_can_identify_conditions(self):
        chain = eval_regular_open_completion(self.poset)
        self.assertEqual(chain["canonical_map"][0], chain["canonical_map"][1])
        self.assertTrue(chain["dense_image"])
        self.assertFalse(chain["injective"])
        self.assertFalse(chain["order_reflected"])
        self.assertFalse(chain["dense_embedding_verified"])
        self.assertIsNone(chain["embedding"])

        branching = cohen_poset([0], [0, 1])
        result = eval_regular_open_completion(branching)
        self.assertTrue(result["dense_embedding_verified"])
        self.assertTrue(result["order_reflected"])
        self.assertEqual(result["embedding"], result["canonical_map"])

    def test_finite_cohen_image_counts_values(self):
        from foundations.type_semantics import continuum_size_and_neg_ch, proves_independence_of_ch
        empty = frozenset()
        for values, expected, injective in (({}, 0, True), ({"a": empty, "b": empty}, 1, False),
                                            ({"a": empty, "b": frozenset({1})}, 2, True)):
            result = continuum_size_and_neg_ch(values)
            self.assertEqual(result["distinct_cohen_reals_count"], expected)
            self.assertEqual(result["injective_mapping"], injective)
            self.assertEqual(result["sample_meets_upper_threshold"], expected >= 2)
            self.assertIsNone(result["neg_ch_holds"])
        self.assertFalse(proves_independence_of_ch(["a", "b", "c"], [3])["cohen_reals_distinct"])

    def test_check_names_and_generic_name_evaluate_to_the_ground_object(self):
        from foundations.type_semantics import ForcingPoset, generic_name, val_G
        empty = frozenset()
        for x in (7, "a", empty, frozenset({7}), frozenset({frozenset({7}), 7})):
            self.assertEqual(val_G(canonical_check_name(x, 0), [0]), x)
        for condition in (1, frozenset({empty})):
            poset = ForcingPoset(carrier=[condition], leq=lambda p, q: p == q, one=condition)
            self.assertEqual(val_G(generic_name(poset), [condition]), frozenset({condition}))

    def test_cohen_check_names_preserve_singleton_coordinates(self):
        from foundations.type_semantics import mk_name, verify_cohen_reals_distinct
        zero = frozenset()
        one = frozenset({zero})
        coordinates = [zero, one, frozenset({one}), 7, frozenset({7})]
        names = {i: mk_name([(canonical_check_name(i, 0), 0)]) for i in coordinates}
        result = verify_cohen_reals_distinct(names, iter([0]))
        self.assertTrue(result["all_distinct"])
        self.assertEqual(result["cohen_reals"], {i: frozenset({i}) for i in coordinates})

    def test_finite_cohen_difference_can_fail_density(self):
        from foundations.type_semantics import (
            cohen_family_poset, cohen_real_name, dense_cohen_difference, dunaev_pair,
            verify_cohen_reals_distinct,
        )
        p = cohen_family_poset(["a", "b"], [0])
        difference = dense_cohen_difference("a", "b", [0], p)
        self.assertEqual(len(difference), 2)
        self.assertFalse(is_dense(difference, p))
        names = {i: cohen_real_name(i, [0], p) for i in ("a", "b")}
        for other in (0, 1):
            total = frozenset(dunaev_pair(dunaev_pair(i, 0), bit)
                              for i, bit in (("a", 0), ("b", other)))
            generic = [q for q in p if p.leq(total, q)]
            result = forcing_poset_check(p, generic, [difference])
            self.assertEqual(result["meets_supplied_family"], bool(other))
            self.assertFalse(result["is_m_generic_filter"])
            self.assertEqual(verify_cohen_reals_distinct(names, generic)["all_distinct"], bool(other))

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
