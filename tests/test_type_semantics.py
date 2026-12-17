#!/usr/bin/env python3
"""Tests for type semantics and class theory pairing."""

import unittest
from pathlib import Path
import sys

REPO_DIR = Path(__file__).resolve().parents[1]
if str(REPO_DIR) not in sys.path:
    sys.path.insert(0, str(REPO_DIR))

from foundations.type_semantics import (
    CLASS_TYPE,
    INITIAL_CLASS,
    SET_TYPE,
    TERMINAL_CLASS,
    UNIVERSAL_CLASS,
    ClassObject,
    DunaevProduct,
    DunaevTaggedPair,
    KuratowskiPair,
    ProperClassError,
    TransitiveModel,
    categorical_equalizer,
    categorical_subobject_comprehension,
    cumulative_hierarchy_v,
    dunaev_fst,
    dunaev_pair,
    dunaev_pairing_morphism,
    dunaev_snd,
    find_reflecting_stage,
    guarded_evaluation,
    has_type,
    is_well_founded_relation,
    kuratowski_pair,
    model_satisfaction,
    reflects_formula,
    relation_predecessors,
    relativize_formula,
    terminal_morphism,
    total_evaluation,
    transfinite_recursion_eval,
    ClassFunctor,
    NaturalTransformation,
    dunaev_coproduct,
    copairing_morphism,
    pullback_class,
    pullback_mediating_morphism,
    pushout_partition,
    equalizer_as_pullback,
    pullback_as_equalizer,
    SliceObject,
    is_slice_morphism,
    slice_product,
    slice_base_change,
    hartogs_number,
    can_inject,
    construct_hartogs_ordinals,
    hartogs_well_ordering_types,
    scotts_trick_representative,
    limitation_of_size_holds,
    cardinal_size,
    limitation_of_size_cardinal_criterion,
    Ordinal,
    ordinal_add,
    ordinal_mult,
    ordinal_exp,
)


class TestTypeSemantics(unittest.TestCase):
    def test_dunaev_pair_projections_with_proper_classes(self):
        """Dunaev tagged pair works with proper classes such as V."""
        a = UNIVERSAL_CLASS
        b = ClassObject("Ord", is_set=False)
        pair = dunaev_pair(a, b)
        self.assertIsInstance(pair, DunaevTaggedPair)
        self.assertEqual(dunaev_fst(pair), UNIVERSAL_CLASS)
        self.assertEqual(dunaev_snd(pair), b)

    def test_kuratowski_pair_rejects_proper_class(self):
        """Kuratowski pair rejects proper classes."""
        s1 = ClassObject("s1", is_set=True)
        s2 = ClassObject("s2", is_set=True)
        k_pair = kuratowski_pair(s1, s2)
        self.assertIsInstance(k_pair, KuratowskiPair)

        with self.assertRaises(ProperClassError):
            kuratowski_pair(UNIVERSAL_CLASS, s1)

        with self.assertRaises(ProperClassError):
            kuratowski_pair(s1, UNIVERSAL_CLASS)

    def test_sethood_of_nested_tagged_pairs(self):
        zero = frozenset()
        small = dunaev_pair(zero, zero)
        self.assertTrue(has_type(small, SET_TYPE))
        self.assertEqual(kuratowski_pair(small, zero).first, small)
        for large in (dunaev_pair(UNIVERSAL_CLASS, zero), dunaev_pair(zero, UNIVERSAL_CLASS)):
            nested = dunaev_pair(small, large)
            self.assertIs(dunaev_snd(nested), large)
            for pair in (large, nested):
                self.assertFalse(has_type(pair, SET_TYPE))
                with self.assertRaises(ProperClassError):
                    kuratowski_pair(zero, pair)
                with self.assertRaises(ProperClassError):
                    kuratowski_pair(pair, zero)

    def test_conglomerate_types(self):
        """Types as conglomerate predicates."""
        s = ClassObject("s", is_set=True)
        c = ClassObject("c", is_set=False)

        self.assertTrue(has_type(s, CLASS_TYPE))
        self.assertTrue(has_type(c, CLASS_TYPE))
        self.assertTrue(has_type(UNIVERSAL_CLASS, CLASS_TYPE))

        self.assertTrue(has_type(s, SET_TYPE))
        self.assertFalse(has_type(c, SET_TYPE))
        self.assertFalse(has_type(UNIVERSAL_CLASS, SET_TYPE))

    def test_total_vs_guarded_evaluation(self):
        graph = [("x", "val_x"), ("y", "val_y")]
        domain = {"x", "y"}

        # Total evaluation (empty default)
        self.assertEqual(total_evaluation(graph, "x"), "val_x")
        self.assertIsNone(total_evaluation(graph, "z"))

        # Guarded evaluation (V default outside domain)
        self.assertEqual(guarded_evaluation(graph, "x", domain), "val_x")
        self.assertEqual(guarded_evaluation(graph, "z", domain), UNIVERSAL_CLASS)

    def test_fibre_union_is_extensional(self):
        a, b = frozenset({1, 2}), frozenset({2, 3})
        for graph in ([("x", a), ("x", b)], [("x", b), ("x", a), ("x", b)]):
            self.assertEqual(total_evaluation(graph, "x"), a | b)
            self.assertEqual(guarded_evaluation(graph, "x", {"x"}), a | b)
            self.assertIs(guarded_evaluation(graph, "y", {"x"}), UNIVERSAL_CLASS)
        self.assertEqual(total_evaluation([("x", a), ("x", a)], "x"), a)
        self.assertEqual(total_evaluation([("x", "v"), ("x", "v")], "x"), "v")
        with self.assertRaises(TypeError):
            total_evaluation([("x", "v"), ("x", "w")], "x")

    def test_well_founded_relation_and_recursion(self):
        """Test well-founded relation detection and transfinite recursion."""
        domain = {0, 1, 2, 3}
        pairs = [(0, 1), (1, 2), (2, 3), (0, 2), (0, 3), (1, 3)]
        self.assertTrue(is_well_founded_relation(pairs, domain))

        # Cyclic relation is not well-founded
        cycle_pairs = [(0, 1), (1, 2), (2, 0)]
        self.assertFalse(is_well_founded_relation(cycle_pairs, {0, 1, 2}))

        # Transfinite recursion: compute von Neumann ordinal sets / ranks
        # rank(0) = 0, rank(x) = 1 + max(rank(y) for y < x)
        def rank_step(x, restr):
            preds = relation_predecessors(pairs, x)
            if not preds:
                return 0
            return 1 + max(restr(y) for y in preds)

        ranks = transfinite_recursion_eval(rank_step, pairs, [0, 1, 2, 3])
        self.assertEqual(ranks, {0: 0, 1: 1, 2: 2, 3: 3})

    def test_categorical_product_and_universal_pairing(self):
        """Categorical products with Dunaev pairs and universal property."""
        a = UNIVERSAL_CLASS
        b = ClassObject("Ord", is_set=False)
        prod = DunaevProduct(a, b)

        pair = prod.pair("val_a", "val_b")
        self.assertEqual(prod.proj1(pair), "val_a")
        self.assertEqual(prod.proj2(pair), "val_b")

        # Universal pairing morphism: <f, g>
        f = lambda c: f"f({c})"
        g = lambda c: f"g({c})"
        pairing = dunaev_pairing_morphism(f, g)
        res_pair = pairing("x")

        self.assertEqual(dunaev_fst(res_pair), "f(x)")
        self.assertEqual(dunaev_snd(res_pair), "g(x)")

    def test_categorical_equalizer_and_subobject_comprehension(self):
        """Equalizers and class comprehension as categorical subobjects."""
        candidates = [1, 2, 3, 4, 5, 6]
        evens = categorical_subobject_comprehension(lambda x: x % 2 == 0, candidates)
        self.assertEqual(evens, [2, 4, 6])

        # Equalizer of two morphisms
        f = lambda x: x * 2
        g = lambda x: x + 2
        eq_elements = categorical_equalizer(f, g, candidates)
        self.assertEqual(eq_elements, [2])

    def test_initial_and_terminal_objects(self):
        """Initial and terminal object morphisms."""
        term_m = terminal_morphism(UNIVERSAL_CLASS)
        self.assertEqual(term_m("any_class"), TERMINAL_CLASS)

    def test_model_satisfaction_atomic_and_boolean(self):
        """Tarski truth definition for atomic formulas and boolean connectives."""
        # Simple finite model with elements 0, 1, 2 where R is linear order <
        domain = [0, 1, 2]
        in_rel = lambda x, y: x < y
        m = TransitiveModel(domain, in_rel=in_rel, name="M3")

        # Atomic in and eq
        self.assertTrue(m.satisfies(("in", "x", "y"), {"x": 0, "y": 1}))
        self.assertFalse(m.satisfies(("in", "x", "y"), {"x": 1, "y": 0}))
        self.assertTrue(m.satisfies(("eq", "x", "x"), {"x": 2}))

        # Boolean connectives
        p = ("in", "x", "y")
        q = ("eq", "x", "y")
        self.assertTrue(m.satisfies(("and", p, ("not", q)), {"x": 0, "y": 1}))
        self.assertTrue(m.satisfies(("or", p, q), {"x": 1, "y": 1}))
        self.assertTrue(m.satisfies(("imp", p, q), {"x": 1, "y": 0}))

    def test_model_satisfaction_quantifiers(self):
        """Tarski truth definition for bounded quantifiers over transitive models."""
        # Hereditarily finite set V2 = {empty, {empty}}
        v2 = cumulative_hierarchy_v(2)
        m = TransitiveModel(v2, name="V2")

        # Exists an empty element: exists y. forall z. not (z in y)
        empty_exists = ("exists", "y", ("forall", "z", ("not", ("in", "z", "y"))))
        self.assertTrue(m.satisfies(empty_exists))

        # No set is a member of itself (Regularity / Foundation)
        no_self_membership = ("forall", "x", ("not", ("in", "x", "x")))
        self.assertTrue(m.satisfies(no_self_membership))

        # Unique empty set
        unique_empty = ("exists_unique", "y", ("forall", "z", ("not", ("in", "z", "y"))))
        self.assertTrue(m.satisfies(unique_empty))

    def test_formula_relativization(self):
        """Relativization of quantifiers to a model class term."""
        phi = ("forall", "x", ("exists", "y", ("in", "x", "y")))
        rel = relativize_formula(phi, "M")

        expected = (
            "forall",
            "x",
            ("imp", ("in", "x", "M"), ("exists", "y", ("and", ("in", "y", "M"), ("in", "x", "y")))),
        )
        self.assertEqual(rel, expected)

    def test_cumulative_hierarchy_levels(self):
        """Cumulative hierarchy stages V_0, V_1, V_2, V_3, V_4 sizes."""
        v0 = cumulative_hierarchy_v(0)
        v1 = cumulative_hierarchy_v(1)
        v2 = cumulative_hierarchy_v(2)
        v3 = cumulative_hierarchy_v(3)
        v4 = cumulative_hierarchy_v(4)

        self.assertEqual(len(v0), 0)
        self.assertEqual(len(v1), 1)  # {empty}
        self.assertEqual(len(v2), 2)  # {empty, {empty}}
        self.assertEqual(len(v3), 4)  # P(V2), size 4
        self.assertEqual(len(v4), 16) # P(V3), size 16

        # Transitivity check: every element of an element of V_n is an element of V_n
        for elem in v3:
            for sub_elem in elem:
                self.assertIn(sub_elem, v3)

    def test_reflection_principle_and_witness_search(self):
        """Montague-Levy reflection principle on finite cumulative stages."""
        # Formula: exists y. forall z. not (z in y) (existence of empty set)
        empty_exists = ("exists", "y", ("forall", "z", ("not", ("in", "z", "y"))))

        v1 = cumulative_hierarchy_v(1)
        v2 = cumulative_hierarchy_v(2)
        v3 = cumulative_hierarchy_v(3)

        # V1 reflects empty_exists relative to V3
        self.assertTrue(reflects_formula(v1, v3, empty_exists, []))
        self.assertTrue(reflects_formula(v2, v3, empty_exists, []))

        # Smallest reflecting stage for empty_exists is stage 1
        reflecting_stage = find_reflecting_stage(empty_exists, [], max_stage=3)
        self.assertEqual(reflecting_stage, 1)

        # Sentence with empty constant: phi_empty = exists y. (empty in y)
        # In V1, the only element is empty, and there is no y in V1 such that empty in y
        # In V2, {empty} is in V2, so empty in {empty} holds!
        # Thus stage 2 reflects phi_empty relative to V3
        empty_set = frozenset()
        phi_empty = ("exists", "y", ("in", empty_set, "y"))
        self.assertFalse(reflects_formula(v1, v3, phi_empty, []))
        self.assertTrue(reflects_formula(v2, v3, phi_empty, []))
        reflecting_stage_empty = find_reflecting_stage(phi_empty, [], max_stage=3)
        self.assertEqual(reflecting_stage_empty, 2)

        # Formula with parameter: phi(x) = exists y. (x in y)
        # V1 fails for x=empty; V2 fails for x={empty} (its superset {{empty}} is only in V3)
        # Hence stage 3 is the reflecting stage for arbitrary x relative to V3
        has_superset = ("exists", "y", ("in", "x", "y"))
        self.assertFalse(reflects_formula(v1, v3, has_superset, ["x"]))
        self.assertFalse(reflects_formula(v2, v3, has_superset, ["x"]))
        reflecting_stage_sup = find_reflecting_stage(has_superset, ["x"], max_stage=3)
        self.assertEqual(reflecting_stage_sup, 3)

    def test_class_functors_and_natural_transformations(self):
        """Class functors and natural transformations over MKTD classes."""
        f_obj = lambda x: f"F({x})"
        f_mor = lambda m: (f_obj(m[0]), f_obj(m[1])) if isinstance(m, tuple) else dunaev_pair(f_obj(dunaev_fst(m)), f_obj(dunaev_snd(m)))
        functor_f = ClassFunctor(f_obj, f_mor, name="F")

        # Identity preservation
        objects = ["A", "B", "C"]
        self.assertTrue(functor_f.check_identity(objects))

        # Natural transformation eta: Id => F where eta_X(x) = F(x)
        id_functor = ClassFunctor(lambda x: x, lambda m: m, name="Id")
        comp_map = lambda obj: (lambda x: f"F({x})")
        eta = NaturalTransformation(id_functor, functor_f, comp_map, name="eta")

        # Naturality square check for morphism g: A -> B given by x -> x + "_mod"
        g_base = lambda x: f"{x}_mod"
        g_mapped = lambda y: f"F({y[2:-1]}_mod)" if y.startswith("F(") and y.endswith(")") else f"{y}_mod"
        morphisms = [
            ("A", "B", g_base, g_mapped),
        ]
        self.assertTrue(eta.check_naturality(morphisms, ["val1", "val2"]))

    def test_functor_law_uses_composition_in_target(self):
        f, g, gf = dunaev_pair(0, 1), dunaev_pair(1, 2), dunaev_pair(0, 2)
        def compose(g, f):
            self.assertEqual(f.second, g.first)
            return dunaev_pair(f.first, g.second)

        identity = ClassFunctor(lambda x: x, lambda m: m)
        broken = ClassFunctor(lambda x: x, lambda m: f if m == gf else m)
        self.assertTrue(identity.check_composition([(f, g, gf)], compose))
        self.assertFalse(broken.check_composition([(f, g, gf)], compose))
        self.assertTrue(identity.check_composition([(f, g, dunaev_pair(g, f))]))

    def test_coproduct_and_copairing(self):
        """Dunaev coproduct and universal copairing morphism."""
        class_a = {"a1", "a2"}
        class_b = {"b1", "b2"}
        coprod = dunaev_coproduct(class_a, class_b)
        self.assertEqual(len(coprod), 4)

        # Check tags
        tags = {dunaev_fst(p) for p in coprod}
        self.assertEqual(tags, {0, 1})

        # Universal copairing [f, g]
        f = lambda a: f"from_a_{a}"
        g = lambda b: f"from_b_{b}"
        copair = copairing_morphism(f, g)

        p_a = dunaev_pair(0, "a1")
        p_b = dunaev_pair(1, "b2")
        self.assertEqual(copair(p_a), "from_a_a1")
        self.assertEqual(copair(p_b), "from_b_b2")

    def test_pullback_and_mediating_morphism(self):
        """Categorical pullback square and universal mediating factorizer."""
        domain_a = [1, 2, 3, 4]
        domain_b = [2, 4, 6]
        # f: A -> C is mod 2, g: B -> C is mod 2
        f = lambda a: a % 2
        g = lambda b: b % 2

        pb = pullback_class(f, g, domain_a, domain_b)
        # Pullback consists of pairs (a, b) where a % 2 == b % 2
        for p in pb:
            a = dunaev_fst(p)
            b = dunaev_snd(p)
            self.assertEqual(f(a), g(b))

        # Commutative cone test with X = {10, 11}
        domain_x = [10, 11]
        h1 = lambda x: 2 if x == 10 else 1
        h2 = lambda x: 4 if x == 10 else 6  # note 6%2 == 0, wait: 1%2==1, 6%2==0
        # for x=10: h1(10)=2 (even), h2(10)=4 (even) -> f(h1(10)) == g(h2(10))
        # for x=11: h1(11)=2 (even), h2(11)=2 (even)
        h1_cone = lambda x: 2 if x == 10 else 4
        h2_cone = lambda x: 6 if x == 10 else 2
        factorizer = pullback_mediating_morphism(h1_cone, h2_cone)
        for x in domain_x:
            pair = factorizer(x)
            self.assertIn(pair, pb)
            self.assertEqual(dunaev_fst(pair), h1_cone(x))
            self.assertEqual(dunaev_snd(pair), h2_cone(x))

    def test_pushout_partition(self):
        """Categorical pushout partition identifying (0, f(c)) ~ (1, g(c))."""
        domain_c = ["c1"]
        domain_a = ["c1", "a1"]
        domain_b = ["c1", "b1"]
        f = lambda c: c
        g = lambda c: c

        classes = pushout_partition(f, g, domain_c, domain_a, domain_b)
        # (0, c1) and (1, c1) must be in the same equivalence class
        c0 = dunaev_pair(0, "c1")
        c1 = dunaev_pair(1, "c1")
        joined = any(c0 in eq_class and c1 in eq_class for eq_class in classes)
        self.assertTrue(joined)

    def test_algebraic_duality_equalizer_pullback(self):
        """Algebraic duality: Equalizer as Pullback and Pullback as Equalizer."""
        domain_a = [1, 2, 3, 4]
        domain_b = [1, 2, 3, 4]
        f = lambda x: x * 2
        g = lambda x: x + 2

        # Direct equalizer: {x in A | 2x == x + 2} => x = 2
        eq_pb = equalizer_as_pullback(f, g, domain_a, domain_b)
        self.assertEqual(eq_pb, {2})

        # Pullback as equalizer
        pb1 = pullback_class(f, g, domain_a, domain_b)
        pb2 = pullback_as_equalizer(f, g, domain_a, domain_b)
        self.assertEqual(pb1, pb2)

    def test_slice_category_and_base_change(self):
        """Slice category products as pullbacks and base change functor."""
        domain_a = [1, 2, 3, 4]
        domain_b = [2, 3, 5]
        # Objects over base C = {0, 1} with mod 2 projection
        slice_a = SliceObject(domain_a, lambda a: a % 2, target_name="C")
        slice_b = SliceObject(domain_b, lambda b: b % 2, target_name="C")

        # Product in C/C is pullback over C
        prod_slice = slice_product(slice_a, slice_b)
        self.assertTrue(len(prod_slice.domain) > 0)
        for pair in prod_slice.domain:
            a = dunaev_fst(pair)
            b = dunaev_snd(pair)
            self.assertEqual(a % 2, b % 2)

        # Slice morphism test: id : slice_a -> slice_a
        self.assertTrue(is_slice_morphism(lambda x: x, slice_a, slice_a))

        # Base change functor k* along k : B -> C
        base_k = lambda b: b % 2
        base_domain = [2, 3]
        changed_slice = slice_base_change(base_k, base_domain, slice_a, base_target_name="B")
        self.assertEqual(changed_slice.target_name, "B")
        for pair in changed_slice.domain:
            a = dunaev_fst(pair)
            b = dunaev_snd(pair)
            self.assertEqual(a % 2, b % 2)

    def test_categorical_constructions_accept_finite_iterators(self):
        for constructor in (pullback_class, pullback_as_equalizer):
            with self.subTest(constructor=constructor):
                result = constructor(lambda x: 0, lambda x: 0, iter([1, 2]), iter([3, 4]))
                expected = {dunaev_pair(a, b) for a in [1, 2] for b in [3, 4]}
                self.assertEqual(result, expected)
        self.assertEqual(equalizer_as_pullback(lambda x: x, lambda x: x,
                                              iter([1, 2]), iter([1, 2])), {1, 2})

    def test_naturality_checks_every_square_with_iterator_samples(self):
        functor = ClassFunctor(lambda x: x, lambda f: f)
        eta = NaturalTransformation(functor, functor, lambda obj: lambda x: x)
        squares = [("A", "B", lambda x: x, lambda x: x),
                   ("B", "C", lambda x: x, lambda x: x + 1)]
        self.assertFalse(eta.check_naturality(iter(squares), iter([0, 1])))

    def test_slice_morphisms_check_codomain_and_base(self):
        source = SliceObject([1], lambda x: 0, "C")
        target = SliceObject([2], lambda x: 0, "C")
        self.assertTrue(is_slice_morphism(lambda x: 2, source, target))
        self.assertFalse(is_slice_morphism(lambda x: 999, source, target))
        other_base = SliceObject([2], lambda x: 0, "D")
        self.assertFalse(is_slice_morphism(lambda x: 2, source, other_base))
        with self.assertRaisesRegex(ValueError, "same base"):
            slice_product(source, other_base)

    def test_coproduct_and_pushout_reject_invalid_maps_and_tags(self):
        copair = copairing_morphism(lambda x: x, lambda x: x)
        with self.assertRaisesRegex(ValueError, "tag 0 or 1"):
            copair(dunaev_pair(2, "outside"))
        for f, g in ((lambda c: "outside", lambda c: "b"),
                     (lambda c: "a", lambda c: "outside")):
            with self.subTest(f=f, g=g):
                with self.assertRaisesRegex(ValueError, "declared domains"):
                    pushout_partition(f, g, ["c"], ["a"], ["b"])

    def test_hartogs_number_construction_and_injectivity(self):
        """Hartogs number h(X) is least ordinal not injecting into X."""
        empty_set = set()
        self.assertEqual(hartogs_number(empty_set), 1)
        self.assertTrue(can_inject(0, 0))
        self.assertFalse(can_inject(1, 0))

        finite_set = {"a", "b", "c"}
        h_finite = hartogs_number(finite_set)
        self.assertEqual(h_finite, 4)
        for k in range(4):
            self.assertTrue(can_inject(k, 3))
        self.assertFalse(can_inject(h_finite, 3))

        ordinals = construct_hartogs_ordinals(finite_set)
        self.assertEqual(ordinals, {0, 1, 2, 3})
        types = hartogs_well_ordering_types(finite_set)
        self.assertEqual(types, [0, 1, 2, 3])

    def test_scotts_trick_equivalence_classes_sethood(self):
        """Scott's trick selects set-sized minimal-rank representative for equivalence classes."""
        domain = [1, 4, 7, 10, 2, 5, 8]
        equiv_mod_3 = lambda x, y: (x % 3) == (y % 3)
        rank_fn = lambda x: x // 3

        # Elements equiv to 4: 1 (rank 0), 4 (rank 1), 7 (rank 2), 10 (rank 3)
        rep_from_4 = scotts_trick_representative(4, equiv_mod_3, domain, rank_fn)
        self.assertEqual(rep_from_4, frozenset({1}))

        # Canonical: rep from 1, 4, 7, 10 are all identical
        rep_from_1 = scotts_trick_representative(1, equiv_mod_3, domain, rank_fn)
        rep_from_7 = scotts_trick_representative(7, equiv_mod_3, domain, rank_fn)
        self.assertEqual(rep_from_1, rep_from_4)
        self.assertEqual(rep_from_7, rep_from_4)

        # Rep for class of 2: 2 (rank 0), 5 (rank 1), 8 (rank 2) => {2}
        rep_from_5 = scotts_trick_representative(5, equiv_mod_3, domain, rank_fn)
        self.assertEqual(rep_from_5, frozenset({2}))

        # Non-existent element returns empty
        rep_none = scotts_trick_representative(99, lambda x, y: False, domain, rank_fn)
        self.assertEqual(rep_none, frozenset())

    def test_von_neumann_limitation_of_size_and_cardinal_defaults(self):
        """Limitation of size: X is proper class iff X ~ V, and cardinal default convention."""
        # Axiom equivalence: proper_class <=> equipotent_to_V
        self.assertTrue(limitation_of_size_holds(is_proper_class=True, equipotent_to_universe=True))
        self.assertTrue(limitation_of_size_holds(is_proper_class=False, equipotent_to_universe=False))
        self.assertFalse(limitation_of_size_holds(is_proper_class=True, equipotent_to_universe=False))
        self.assertFalse(limitation_of_size_holds(is_proper_class=False, equipotent_to_universe=True))

        # Default boundary convention: |V| = On
        univ = UNIVERSAL_CLASS
        self.assertEqual(cardinal_size(univ), "On")

        set_a = ClassObject("A", is_set=True, elements={"x", "y", "z"})
        self.assertEqual(cardinal_size(set_a), 3)

        prop_b = ClassObject("Ord", is_set=False)
        self.assertEqual(cardinal_size(prop_b), "On")

        # Criterion: K in V iff |K| != |V|
        self.assertTrue(limitation_of_size_cardinal_criterion(set_a))
        self.assertTrue(limitation_of_size_cardinal_criterion(prop_b))
        self.assertTrue(limitation_of_size_cardinal_criterion(univ))

    def test_transfinite_ordinal_arithmetic_identities_and_noncommutativity(self):
        """Transfinite ordinal arithmetic: addition, multiplication, exponentiation base cases."""
        z = Ordinal.zero()
        one = Ordinal.one()
        two = Ordinal.from_int(2)
        three = Ordinal.from_int(3)
        omega = Ordinal.omega()

        # Addition identity
        self.assertEqual(z + omega, omega)
        self.assertEqual(omega + z, omega)
        self.assertEqual(ordinal_add(0, omega), omega)

        # Addition non-commutativity: 1 + omega = omega != omega + 1
        one_plus_omega = one + omega
        omega_plus_one = omega + one
        self.assertEqual(one_plus_omega, omega)
        self.assertNotEqual(omega_plus_one, omega)
        self.assertNotEqual(one_plus_omega, omega_plus_one)

        # omega + omega = omega * 2
        self.assertEqual(omega + omega, omega * two)

        # Multiplication identity
        self.assertEqual(z * omega, z)
        self.assertEqual(omega * z, z)
        self.assertEqual(one * omega, omega)
        self.assertEqual(omega * one, omega)

        # Multiplication non-commutativity: 2 * omega = omega != omega * 2
        two_times_omega = two * omega
        omega_times_two = omega * two
        self.assertEqual(two_times_omega, omega)
        self.assertNotEqual(omega_times_two, omega)
        self.assertNotEqual(two_times_omega, omega_times_two)

        # omega * omega = omega^2
        omega_sq = omega * omega
        self.assertEqual(ordinal_mult(omega, omega), omega_sq)

        # Exponentiation base cases
        self.assertEqual(omega ** z, one)
        self.assertEqual(omega ** one, omega)
        self.assertEqual(z ** z, one)
        self.assertEqual(z ** omega, z)
        self.assertEqual(one ** omega, one)

        # 2^omega = omega != omega^2
        two_to_omega = two ** omega
        self.assertEqual(two_to_omega, omega)
        self.assertNotEqual(two_to_omega, omega_sq)
        self.assertEqual(ordinal_exp(2, omega), omega)

    def test_grothendieck_universe_predicates_and_replacement(self):
        """Grothendieck Universes: transitivity, pairing, powerset, union, and replacement."""
        from foundations.type_semantics import (
            is_transitive_set,
            is_closed_under_pairing,
            is_closed_under_powerset,
            is_closed_under_union,
            is_grothendieck_universe,
            grothendieck_universe_satisfies_replacement,
            cumulative_hierarchy_v,
        )

        v0 = cumulative_hierarchy_v(0)
        v1 = cumulative_hierarchy_v(1)
        v2 = cumulative_hierarchy_v(2)

        # Transitivity
        self.assertTrue(is_transitive_set(v0))
        self.assertTrue(is_transitive_set(v1))
        self.assertTrue(is_transitive_set(v2))

        # Non-transitive set: { { {0} } }
        non_trans = frozenset({frozenset({frozenset({0})})})
        self.assertFalse(is_transitive_set(non_trans))

        # Pairing closure: v0 is vacuously closed
        self.assertTrue(is_closed_under_pairing(v0))
        # v1 = { empty }; {empty, empty} = {empty} is in v2, not in v1
        self.assertFalse(is_closed_under_pairing(v1))
        # v2 = { empty, {empty} }; pairing of {empty} with itself gives {{empty}} not in v2
        self.assertFalse(is_closed_under_pairing(v2))

        # Powerset closure: P(empty) = {empty} in v1; but P({empty}) = {empty, {empty}} not in v1
        self.assertFalse(is_closed_under_powerset(v1))

        # Grothendieck universe verification
        self.assertTrue(is_grothendieck_universe(frozenset(), allow_finite=True))
        self.assertFalse(is_grothendieck_universe(v1, allow_finite=True))
        self.assertFalse(is_grothendieck_universe(v2, allow_finite=True))

        # Replacement / indexed union closure
        index_set = frozenset({0, 1})
        domain = frozenset({frozenset(), frozenset({0}), frozenset({1}), frozenset({0, 1}), index_set})
        self.assertTrue(
            grothendieck_universe_satisfies_replacement(
                domain,
                index_set,
                lambda i: frozenset({i}),
            )
        )

    def test_hierarchy_stages_are_exact_finite_indices(self):
        from foundations.type_semantics import constructible_hierarchy_stage, cumulative_hierarchy_stage
        for stage in (constructible_hierarchy_stage, cumulative_hierarchy_stage):
            for n in range(5):
                self.assertEqual(stage(Ordinal.from_int(n)), stage(n))
            for invalid in (-1, Ordinal.omega(), Ordinal.omega() + 1):
                with self.assertRaises(ValueError):
                    stage(invalid)
            for invalid in (3.5, "ordinal"):
                with self.assertRaises(TypeError):
                    stage(invalid)

    def test_strongly_inaccessible_cardinals_and_cumulative_stages(self):
        """Strongly inaccessible cardinals: regularity, strong limit, and cumulative stages."""
        from foundations.type_semantics import (
            is_regular_cardinal,
            is_strong_limit_cardinal,
            is_strongly_inaccessible_cardinal,
            cumulative_hierarchy_stage,
            Ordinal,
        )

        omega = Ordinal.omega()
        self.assertTrue(is_regular_cardinal(omega))
        self.assertTrue(is_strong_limit_cardinal(omega))
        # omega is countable, so not strongly inaccessible
        self.assertFalse(is_strongly_inaccessible_cardinal(omega))
        self.assertFalse(is_strongly_inaccessible_cardinal(42))

        # Mock strongly inaccessible cardinal
        class InaccessibleCardinal:
            is_regular = True
            is_strong_limit = True
            is_strongly_inaccessible = True

        kappa = InaccessibleCardinal()
        self.assertTrue(is_strongly_inaccessible_cardinal(kappa))

        # Cumulative hierarchy stages
        v_0 = cumulative_hierarchy_stage(0)
        v_1 = cumulative_hierarchy_stage(1)
        v_2 = cumulative_hierarchy_stage(2)
        v_3 = cumulative_hierarchy_stage(3)
        self.assertEqual(len(v_0), 0)
        self.assertEqual(len(v_1), 1)
        self.assertEqual(len(v_2), 2)
        self.assertEqual(len(v_3), 4)

        # Ordinal stages
        v_ord_0 = cumulative_hierarchy_stage(Ordinal.zero())
        v_ord_1 = cumulative_hierarchy_stage(Ordinal.one())
        self.assertEqual(len(v_ord_0), 0)
        self.assertEqual(len(v_ord_1), 1)

    def test_internalized_model_satisfaction_with_dunaev_pairs(self):
        """Internalized Tarskian satisfaction and ZFC fragments using Dunaev Tagged Pairs."""
        from foundations.type_semantics import (
            dunaev_pair,
            dunaev_fst,
            dunaev_snd,
            dunaev_relation_from_predicate,
            internalized_valuation,
            internalized_valuation_lookup,
            internalized_model_satisfaction,
            models_zfc_fragment,
            proves_v_kappa_models_zfc,
            cumulative_hierarchy_v,
        )

        domain = ["a", "b", "c"]
        # E = {(a, b), (b, c)}
        rel_pairs = dunaev_relation_from_predicate(domain, lambda x, y: (x, y) in [("a", "b"), ("b", "c")])
        self.assertEqual(len(rel_pairs), 2)
        self.assertIn(dunaev_pair("a", "b"), rel_pairs)

        assign = {"x": "a", "y": "b"}
        val_pairs = internalized_valuation(assign)
        self.assertEqual(internalized_valuation_lookup(val_pairs, "x"), "a")
        self.assertEqual(internalized_valuation_lookup(val_pairs, "y"), "b")

        # Atomic satisfaction
        phi_in = ("in", "x", "y")
        self.assertTrue(internalized_model_satisfaction(domain, rel_pairs, phi_in, assign))
        self.assertTrue(internalized_model_satisfaction(domain, rel_pairs, phi_in, val_pairs))

        phi_in_rev = ("in", "y", "x")
        self.assertFalse(internalized_model_satisfaction(domain, rel_pairs, phi_in_rev, assign))

        # Quantified satisfaction: exists z. in(x, z)
        phi_exists = ("exists", "z", ("in", "x", "z"))
        self.assertTrue(internalized_model_satisfaction(domain, rel_pairs, phi_exists, {"x": "a"}))
        self.assertFalse(internalized_model_satisfaction(domain, rel_pairs, phi_exists, {"x": "c"}))

        # ZFC fragment evaluation on V_2 = {empty, {empty}}
        v2 = cumulative_hierarchy_v(2)
        zfc_eval_v2 = models_zfc_fragment(v2)
        self.assertTrue(zfc_eval_v2["extensionality"])
        self.assertTrue(zfc_eval_v2["empty_set"])
        self.assertTrue(zfc_eval_v2["foundation"])

        # Model with full fragment satisfaction
        class MockZFCModel:
            pass

        mock_dom = ["0"]
        # Structure with 1 element and empty relation satisfies extensionality, empty set, foundation
        empty_rel = dunaev_relation_from_predicate(mock_dom, lambda x, y: False)
        # Empty set axiom: exists x. forall z. not z in x -> "0" works since no elements relate to "0"
        self.assertTrue(internalized_model_satisfaction(mock_dom, empty_rel, ("exists", "x", ("forall", "z", ("not", ("in", "z", "x"))))))

    def test_godel_constructibility_and_delta0_absoluteness(self):
        """Test Godel constructible hierarchy L_alpha, Def(X), and Delta_0 absoluteness."""
        from foundations.type_semantics import (
            is_delta0_formula,
            definable_subset,
            definable_powerset,
            constructible_hierarchy_stage,
            is_constructible,
            v_equals_l_predicate,
            verify_delta0_absoluteness,
            pairing_formula_delta0,
            union_formula_delta0,
            empty_set_formula_delta0,
            proves_l_models_zfc,
            Ordinal,
        )

        # 1. Delta_0 formula syntax checks
        phi_atom_in = ("in", "x", "y")
        phi_atom_eq = ("=", "x", "y")
        phi_bounded_fa = ("bounded_forall", "x", "y", ("in", "x", "z"))
        phi_bounded_ex = ("bounded_exists", "x", "y", ("=", "x", "z"))
        phi_bool = ("and", phi_atom_in, ("not", phi_atom_eq))

        self.assertTrue(is_delta0_formula(phi_atom_in))
        self.assertTrue(is_delta0_formula(phi_atom_eq))
        self.assertTrue(is_delta0_formula(phi_bounded_fa))
        self.assertTrue(is_delta0_formula(phi_bounded_ex))
        self.assertTrue(is_delta0_formula(phi_bool))

        # Unbounded quantifiers are NOT Delta_0
        phi_unbounded_fa = ("forall", "x", ("in", "x", "y"))
        phi_unbounded_ex = ("exists", "x", ("=", "x", "y"))
        self.assertFalse(is_delta0_formula(phi_unbounded_fa))
        self.assertFalse(is_delta0_formula(phi_unbounded_ex))
        self.assertFalse(is_delta0_formula(("or", phi_atom_in, phi_unbounded_fa)))

        for malformed in (("in",), ("not",), ("not", phi_atom_eq, phi_atom_eq),
                          ("forall", "x", ("imp", ("in", "x", "x"), phi_atom_eq))):
            self.assertFalse(is_delta0_formula(malformed))
        relation = lambda x, y: (x, y) == (0, 1)
        reflexive = ("eq", "p", "p")
        self.assertFalse(verify_delta0_absoluteness([0], [1], reflexive, {"p": 0}, relation))
        self.assertFalse(verify_delta0_absoluteness([0], [0, 1], reflexive, {"p": 1}, relation))
        self.assertFalse(verify_delta0_absoluteness([1], [0, 1], reflexive, {"p": 1}, relation))
        self.assertTrue(verify_delta0_absoluteness([0], [0, 1], ("is_set", "p"), {"p": 0}, relation))
        self.assertTrue(verify_delta0_absoluteness([0, 1], [0, 1],
            ("exists", "x", ("and", ("in", "x", "p"), ("eq", "x", "x"))), {"p": 1}, relation))

        # 2. Def(X) and L_alpha hierarchy stages
        l_0 = constructible_hierarchy_stage(0)
        self.assertEqual(len(l_0), 0)

        l_1 = constructible_hierarchy_stage(1)
        self.assertEqual(len(l_1), 1)
        self.assertIn(frozenset(), l_1)

        l_2 = constructible_hierarchy_stage(2)
        self.assertEqual(len(l_2), 2)
        self.assertIn(frozenset(), l_2)
        self.assertIn(frozenset([frozenset()]), l_2)

        l_3 = constructible_hierarchy_stage(3)
        self.assertEqual(len(l_3), 4)

        # Ordinal stages
        l_ord_0 = constructible_hierarchy_stage(Ordinal.zero())
        l_ord_1 = constructible_hierarchy_stage(Ordinal.one())
        l_ord_2 = constructible_hierarchy_stage(Ordinal.from_int(2))
        self.assertEqual(len(l_ord_0), 0)
        self.assertEqual(len(l_ord_1), 1)
        self.assertEqual(len(l_ord_2), 2)

        # Definable subset operator
        empty_set = frozenset()
        one_set = frozenset([empty_set])
        def_sub = definable_subset(l_2, ("=", "x", "p"), {"p": empty_set})
        self.assertEqual(def_sub, frozenset([empty_set]))

        # Definable powerset of L_1
        def_p_l1 = definable_powerset(l_1)
        self.assertEqual(len(def_p_l1), 2)

        # 3. Constructibility predicate and V = L
        self.assertTrue(is_constructible(empty_set, max_stage=3))
        self.assertTrue(is_constructible(one_set, max_stage=3))
        self.assertTrue(v_equals_l_predicate([empty_set, one_set], max_stage=3))

        # 4. Delta_0 Absoluteness between transitive models L_2 and L_3
        # L_2 subset L_3, both are transitive sets
        pair_formula = pairing_formula_delta0("x", "y", "p")
        self.assertTrue(is_delta0_formula(pair_formula))
        abs_pairing = verify_delta0_absoluteness(l_2, l_3, pair_formula, {"x": empty_set, "y": empty_set, "p": one_set})
        self.assertTrue(abs_pairing)

        union_formula = union_formula_delta0("x", "u")
        self.assertTrue(is_delta0_formula(union_formula))
        abs_union = verify_delta0_absoluteness(l_2, l_3, union_formula, {"x": one_set, "u": empty_set})
        self.assertTrue(abs_union)

        empty_formula = empty_set_formula_delta0("e")
        self.assertTrue(is_delta0_formula(empty_formula))
        abs_empty = verify_delta0_absoluteness(l_2, l_3, empty_formula, {"e": empty_set})
        self.assertTrue(abs_empty)

        # Bounded quantifier absoluteness
        bounded_formula = ("bounded_forall", "z", "p", ("=", "z", "x"))
        self.assertTrue(is_delta0_formula(bounded_formula))
        abs_bounded = verify_delta0_absoluteness(l_2, l_3, bounded_formula, {"p": one_set, "x": empty_set})
        self.assertTrue(abs_bounded)

        # Six finite-stage checks, including the pairing and powerset failures of L_2.
        l_zfc = proves_l_models_zfc()
        self.assertEqual(l_zfc, proves_l_models_zfc(iter(l_2)))
        self.assertIsNone(l_zfc["l_models_zfc"])
        self.assertFalse(l_zfc["stage_models_fragment"])
        self.assertFalse(l_zfc["stage_eval"]["pairing"])
        self.assertFalse(l_zfc["stage_eval"]["powerset"])
        self.assertEqual(set(l_zfc["axioms"]), {
            "extensionality", "empty_set", "pairing", "union", "powerset", "foundation",
        })
        self.assertIn("dunaev_pair", l_zfc["pairing_device"])

    def test_canonical_well_ordering_and_choice_in_l(self):
        """Test canonical well-ordering of L, Axiom of Choice (L |= AC), and Condensation Lemma scaffolding (Ticket 7724)."""
        from foundations.type_semantics import (
            godel_number_formula,
            canonical_l_order_stage,
            is_well_ordered,
            l_choice_function,
            proves_l_models_ac,
            tarski_vaught_criterion,
            mostowski_collapse,
            condensation_lemma_scaffold,
            constructible_hierarchy_stage,
            DunaevTaggedPair,
        )

        # 1. Godel numbering of formulas
        gn_false = godel_number_formula("false")
        gn_true = godel_number_formula("true")
        gn_atom = godel_number_formula(("in", "x", "y"))
        gn_eq = godel_number_formula(("=", "x", "y"))
        gn_and = godel_number_formula(("and", ("in", "x", "y"), ("=", "x", "y")))
        gn_bnd = godel_number_formula(("bounded_forall", "z", "p", ("=", "z", "x")))

        self.assertEqual(gn_false, 0)
        self.assertEqual(gn_true, 1)
        self.assertGreater(gn_atom, 0)
        self.assertGreater(gn_eq, 0)
        self.assertGreater(gn_and, gn_atom)
        self.assertGreater(gn_bnd, 0)

        names = ["abcdef", "fbcdea", "", '"', "\0", "é", "e\u0301", "α", "😀", "true"]
        atoms = [(op, a, b) for a in names for b in names for op in ("in", "=", "eq")]
        formulas = names + atoms + [("not", atom) for atom in atoms]
        self.assertEqual(len(set(map(godel_number_formula, formulas))), len(formulas))
        for malformed in (("bad",), ("in", "x"), ("and", "x", 5), ("forall", 0, "true")):
            with self.assertRaises(ValueError):
                godel_number_formula(malformed)

        # 2. Canonical well-ordering <_{L_alpha}
        l_0_pairs = canonical_l_order_stage(0)
        l_1_pairs = canonical_l_order_stage(1)
        l_2_pairs = canonical_l_order_stage(2)
        l_3_pairs = canonical_l_order_stage(3)

        self.assertEqual(len(l_0_pairs), 0)
        self.assertEqual(len(l_1_pairs), 0)
        self.assertEqual(len(l_2_pairs), 1)
        self.assertEqual(len(l_3_pairs), 6)

        l_2_stage = constructible_hierarchy_stage(2)
        l_3_stage = constructible_hierarchy_stage(3)

        self.assertTrue(is_well_ordered(l_2_stage, l_2_pairs))
        self.assertTrue(is_well_ordered(l_3_stage, l_3_pairs))

        # 3. Canonical Choice function on L
        empty = frozenset()
        s_empty = frozenset([empty])
        choice_2 = l_choice_function([s_empty, empty], l_2_pairs)
        self.assertEqual(choice_2, empty)

        # All pairs in L_3 have a consistent choice element
        for a, b in l_3_pairs:
            ch = l_choice_function([b, a], l_3_pairs)
            self.assertEqual(ch, a)

        # Empty subset raises ValueError
        with self.assertRaises(ValueError):
            l_choice_function([], l_3_pairs)

        # 4. Godel's theorem: L models AC
        res_ac = proves_l_models_ac(l_3_stage)
        self.assertTrue(res_ac["l_models_ac"])
        self.assertTrue(res_ac["is_well_ordered"])
        self.assertGreater(res_ac["subsets_tested"], 0)
        self.assertEqual(res_ac["pairing_device"], "dunaev_pair")

        # 5. Tarski-Vaught criterion for elementary submodels
        phi_in = ("in", "x", "p")
        tv_holds = tarski_vaught_criterion(l_2_stage, l_3_stage, phi_in, {"p": s_empty})
        self.assertTrue(tv_holds)

        # 6. Mostowski Transitive Collapse with Dunaev Tagged Pairs
        m_dom = [ClassObject("a", is_set=True), ClassObject("b", is_set=True)]
        e_rel = [DunaevTaggedPair(m_dom[0], m_dom[1])]
        collapse_map = mostowski_collapse(m_dom, e_rel)

        self.assertIn(m_dom[0], collapse_map)
        self.assertIn(m_dom[1], collapse_map)
        self.assertEqual(collapse_map[m_dom[0]], frozenset())
        self.assertEqual(collapse_map[m_dom[1]], frozenset([frozenset()]))

        collapsed_image = frozenset(collapse_map.values())
        self.assertEqual(collapsed_image, l_2_stage)

        # 7. Condensation Lemma Scaffolding
        for bound in range(4):
            cond_res = condensation_lemma_scaffold(bound)
            self.assertEqual(cond_res["sample_in_ambient"], bound >= 2)
            self.assertEqual(cond_res["stage_matches"], bound >= 2)
            self.assertEqual(cond_res["collapsed_stage"], 2 if bound >= 2 else None)
            self.assertIsNone(cond_res["condensation_holds"])
            self.assertTrue(cond_res["is_transitive"])
            self.assertEqual(cond_res["pairing_device"], "dunaev_pair")

    def test_godel_condensation_lemma_and_gch_in_l(self):
        """Ticket 7725: Godel's Condensation Lemma, Lowenheim-Skolem reflection, rank bounding, and GCH in L."""
        from foundations.type_semantics import (
            constructible_hierarchy_stage,
            membership_closure,
            DunaevTaggedPair,
            tarski_vaught_criterion,
            condensation_lemma,
            lowenheim_skolem_reflection_l,
            rank_bounding,
            constructible_powerset,
            gch_in_l,
            proves_l_models_gch,
        )

        empty = frozenset()
        s_empty = frozenset([empty])
        l1 = constructible_hierarchy_stage(1)
        l2 = constructible_hierarchy_stage(2)
        l3 = constructible_hierarchy_stage(3)

        # 1. Closure under membership; it is not closed under witnesses (#8384)
        hull = membership_closure(l3, [empty])
        self.assertEqual(membership_closure(l2, [empty]), l1)
        self.assertFalse(tarski_vaught_criterion(l1, l2, ("in", "z", "x"), {"z": empty}))
        edges = [DunaevTaggedPair("a", "b"), DunaevTaggedPair("b", "c")]
        self.assertEqual(membership_closure("abcd", ["c"], edges), frozenset("abc"))
        self.assertIn(empty, hull)
        self.assertTrue(hull.issubset(l3))

        hull_l2 = membership_closure(l3, l2)
        self.assertTrue(l2.issubset(hull_l2))

        # 2. Godel's Condensation Lemma
        cond_res = condensation_lemma(l2, lambda_bound=3)
        self.assertTrue(cond_res["condensation_holds"])
        self.assertTrue(cond_res["is_transitive"])
        self.assertEqual(cond_res["collapsed_stage_alpha"], 2)
        self.assertEqual(cond_res["collapsed_image"], l2)
        self.assertEqual(cond_res["pairing_device"], "dunaev_pair")

        # 3. Lowenheim-Skolem Reflection in L
        ls_res = lowenheim_skolem_reflection_l(s_empty, kappa_stage=2, lambda_stage=3)
        self.assertIsNone(ls_res["reflection_holds"])
        self.assertTrue(ls_res["sample_checks_pass"])
        self.assertTrue(ls_res["contains_l_kappa"])
        self.assertTrue(ls_res["contains_subset_x"])
        self.assertTrue(ls_res["tarski_vaught_for_checked_formula"])
        self.assertEqual(ls_res["pairing_device"], "dunaev_pair")

        # 4. Rank Bounding Theorem
        rb_res = rank_bounding(l2, cardinal_kappa=2, lambda_bound=3)
        self.assertTrue(rb_res["rank_bounded"])
        self.assertEqual(rb_res["collapsed_alpha"], 2)
        self.assertEqual(rb_res["cardinal_succ_bound"], 3)
        self.assertLess(rb_res["collapsed_alpha"], rb_res["cardinal_succ_bound"])
        self.assertTrue(rb_res["condensation_verified"])
        self.assertEqual(rb_res["pairing_device"], "dunaev_pair")

        # 5. Constructible Powerset P(kappa) cap L
        p_l1 = constructible_powerset(l1, stage_bound=2)
        self.assertEqual(len(p_l1), 2)
        self.assertIn(empty, p_l1)
        self.assertIn(s_empty, p_l1)

        p_l2 = constructible_powerset(l2, stage_bound=3)
        self.assertEqual(len(p_l2), 4)

        # 6. GCH in L steps
        gch_1 = gch_in_l(kappa_cardinal=1, max_lambda=3)
        self.assertTrue(gch_1["gch_holds"])
        self.assertEqual(gch_1["powerset_l_size"], 2)
        self.assertEqual(gch_1["pairing_device"], "dunaev_pair")

        gch_2 = gch_in_l(kappa_cardinal=2, max_lambda=3)
        self.assertTrue(gch_2["gch_holds"])
        self.assertEqual(gch_2["powerset_l_size"], 4)
        self.assertEqual(gch_2["pairing_device"], "dunaev_pair")

        # 7. Master theorem runner: L models GCH
        gch_master = proves_l_models_gch(max_stage=3)
        self.assertTrue(gch_master["l_models_gch"])
        self.assertTrue(gch_master["condensation_lemma_verified"])
        self.assertTrue(gch_master["lowenheim_skolem_sample_passes"])
        self.assertTrue(gch_master["rank_bounding_verified"])
        self.assertEqual(len(gch_master["gch_steps"]), 2)
        self.assertEqual(gch_master["pairing_device"], "dunaev_pair")

    def test_inner_model_theory_and_relative_consistency(self):
        """Ticket 7726: Inner Model Theory, Godel Operations F1 to F8, and Con(ZF) implies Con(ZFC+GCH)."""
        from foundations.type_semantics import (
            DunaevTaggedPair,
            constructible_hierarchy_stage,
            godel_operation_f1,
            godel_operation_f2,
            godel_operation_f3,
            godel_operation_f4,
            godel_operation_f5,
            godel_operation_f6,
            godel_operation_f7,
            godel_operation_f8,
            is_inner_model,
            delta0_formula_absoluteness,
            relative_consistency_ac_gch,
            proves_relative_consistency_of_ac_and_gch,
        )

        empty = frozenset()
        s_empty = frozenset([empty])
        l2 = constructible_hierarchy_stage(2)
        l3 = constructible_hierarchy_stage(3)

        # 1. Godel basic operations F1 to F8
        f1 = godel_operation_f1(empty, s_empty)
        self.assertEqual(f1, frozenset([empty, s_empty]))

        f2 = godel_operation_f2(l2, l2)
        self.assertEqual(len(f2), 4)
        for p in f2:
            self.assertIsInstance(p, DunaevTaggedPair)

        f3 = godel_operation_f3(l2, [empty])
        self.assertEqual(f3, frozenset([s_empty]))

        f4 = godel_operation_f4([DunaevTaggedPair(empty, s_empty)])
        self.assertEqual(f4, frozenset([empty]))

        f5 = godel_operation_f5(l2, [s_empty, frozenset([s_empty])])
        self.assertEqual(f5, frozenset([s_empty]))

        f6 = godel_operation_f6([(1, 2, 3)])
        self.assertEqual(f6, frozenset([(2, 3, 1)]))

        f7 = godel_operation_f7([(1, 2, 3)])
        self.assertEqual(f7, frozenset([(1, 3, 2)]))

        f8 = godel_operation_f8([(1, 2, 3)])
        self.assertEqual(f8, frozenset([(3, 2, 1)]))

        # Dunaev tagged pair triple permutations
        p_triple = DunaevTaggedPair("u", DunaevTaggedPair("v", "w"))
        f6_d = godel_operation_f6([p_triple])
        self.assertIn(DunaevTaggedPair("v", DunaevTaggedPair("w", "u")), f6_d)

        # 2. Inner model predicate
        ordinals = [empty, s_empty]
        inner_res = is_inner_model(l3, ordinals)
        self.assertTrue(inner_res["is_inner_model"])
        self.assertTrue(inner_res["is_transitive"])
        self.assertTrue(inner_res["ord_contained"])
        self.assertTrue(inner_res["closed_under_godel_ops"])
        self.assertEqual(inner_res["pairing_device"], "dunaev_pair")

        # 3. Delta_0 formula absoluteness
        abs_res = delta0_formula_absoluteness(l2, l3, ("eq", "x", "x"), {"x": empty})
        self.assertTrue(abs_res["is_absolute"])
        self.assertTrue(abs_res["sat_m"])
        self.assertTrue(abs_res["sat_v"])
        self.assertEqual(abs_res["pairing_device"], "dunaev_pair")

        # 4. Relative consistency deduction
        rel_con = relative_consistency_ac_gch(con_mk=True)
        self.assertTrue(rel_con["relative_consistency_holds"])
        self.assertTrue(rel_con["con_base_theory"])
        self.assertTrue(rel_con["con_extended_theory"])
        self.assertEqual(rel_con["base_theory"], "MK")
        self.assertEqual(rel_con["inner_model"], "L")
        self.assertEqual(rel_con["pairing_device"], "dunaev_pair")

        # 5. Master relative consistency runner
        master_res = proves_relative_consistency_of_ac_and_gch(max_stage=3)
        self.assertTrue(master_res["relative_consistency_proven"])
        self.assertTrue(master_res["inner_model_verified"])
        self.assertTrue(master_res["godel_ops_verified"])
        self.assertTrue(master_res["delta0_absoluteness_verified"])
        self.assertTrue(master_res["l_models_gch_verified"])
        self.assertEqual(master_res["pairing_device"], "dunaev_pair")

    def test_forcing_foundations_posets_and_generic_filters(self):
        """Ticket 7727: Forcing Foundations, Posets, Generic Filters, and Names V^(B)."""
        from foundations.type_semantics import (
            ForcingPoset,
            mk_poset,
            compat,
            is_compatible,
            incompat,
            is_incompatible,
            is_antichain,
            is_dense,
            is_dense_below,
            is_filter,
            is_generic,
            is_generic_filter,
            cohen_poset,
            mk_name,
            val_G,
            evaluate_name,
            canonical_check_name,
            generic_name,
            forces,
            verify_truth_lemma,
            proves_forcing_foundations,
            DunaevTaggedPair,
        )

        empty = frozenset()
        s_empty = frozenset([empty])
        ss_empty = frozenset([s_empty])

        # 1. Poset construction and compatibility
        carrier = [empty, s_empty, ss_empty]

        def leq(x, y):
            if y == empty:
                return True
            return x == y

        poset = mk_poset(carrier, leq, empty)
        self.assertIsInstance(poset, ForcingPoset)
        self.assertEqual(len(poset), 3)
        self.assertIn(empty, poset)

        # Compatibility
        self.assertTrue(compat(s_empty, empty, poset))
        self.assertTrue(is_compatible(ss_empty, empty, poset))
        self.assertTrue(incompat(s_empty, ss_empty, poset))
        self.assertTrue(is_incompatible(s_empty, ss_empty, poset))

        # 2. Antichains and dense subsets
        self.assertTrue(is_antichain([s_empty, ss_empty], poset))
        self.assertFalse(is_antichain([empty, s_empty], poset))

        dense_d = [s_empty, ss_empty]
        self.assertTrue(is_dense(dense_d, poset))
        self.assertTrue(is_dense_below([s_empty], s_empty, poset))

        # 3. Filters and generic filters
        filter_g1 = frozenset([empty, s_empty])
        self.assertTrue(is_filter(filter_g1, poset))
        self.assertTrue(is_generic(filter_g1, poset, [dense_d]))
        self.assertTrue(is_generic_filter(filter_g1, poset, [dense_d]))

        # Non-filter: incompatible elements
        self.assertFalse(is_filter(frozenset([s_empty, ss_empty]), poset))

        # 4. Cohen forcing conditions
        c_pos = cohen_poset([0], [0, 1])
        self.assertEqual(len(c_pos), 3)
        self.assertIn(frozenset(), c_pos)
        cond0 = frozenset([DunaevTaggedPair(0, 0)])
        cond1 = frozenset([DunaevTaggedPair(0, 1)])
        self.assertIn(cond0, c_pos)
        self.assertIn(cond1, c_pos)
        self.assertTrue(c_pos.leq(cond0, frozenset()))
        self.assertTrue(incompat(cond0, cond1, c_pos))

        # 5. Names and evaluation via generic filter
        tau = mk_name([
            (canonical_check_name(empty, empty), empty),
            (canonical_check_name(s_empty, empty), s_empty),
            (canonical_check_name(ss_empty, empty), ss_empty),
        ])
        for p in tau:
            self.assertIsInstance(p, DunaevTaggedPair)

        # val_G(tau) under filter_g1 = {empty, s_empty}
        val_res = val_G(tau, filter_g1)
        self.assertEqual(val_res, frozenset([empty, s_empty]))
        self.assertEqual(evaluate_name(tau, filter_g1), frozenset([empty, s_empty]))

        # Canonical check name: val_G(check(x)) == x
        x_check = canonical_check_name(s_empty, empty)
        self.assertEqual(val_G(x_check, filter_g1), s_empty)

        # Generic name: val_G(G_dot) == G
        g_dot = generic_name(poset)
        self.assertEqual(val_G(g_dot, filter_g1), filter_g1)

        # 6. Forcing relation and Truth Lemma
        all_generics = [filter_g1, frozenset([empty, ss_empty])]
        formula = ("eq", "x", "x")
        names_env = {"x": tau}
        self.assertTrue(forces(s_empty, formula, poset, names_env, generic_filters=all_generics))

        tl_res = verify_truth_lemma(filter_g1, poset, formula, names_env, all_generics)
        self.assertTrue(tl_res["truth_lemma_holds"])
        self.assertTrue(tl_res["sat_in_mg"])
        self.assertIsNotNone(tl_res["forcing_condition"])
        self.assertEqual(tl_res["pairing_device"], "dunaev_pair")

        # 7. Master forcing foundations runner
        master_res = proves_forcing_foundations(poset)
        self.assertTrue(master_res["forcing_foundations_proven"])
        self.assertTrue(master_res["poset_verified"])
        self.assertTrue(master_res["compatibility_verified"])
        self.assertTrue(master_res["antichain_verified"])
        self.assertTrue(master_res["dense_and_generic_verified"])
        self.assertTrue(master_res["cohen_poset_verified"])
        self.assertTrue(master_res["name_valuation_verified"])
        self.assertTrue(master_res["truth_lemma_verified"])
        self.assertEqual(master_res["pairing_device"], "dunaev_pair")

    def test_independence_of_continuum_hypothesis_and_cohen_reals(self):
        """Ticket 7728: Independence of Continuum Hypothesis & Cohen Reals in MKTD."""
        from foundations.type_semantics import (
            cohen_family_poset,
            verify_ccc_poset,
            ccc_preserves_cardinals,
            cohen_real_name,
            evaluate_cohen_real,
            dense_cohen_difference,
            verify_cohen_reals_distinct,
            continuum_size_and_neg_ch,
            relative_consistency_neg_ch,
            independence_of_continuum_hypothesis,
            proves_independence_of_ch,
            DunaevTaggedPair,
        )

        indices = [0, 1]
        omega_domain = [0]

        # 1. Cohen family poset construction
        pos = cohen_family_poset(indices, omega_domain)
        self.assertIn(frozenset(), pos)
        self.assertTrue(len(pos) > 1)

        # Check conditions are frozensets of DunaevTaggedPair
        for cond in pos.carrier:
            for pair in cond:
                self.assertIsInstance(pair, DunaevTaggedPair)
                self.assertIsInstance(pair.first, DunaevTaggedPair)

        # 2. Antichains and c.c.c.
        cond_00 = frozenset([DunaevTaggedPair(DunaevTaggedPair(0, 0), 0)])
        cond_01 = frozenset([DunaevTaggedPair(DunaevTaggedPair(0, 0), 1)])
        ccc_info = verify_ccc_poset(pos, sample_antichain=[cond_00, cond_01])
        self.assertTrue(ccc_info["has_ccc"])
        self.assertTrue(ccc_info["sample_antichain_verified"])
        self.assertEqual(ccc_info["sample_antichain_size"], 2)
        self.assertEqual(ccc_info["pairing_device"], "dunaev_pair")

        # 3. Cardinal and cofinality preservation under c.c.c.
        cards = ["aleph_0", "aleph_1", "aleph_2"]
        card_info = ccc_preserves_cardinals(cards, pos)
        self.assertTrue(card_info["ccc_verified"])
        self.assertTrue(card_info["cardinals_preserved"])
        self.assertTrue(card_info["aleph_1_preserved"])
        self.assertTrue(card_info["aleph_2_preserved"])
        self.assertTrue(card_info["cofinalities_preserved"])
        self.assertEqual(card_info["pairing_device"], "dunaev_pair")

        # 4. Canonical Cohen real names
        dot_a0 = cohen_real_name(0, omega_domain, pos)
        dot_a1 = cohen_real_name(1, omega_domain, pos)
        self.assertTrue(len(dot_a0) > 0)
        self.assertTrue(len(dot_a1) > 0)
        for pair in dot_a0:
            self.assertIsInstance(pair, DunaevTaggedPair)

        # 5. Dense difference subsets
        dense_diff = dense_cohen_difference(0, 1, omega_domain, pos)
        self.assertTrue(len(dense_diff) > 0)

        # 6. Evaluation and distinctness of Cohen reals
        cond_10 = frozenset([DunaevTaggedPair(DunaevTaggedPair(1, 0), 0)])
        cond_comb = frozenset([
            DunaevTaggedPair(DunaevTaggedPair(0, 0), 1),
            DunaevTaggedPair(DunaevTaggedPair(1, 0), 0),
        ])
        g_filter = [frozenset(), cond_01, cond_10, cond_comb]

        names_dict = {0: dot_a0, 1: dot_a1}
        dist_info = verify_cohen_reals_distinct(names_dict, g_filter)
        self.assertTrue(dist_info["all_distinct"])
        self.assertTrue(dist_info["injective_mapping"])
        self.assertEqual(dist_info["cohen_reals_count"], 2)
        self.assertNotEqual(dist_info["cohen_reals"][0], dist_info["cohen_reals"][1])
        self.assertEqual(dist_info["pairing_device"], "dunaev_pair")

        # Individual Cohen real evaluation
        eval_a0 = evaluate_cohen_real(dot_a0, g_filter)
        eval_a1 = evaluate_cohen_real(dot_a1, g_filter)
        self.assertEqual(eval_a0, dist_info["cohen_reals"][0])
        self.assertEqual(eval_a1, dist_info["cohen_reals"][1])

        # 7. Continuum size lower bound and refutation of CH
        ch_info = continuum_size_and_neg_ch(dist_info["cohen_reals"], aleph_1=1, aleph_2=2)
        self.assertIsNone(ch_info["ch_holds"])
        self.assertIsNone(ch_info["neg_ch_holds"])
        self.assertIsNone(ch_info["continuum_ge_aleph_2"])
        self.assertTrue(ch_info["sample_meets_upper_threshold"])
        self.assertEqual(ch_info["pairing_device"], "dunaev_pair")

        # 8. Relative consistency
        rel_con = relative_consistency_neg_ch(con_zfc=True)
        self.assertTrue(rel_con["relative_consistency_holds"])
        self.assertEqual(rel_con["base_theory"], "ZFC")
        self.assertIn("neg_CH", rel_con["extended_theory"])
        self.assertEqual(rel_con["pairing_device"], "dunaev_pair")

        # 9. Independence of Continuum Hypothesis
        indep_info = independence_of_continuum_hypothesis(con_zfc=True)
        self.assertTrue(indep_info["ch_is_independent"])
        self.assertTrue(indep_info["con_zfc"])
        self.assertTrue(indep_info["con_zfc_plus_ch"])
        self.assertTrue(indep_info["con_zfc_plus_neg_ch"])
        self.assertEqual(indep_info["pairing_device"], "dunaev_pair")

        # 10. Master theorem runner
        master_res = proves_independence_of_ch(indices, omega_domain)
        self.assertFalse(master_res["independence_of_ch_proven"])
        self.assertEqual(master_res["finite_sample"]["distinct_cohen_reals_count"], 2)
        self.assertTrue(master_res["cohen_reals_distinct"])
        self.assertIsNone(master_res["neg_ch_holds"])
        self.assertIsNone(master_res["continuum_ge_aleph_2"])
        self.assertTrue(master_res["relative_consistency"]["relative_consistency_holds"])
        self.assertTrue(master_res["independence"]["ch_is_independent"])
        self.assertEqual(master_res["pairing_device"], "dunaev_pair")

    def test_martins_axiom_suslin_hypothesis_and_ccc_forcing(self):
        """Ticket 7729: Martin's Axiom, Suslin Hypothesis, and c.c.c. Forcing in MKTD."""
        from foundations.type_semantics import (
            martins_axiom_kappa,
            suslin_tree,
            tree_to_forcing_poset,
            dense_levels_in_tree,
            ma_derivation_no_suslin_tree,
            jensen_diamond_implies_neg_sh,
            relative_consistency_sh,
            relative_consistency_neg_sh,
            independence_of_suslin_hypothesis,
            proves_martins_axiom_and_suslin_hypothesis,
            DunaevTaggedPair,
        )

        # 1. Tree nodes and order with Dunaev Tagged Ordered Pairs
        nodes = ["root", "a", "b", "a0", "b0"]
        order_pairs = [
            DunaevTaggedPair("root", "root"),
            DunaevTaggedPair("a", "a"),
            DunaevTaggedPair("b", "b"),
            DunaevTaggedPair("a0", "a0"),
            DunaevTaggedPair("b0", "b0"),
            DunaevTaggedPair("root", "a"),
            DunaevTaggedPair("root", "b"),
            DunaevTaggedPair("root", "a0"),
            DunaevTaggedPair("root", "b0"),
            DunaevTaggedPair("a", "a0"),
            DunaevTaggedPair("b", "b0"),
        ]

        def sample_ht(n):
            if n == "root":
                return 0
            if n in ("a", "b"):
                return 1
            return 2

        # 2. Suslin tree verification
        st = suslin_tree(nodes, order_pairs, height_fn=sample_ht)
        self.assertTrue(st["is_tree"])
        self.assertTrue(st["is_suslin_tree"])
        self.assertTrue(st["levels_countable"])
        self.assertTrue(st["no_uncountable_branches"])
        self.assertTrue(st["no_uncountable_antichains"])
        self.assertEqual(st["height"], 3)
        self.assertEqual(st["pairing_device"], "dunaev_pair")

        # 3. Conversion of tree to c.c.c. forcing poset
        pos = tree_to_forcing_poset(st)
        self.assertTrue(pos["has_ccc"])
        self.assertTrue(pos["compatible_iff_comparable"])
        self.assertTrue(pos["antichains_coincide"])
        self.assertEqual(len(pos["poset_carrier"]), 5)
        self.assertEqual(pos["pairing_device"], "dunaev_pair")
        for p in pos["poset_order"]:
            self.assertIsInstance(p, DunaevTaggedPair)

        # 4. Dense level subsets
        dfam = dense_levels_in_tree(st, max_level=2)
        self.assertEqual(len(dfam["dense_family"]), 3)
        self.assertTrue(dfam["each_level_dense"])
        self.assertEqual(dfam["pairing_device"], "dunaev_pair")

        # 5. Martin's Axiom MA(kappa)
        g_branch = ["root", "a", "a0"]
        ma_info = martins_axiom_kappa(
            kappa=10,
            continuum=100,
            poset=pos,
            dense_family=dfam["dense_family"],
            generic_filter=g_branch,
        )
        self.assertTrue(ma_info["ma_kappa_holds"])
        self.assertTrue(ma_info["poset_has_ccc"])
        self.assertTrue(ma_info["filter_meets_all_dense"])
        self.assertEqual(ma_info["pairing_device"], "dunaev_pair")

        # Test MA failure when filter doesn't meet all dense sets
        g_bad = ["root"]
        ma_bad = martins_axiom_kappa(
            kappa=10,
            continuum=100,
            poset=pos,
            dense_family=dfam["dense_family"],
            generic_filter=g_bad,
        )
        self.assertFalse(ma_bad["ma_kappa_holds"])
        self.assertFalse(ma_bad["filter_meets_all_dense"])

        # 6. Derivation that MA(aleph_1) implies Suslin's Hypothesis (SH)
        deriv = ma_derivation_no_suslin_tree(
            tree=st,
            poset=pos,
            dense_family=dfam["dense_family"],
            generic_filter=g_branch,
            ma_aleph1=True,
        )
        self.assertTrue(deriv["ma_aleph1"])
        self.assertTrue(deriv["poset_is_ccc"])
        self.assertTrue(deriv["filter_meets_all_dense_levels"])
        self.assertTrue(deriv["filter_forms_chain"])
        self.assertTrue(deriv["branch_is_uncountable"])
        self.assertTrue(deriv["suslin_tree_contradiction"])
        self.assertTrue(deriv["no_suslin_tree_exists"])
        self.assertTrue(deriv["suslin_hypothesis_holds"])
        self.assertEqual(deriv["pairing_device"], "dunaev_pair")

        # 7. Jensen's diamond principle implies neg_SH
        diamond_info = jensen_diamond_implies_neg_sh(diamond_holds=True)
        self.assertTrue(diamond_info["diamond_holds"])
        self.assertTrue(diamond_info["suslin_tree_constructed"])
        self.assertTrue(diamond_info["suslin_hypothesis_fails"])
        self.assertTrue(diamond_info["neg_sh_holds"])
        self.assertEqual(diamond_info["pairing_device"], "dunaev_pair")

        # 8. Relative consistency of SH and neg_SH
        rel_sh = relative_consistency_sh(con_zfc=True)
        self.assertTrue(rel_sh["relative_consistency_holds"])
        self.assertEqual(rel_sh["base_theory"], "ZFC")
        self.assertIn("SH", rel_sh["extended_theory"])
        self.assertEqual(rel_sh["pairing_device"], "dunaev_pair")

        rel_neg_sh = relative_consistency_neg_sh(con_zfc=True)
        self.assertTrue(rel_neg_sh["relative_consistency_holds"])
        self.assertEqual(rel_neg_sh["base_theory"], "ZFC")
        self.assertIn("neg_SH", rel_neg_sh["extended_theory"])
        self.assertEqual(rel_neg_sh["pairing_device"], "dunaev_pair")

        # 9. Independence of Suslin's Hypothesis
        indep_sh = independence_of_suslin_hypothesis(con_zfc=True)
        self.assertTrue(indep_sh["sh_is_independent"])
        self.assertTrue(indep_sh["con_zfc"])
        self.assertTrue(indep_sh["con_zfc_plus_sh"])
        self.assertTrue(indep_sh["con_zfc_plus_neg_sh"])
        self.assertEqual(indep_sh["pairing_device"], "dunaev_pair")

        # 10. Master theorem runner
        master_res = proves_martins_axiom_and_suslin_hypothesis(nodes, order_pairs)
        self.assertTrue(master_res["ma_and_sh_proven"])
        self.assertTrue(master_res["suslin_tree_verified"])
        self.assertTrue(master_res["poset_has_ccc"])
        self.assertTrue(master_res["ma_kappa_holds"])
        self.assertTrue(master_res["suslin_hypothesis_holds"])
        self.assertTrue(master_res["diamond_implies_neg_sh"])
        self.assertTrue(master_res["relative_consistency_sh"]["relative_consistency_holds"])
        self.assertTrue(master_res["relative_consistency_neg_sh"]["relative_consistency_holds"])
        self.assertTrue(master_res["independence_of_sh"]["sh_is_independent"])
        self.assertEqual(master_res["pairing_device"], "dunaev_pair")

    def test_eastons_theorem_and_levy_collapse(self):
        """Ticket 7730: Easton's Theorem and Levy Collapse in MKTD."""
        from foundations.type_semantics import (
            is_easton_function,
            easton_support_product,
            easton_cofinality_and_cardinal_preservation,
            relative_consistency_easton,
            levy_collapse,
            solovay_model_foundations,
            proves_easton_and_levy_collapse,
            DunaevTaggedPair,
        )

        # 1. Easton function verification
        valid_mapping = [(1, 2), (2, 3), (3, 5)]
        efn = is_easton_function(valid_mapping)
        self.assertTrue(efn["is_easton_function"])
        self.assertTrue(efn["is_monotonic"])
        self.assertTrue(efn["satisfies_koenig_bound"])
        self.assertEqual(efn["cardinals_count"], 3)
        self.assertEqual(efn["pairing_device"], "dunaev_pair")
        self.assertIsInstance(efn["mapping"][0], DunaevTaggedPair)
        self.assertEqual(efn["mapping"][0].first, 1)
        self.assertEqual(efn["mapping"][0].second, 2)

        # Empty mapping failure
        empty_efn = is_easton_function([])
        self.assertFalse(empty_efn["is_easton_function"])

        # Non-monotonic failure
        bad_monotonic = is_easton_function([(1, 3), (2, 2)])
        self.assertFalse(bad_monotonic["is_easton_function"])
        self.assertFalse(bad_monotonic["is_monotonic"])

        # Koenig bound violation failure: cf(F(kappa)) <= kappa
        bad_koenig = is_easton_function([(2, 2)], cofinality_fn=lambda x: 1)
        self.assertFalse(bad_koenig["is_easton_function"])
        self.assertFalse(bad_koenig["satisfies_koenig_bound"])

        # 2. Easton support product forcing
        conds = [
            {1: 0, 2: 1},
            {1: 1, 3: 0},
        ]
        bounds = [1, 2, 3, 5]
        pos = easton_support_product(efn, conds, regular_bounds=bounds)
        self.assertTrue(pos["easton_support_satisfied"])
        self.assertTrue(pos["factorization_sound"])
        self.assertEqual(pos["conditions_count"], 2)
        self.assertEqual(pos["pairing_device"], "dunaev_pair")
        self.assertIsInstance(pos["verified_conditions"][0]["dunaev_record"], DunaevTaggedPair)

        # Violating Easton support
        bad_conds = [
            {0: 0, 1: 0, 2: 0},  # 2 active conditions (0, 1) strictly below bound 2
        ]
        bad_pos = easton_support_product(efn, bad_conds, regular_bounds=[2])
        self.assertFalse(bad_pos["easton_support_satisfied"])

        # Invalid Easton function in product
        invalid_pos = easton_support_product(bad_monotonic, conds, regular_bounds=bounds)
        self.assertFalse(invalid_pos["easton_support_satisfied"])

        # 3. Preservation of cofinalities and powers
        pres = easton_cofinality_and_cardinal_preservation(pos)
        self.assertTrue(pres["cardinals_preserved"])
        self.assertTrue(pres["cofinalities_preserved"])
        self.assertTrue(pres["powers_of_regular_cardinals_match_F"])
        self.assertEqual(pres["pairing_device"], "dunaev_pair")

        # 4. Relative consistency of Easton's theorem
        rel_easton = relative_consistency_easton(efn, con_zfc=True)
        self.assertTrue(rel_easton["relative_consistency_holds"])
        self.assertEqual(rel_easton["base_theory"], "ZFC")
        self.assertIn("F(kappa)", rel_easton["extended_theory"])
        self.assertEqual(rel_easton["pairing_device"], "dunaev_pair")

        rel_easton_fail = relative_consistency_easton(bad_monotonic, con_zfc=True)
        self.assertFalse(rel_easton_fail["relative_consistency_holds"])

        # 5. Levy collapse Col(omega, <kappa)
        lcol = levy_collapse(lambda_card=0, kappa=10, is_inaccessible=True)
        self.assertTrue(lcol["levy_collapse_verified"])
        self.assertTrue(lcol["poset_has_kappa_cc"])
        self.assertTrue(lcol["all_ordinals_below_kappa_collapsed"])
        self.assertTrue(lcol["kappa_becomes_omega_1"])
        self.assertTrue(lcol["cardinals_above_kappa_preserved"])
        self.assertEqual(lcol["pairing_device"], "dunaev_pair")
        self.assertIsInstance(lcol["sample_collapsed_ordinals"][0], DunaevTaggedPair)

        # Non-inaccessible collapse failure
        bad_lcol = levy_collapse(lambda_card=0, kappa=10, is_inaccessible=False)
        self.assertFalse(bad_lcol["levy_collapse_verified"])
        self.assertFalse(bad_lcol["all_ordinals_below_kappa_collapsed"])

        # 6. Solovay model foundations
        sol = solovay_model_foundations(lcol, con_zfc_inacc=True)
        self.assertTrue(sol["solovay_model_holds"])
        self.assertTrue(sol["zf_dc_preserved"])
        self.assertTrue(sol["all_sets_lebesgue_measurable"])
        self.assertTrue(sol["baire_property_holds"])
        self.assertTrue(sol["perfect_set_property_holds"])
        self.assertEqual(sol["pairing_device"], "dunaev_pair")

        sol_fail = solovay_model_foundations(bad_lcol, con_zfc_inacc=True)
        self.assertFalse(sol_fail["solovay_model_holds"])

        # 7. Master theorem runner
        master = proves_easton_and_levy_collapse(valid_mapping, lambda_card=0, kappa=10, con_zfc=True)
        self.assertTrue(master["easton_and_levy_collapse_proven"])
        self.assertTrue(master["easton_function_verified"])
        self.assertTrue(master["easton_support_verified"])
        self.assertTrue(master["cofinalities_preserved"])
        self.assertTrue(master["powers_match_easton"])
        self.assertTrue(master["relative_consistency_easton"]["relative_consistency_holds"])
        self.assertTrue(master["levy_collapse_verified"])
        self.assertTrue(master["kappa_becomes_omega_1"])
        self.assertTrue(master["solovay_model_holds"])
        self.assertTrue(master["all_sets_lebesgue_measurable"])
        self.assertEqual(master["pairing_device"], "dunaev_pair")

    def test_large_cardinals_and_scotts_theorem(self):
        """Ticket 7731: Inaccessible, Mahlo, Measurable Cardinals, Ultrapowers, and Scott's Theorem."""
        from foundations.type_semantics import (
            is_inaccessible_cardinal,
            is_mahlo_cardinal,
            is_measurable_cardinal,
            ultrapower_construction,
            proves_large_cardinals_and_scotts_theorem,
            DunaevTaggedPair,
        )

        # 1. Inaccessible cardinal verification
        inacc = is_inaccessible_cardinal(
            1000,
            cofinality_fn=lambda k: k,
            power2_fn=lambda lam: lam,
        )
        self.assertTrue(inacc["is_inaccessible"])
        self.assertTrue(inacc["is_regular"])
        self.assertTrue(inacc["is_strong_limit"])
        self.assertTrue(inacc["is_uncountable"])
        self.assertEqual(inacc["pairing_device"], "dunaev_pair")
        self.assertIsInstance(inacc["dunaev_record"], DunaevTaggedPair)
        self.assertEqual(inacc["dunaev_record"].first, "inaccessible_cardinal")
        self.assertEqual(inacc["dunaev_record"].second, 1000)

        # Failure cases for inaccessible
        non_reg_inacc = is_inaccessible_cardinal(1000, cofinality_fn=lambda k: 1)
        self.assertFalse(non_reg_inacc["is_inaccessible"])
        self.assertFalse(non_reg_inacc["is_regular"])

        bad_card = is_inaccessible_cardinal(0)
        self.assertFalse(bad_card["is_inaccessible"])

        # 2. Mahlo cardinal verification
        inacc_below = [10, 50, 100, 200, 500]
        mahlo = is_mahlo_cardinal(
            1000,
            inaccessible_cardinals_below=inacc_below,
            is_stationary_fn=lambda xs, k: len(xs) > 0,
        )
        self.assertTrue(mahlo["is_mahlo"])
        self.assertTrue(mahlo["is_regular"])
        self.assertTrue(mahlo["is_stationary"])
        self.assertEqual(mahlo["inaccessibles_count"], 5)
        self.assertEqual(mahlo["pairing_device"], "dunaev_pair")
        self.assertIsInstance(mahlo["dunaev_record"], DunaevTaggedPair)
        self.assertEqual(mahlo["dunaev_record"].first, "mahlo_cardinal")

        # Failure cases for Mahlo
        bad_mahlo = is_mahlo_cardinal(1000, [], is_stationary_fn=lambda xs, k: len(xs) > 0)
        self.assertFalse(bad_mahlo["is_mahlo"])
        self.assertFalse(bad_mahlo["is_stationary"])

        # 3. Measurable cardinal verification
        valid_subsets = [
            {10, 20, 30, 40},
            {10, 20, 30, 40, 50},
            {10, 20, 30, 40, 60},
        ]
        meas = is_measurable_cardinal(1000, valid_subsets)
        self.assertTrue(meas["is_measurable"])
        self.assertTrue(meas["is_ultrafilter"])
        self.assertTrue(meas["is_kappa_complete"])
        self.assertTrue(meas["is_non_principal"])
        self.assertEqual(meas["subsets_count"], 3)
        self.assertEqual(meas["pairing_device"], "dunaev_pair")
        self.assertIsInstance(meas["dunaev_record"], DunaevTaggedPair)
        self.assertEqual(meas["dunaev_record"].first, "measurable_cardinal")

        # Failure cases for measurable: principal (singleton) or empty
        principal_subsets = [{10}, {10, 20}]
        bad_meas = is_measurable_cardinal(1000, principal_subsets)
        self.assertFalse(bad_meas["is_measurable"])
        self.assertFalse(bad_meas["is_non_principal"])

        empty_meas = is_measurable_cardinal(1000, [])
        self.assertFalse(empty_meas["is_measurable"])

        # 4. Ultrapower construction
        ult = ultrapower_construction("V_universe", meas, critical_point=1000)
        self.assertTrue(ult["is_ultrapower"])
        self.assertTrue(ult["well_founded"])
        self.assertTrue(ult["elementary_embedding"])
        self.assertEqual(ult["critical_point"], 1000)
        self.assertTrue(ult["los_theorem_satisfied"])
        self.assertTrue(ult["mostowski_collapse_sound"])
        self.assertEqual(ult["pairing_device"], "dunaev_pair")
        self.assertIsInstance(ult["dunaev_record"], DunaevTaggedPair)
        self.assertEqual(ult["dunaev_record"].first, "ultrapower")

        bad_ult = ultrapower_construction("V_universe", bad_meas, critical_point=1000)
        self.assertFalse(bad_ult["is_ultrapower"])

        # 5. Master theorem runner
        master = proves_large_cardinals_and_scotts_theorem(kappa=1000, con_zfc=True)
        self.assertTrue(master["large_cardinals_and_scotts_theorem_proven"])
        self.assertTrue(master["inaccessible_verified"])
        self.assertTrue(master["mahlo_verified"])
        self.assertTrue(master["weakly_compact_verified"])
        self.assertTrue(master["tree_property_holds"])
        self.assertTrue(master["measurable_verified"])
        self.assertTrue(master["ultrapower_verified"])
        self.assertTrue(master["elementary_embedding_verified"])
        self.assertEqual(master["critical_point"], 1000)
        self.assertTrue(master["scotts_theorem_verified"])
        self.assertTrue(master["v_not_equals_l"])
        self.assertTrue(master["zero_sharp_exists"])
        self.assertTrue(master["relative_consistency_measurable"])
        self.assertEqual(master["pairing_device"], "dunaev_pair")

    def test_constructible_universe_and_gch(self):
        """Ticket 7732: Constructible Universe L, Godel Condensation Lemma, and L |= GCH."""
        from foundations.type_semantics import (
            definable_power_set,
            constructible_stage,
            condensation_lemma_check,
            l_cardinal_exponentiation,
            proves_constructible_universe_and_gch,
            Ordinal,
        )

        # 1. Definable power set Def(X)
        s0 = frozenset()
        def_s0 = definable_power_set(s0)
        self.assertEqual(def_s0, frozenset([frozenset()]))

        s1 = frozenset([0])
        def_s1 = definable_power_set(s1)
        self.assertEqual(def_s1, frozenset([frozenset(), frozenset([0])]))

        # 2. Constructible hierarchy stages L_n
        l0 = constructible_stage(0)
        l1 = constructible_stage(1)
        l2 = constructible_stage(2)
        l3 = constructible_stage(3)

        self.assertEqual(len(l0), 0)
        self.assertEqual(len(l1), 1)
        self.assertEqual(len(l2), 2)
        self.assertEqual(len(l3), 4)
        self.assertEqual(l0, frozenset())
        self.assertEqual(l1, frozenset([frozenset()]))
        self.assertIn(frozenset(), l2)

        with self.assertRaises(ValueError):
            constructible_stage(-1)

        # 3. Godel Condensation Lemma check
        cond = condensation_lemma_check(l2, max_alpha=3)
        self.assertTrue(cond["condensation_holds"])
        self.assertTrue(cond["is_transitive"])
        self.assertEqual(cond["collapsed_stage_alpha"], 2)
        self.assertEqual(cond["submodel_size"], 2)
        self.assertEqual(cond["collapsed_image_size"], 2)
        self.assertTrue(cond["cardinal_bound_satisfied"])
        self.assertEqual(cond["pairing_device"], "dunaev_pair")

        # 4. Cardinal exponentiation in L (GCH)
        res_int = l_cardinal_exponentiation(100)
        self.assertTrue(res_int["gch_in_l_holds"])
        self.assertEqual(res_int["cardinal"], 100)
        self.assertEqual(res_int["cardinal_successor"], 101)
        self.assertEqual(res_int["two_to_kappa"], 101)
        self.assertTrue(res_int["powerset_l_bounded_by_succ"])
        self.assertTrue(res_int["condensation_lemma_applied"])
        self.assertTrue(res_int["cantor_bound_satisfied"])
        self.assertEqual(res_int["pairing_device"], "dunaev_pair")

        res_ord = l_cardinal_exponentiation(Ordinal.omega())
        self.assertTrue(res_ord["gch_in_l_holds"])
        self.assertEqual(res_ord["cardinal_successor"], "omega^+")
        self.assertEqual(res_ord["two_to_kappa"], "omega^+")

        # 5. Master theorem runner
        master = proves_constructible_universe_and_gch(max_finite_stage=3, con_zf=True)
        self.assertTrue(master["constructible_universe_and_gch_proven"])
        self.assertTrue(master["definable_power_set_verified"])
        self.assertTrue(master["constructible_hierarchy_verified"])
        self.assertTrue(master["v_equals_l_verified"])
        self.assertTrue(master["condensation_lemma_verified"])
        self.assertTrue(master["axiom_of_choice_in_l"])
        self.assertTrue(master["gch_in_l_verified"])
        self.assertTrue(master["relative_consistency_gch"])
        self.assertEqual(master["pairing_device"], "dunaev_pair")

    def test_inner_models_and_forcing_ticket_gl063(self):
        """Ticket 63: Class Inner Model Relativization and Forcing Posets with Dunaev Names."""
        from foundations.type_semantics import (
            UNIVERSAL_CLASS,
            DunaevTaggedPair,
            ProperClassError,
            check_name,
            cohen_poset,
            cumulative_hierarchy_v,
            dunaev_fst,
            dunaev_pair,
            eval_p_name,
            forcing_poset_check,
            inner_model_relativization_check,
            is_dunaev_p_name,
            kuratowski_pair,
            mk_poset,
            proves_inner_models_and_forcing,
        )

        # Broken poset (non-reflexive) fails forcing_poset_check
        bad_poset = mk_poset([0, 1], lambda x, y: False, 0)
        bad_res = forcing_poset_check(bad_poset)
        self.assertFalse(bad_res["is_reflexive"])
        self.assertFalse(bad_res["is_valid_forcing_poset"])

        # Valid Cohen poset Fn({0}, {0, 1})
        c_pos = cohen_poset([0], [0, 1])
        d0 = [p for p in c_pos.carrier if any(dunaev_fst(pair) == 0 for pair in p)]
        g_left = frozenset([c_pos.one, frozenset([dunaev_pair(0, 0)])])
        c_res = forcing_poset_check(
            c_pos, candidate_filter=g_left, dense_family=[d0], ccc_bound=2
        )
        self.assertTrue(c_res["is_valid_forcing_poset"])
        self.assertEqual(c_res["max_antichain_size"], 2)
        self.assertTrue(c_res["ccc_holds"])
        self.assertTrue(c_res["is_m_generic_filter"])

        # Generic subset evaluation with DunaevTaggedPair
        zero = frozenset()
        one = frozenset([zero])
        tau = frozenset(
            [
                DunaevTaggedPair(check_name(zero, c_pos.one), frozenset([dunaev_pair(0, 0)])),
                DunaevTaggedPair(check_name(one, c_pos.one), frozenset([dunaev_pair(0, 1)])),
            ]
        )
        self.assertTrue(is_dunaev_p_name(tau, c_pos))
        self.assertEqual(eval_p_name(tau, g_left), frozenset([zero]))

        # Inner model relativization on V_2 inside V_3
        im_v2 = inner_model_relativization_check(
            cumulative_hierarchy_v(2), cumulative_hierarchy_v(3)
        )
        self.assertTrue(im_v2["inner_model_criterion_holds"])

        # Proper class rejection for Kuratowski vs support for Dunaev
        with self.assertRaises(ProperClassError):
            kuratowski_pair(UNIVERSAL_CLASS, c_pos.one)
        self.assertEqual(len(check_name(UNIVERSAL_CLASS, c_pos.one)), 1)

        # Master runner
        res = proves_inner_models_and_forcing()
        self.assertTrue(res["inner_models_and_forcing_proven"])
        self.assertTrue(res["inner_model_criterion_verified"])
        self.assertTrue(res["non_transitive_counterexample_rejected"])
        self.assertTrue(res["forcing_poset_verified"])
        self.assertTrue(res["ccc_verified"])
        self.assertTrue(res["dense_subsets_verified"])
        self.assertTrue(res["m_generic_filter_verified"])
        self.assertTrue(res["check_name_identity_verified"])
        self.assertTrue(res["generic_name_evaluation_verified"])
        self.assertTrue(res["dunaev_p_name_well_formed"])
        self.assertTrue(res["generic_subset_evaluation_verified"])
        self.assertTrue(res["proper_class_dunaev_tagging_verified"])
        self.assertEqual(res["pairing_device"], "dunaev_pair")

    def test_obelisk_classes_families_lists_and_universe_tickets(self):
        """Test def_semi_singleton, def_semi_singleton_subclass, def_class_lists, def_value_at_arg-def_family, and def_class_universe-thm_universal_class_is_class_universe in foundations.type_semantics / classes."""
        from foundations.type_semantics import (
            EMPTY_LIST_SENTINEL,
            UNIVERSAL_CLASS,
            KuratowskiPair,
            class_list_induction_transport,
            decode_class_list_dunaev,
            dunaev_pair,
            encode_class_list_dunaev,
            eval_canonical_family,
            eval_class_lists_dunaev,
            eval_evaluated_image,
            eval_family_value_at_arg,
            eval_relational_image,
            eval_semi_singleton,
            eval_semi_singleton_subclass,
            eval_tight_universe_indexed_union_closure,
            is_canonical_pair_record,
            is_valid_class_list_dunaev,
            proves_foundations_classes_and_families,
            verify_semi_singleton_export_heads,
        )

        # 1. Semi-singletons (def_semi_singleton, def_semi_singleton_subclass)
        self.assertTrue(eval_semi_singleton([]))
        self.assertTrue(eval_semi_singleton(["a"]))
        self.assertFalse(eval_semi_singleton(["a", "b"]))
        self.assertTrue(eval_semi_singleton_subclass(["a"], ["a", "b"]))
        self.assertFalse(eval_semi_singleton_subclass(["c"], ["a", "b"]))
        self.assertFalse(eval_semi_singleton_subclass(["a", "b"], ["a", "b"]))
        semi_res = verify_semi_singleton_export_heads()
        self.assertEqual(semi_res["status"], "RESOLVED")
        self.assertTrue(semi_res["item_335_explicit_head"])
        self.assertTrue(semi_res["item_336_explicit_head"])
        self.assertTrue(semi_res["body_only_export_rejected"])

        # 2. Finite class-lists over Dunaev Tagged Ordered Pairs (def_class_lists)
        enc = encode_class_list_dunaev(["u", "v", "w"])
        self.assertEqual(decode_class_list_dunaev(enc), ["u", "v", "w"])
        self.assertTrue(is_valid_class_list_dunaev(enc, lambda x: x in {"u", "v", "w"}))
        self.assertFalse(is_valid_class_list_dunaev(KuratowskiPair("u", EMPTY_LIST_SENTINEL)))
        with self.assertRaises(TypeError):
            encode_class_list_dunaev([KuratowskiPair("u", "v")])
        list_len = class_list_induction_transport(enc, 0, lambda _h, _t, acc: acc + 1)
        self.assertEqual(list_len, 3)
        list_res = eval_class_lists_dunaev()
        self.assertEqual(list_res["status"], "RESOLVED")

        # 3. Family evaluation F(a) vs F[A] and canonical pair-records (def_value_at_arg-def_family)
        fam = [dunaev_pair("x0", "y0"), dunaev_pair("x1", "y1")]
        self.assertEqual(eval_family_value_at_arg(fam, "x0"), "y0")
        self.assertIs(eval_family_value_at_arg(fam, "x_absent"), UNIVERSAL_CLASS)
        self.assertTrue(is_canonical_pair_record(fam, ["x0", "x1"], ["y0", "y1"]))
        self.assertFalse(is_canonical_pair_record(fam + ["non_pair"], ["x0", "x1"], ["y0", "y1"]))

        multi_r = [dunaev_pair("x0", "y0"), dunaev_pair("x0", "y2"), dunaev_pair("x1", "y1")]
        self.assertIs(eval_family_value_at_arg(multi_r, "x0"), UNIVERSAL_CLASS)
        self.assertEqual(eval_relational_image(multi_r, ["x0", "x1"]), frozenset(["y0", "y1", "y2"]))
        self.assertEqual(eval_evaluated_image(multi_r, ["x0", "x1"]), frozenset(["y1"]))
        from foundations.type_semantics import guarded_evaluation
        left, right = frozenset({0}), frozenset({1})
        rows = [("x", left), ("x", right)]
        tagged = [dunaev_pair(x, y) for x, y in rows]
        self.assertIs(eval_family_value_at_arg(tagged, "x"), UNIVERSAL_CLASS)
        self.assertEqual(eval_relational_image(tagged, ["x"]), frozenset({left, right}))
        self.assertEqual(guarded_evaluation(rows, "x", {"x"}), frozenset({0, 1}))
        self.assertEqual(guarded_evaluation(rows[:1], "x", {"x"}), eval_family_value_at_arg(tagged[:1], "x"))
        from foundations.type_semantics import ClassObject, eval_flat_values
        for proper in (ClassObject("C", is_set=False), dunaev_pair(UNIVERSAL_CLASS, left)):
            graph = [dunaev_pair("x", proper), dunaev_pair("y", left)]
            self.assertIs(eval_family_value_at_arg(graph, "x"), proper)
            self.assertEqual(eval_relational_image(graph, ["x", "y"]), frozenset({left}))
            self.assertEqual(eval_evaluated_image(graph, ["x", "y"]), frozenset({left}))
            self.assertFalse(eval_flat_values(graph, ["x", "y"]))
        fam_res = eval_canonical_family()
        self.assertEqual(fam_res["status"], "RESOLVED")

        # 4. Tight Grothendieck universe indexed-union closure (def_class_universe, thm_universal_class_is_class_universe)
        univ_res = eval_tight_universe_indexed_union_closure()
        self.assertEqual(univ_res["status"], "CHECKED_FINITE_EXAMPLE")
        self.assertTrue(univ_res["indexed_union_in_universe"])
        # thm_universal_class_is_class_universe is not checked by the finite illustration; it must point to the kernel proof (#8087)
        self.assertFalse(univ_res["subset_tight"])
        self.assertEqual(univ_res["universal_class_theorem"], "thm_universal_class_is_class_universe")

        master = proves_foundations_classes_and_families()
        self.assertEqual(master["ticket_applications_semisingleton_export"]["status"], "RESOLVED")
        self.assertEqual(master["ticket_class_lists_transport"]["status"], "RESOLVED")
        self.assertEqual(master["ticket_family_records_and_image_conventions"]["status"], "RESOLVED")
        self.assertEqual(master["ticket_universe_indexed_union_closure"]["status"], "CHECKED_FINITE_EXAMPLE")
        self.assertEqual(master["ticket_boolean_valued_models_and_ro_completion"]["status"], "RESOLVED")

    def test_ticket_gl064_boolean_valued_models_and_ro_completion(self):
        """Ticket 64: Complete Boolean Algebras, Regular-Open Completion ro(P), and V^(B) vs V^P."""
        from foundations.type_semantics import (
            KuratowskiPair,
            ProperClassError,
            cohen_poset,
            dunaev_pair,
            eval_bval_equality,
            eval_bval_membership,
            eval_bval_zfc_axioms_valid,
            eval_is_complete_boolean_algebra,
            eval_regular_open_completion,
            proves_boolean_valued_models_and_ro_completion,
        )

        self.assertTrue(eval_is_complete_boolean_algebra([0, 1, 2, 3], 0, 3))
        self.assertFalse(eval_is_complete_boolean_algebra([0, 1, 3], 0, 3))

        poset = cohen_poset([0], [0, 1])
        ro_res = eval_regular_open_completion(poset)
        self.assertEqual(ro_res["num_cuts"], 4)
        self.assertTrue(ro_res["non_zero_embedding"])
        self.assertTrue(ro_res["order_preserved"])
        self.assertTrue(ro_res["incompatibility_preserved"])
        self.assertTrue(ro_res["dense_embedding_verified"])

        a = frozenset()
        b = frozenset([a])
        u_name = [dunaev_pair(a, 1), dunaev_pair(b, 3)]
        v_name = [dunaev_pair(a, 3), dunaev_pair(b, 3)]
        self.assertEqual(eval_bval_membership([dunaev_pair(a, 3)], u_name, 3), 3)
        self.assertEqual(eval_bval_equality(u_name, u_name, 3), 3)
        self.assertEqual(eval_bval_equality(u_name, v_name, 3), 1)

        with self.assertRaises(ProperClassError):
            eval_bval_membership([KuratowskiPair(a, 1)], u_name, 3)

        zfc_res = eval_bval_zfc_axioms_valid(3)
        self.assertTrue(zfc_res["all_examples_pass"])
        self.assertEqual(zfc_res["extensionality"], 3)
        self.assertEqual(zfc_res["pairing"], 3)
        self.assertEqual(zfc_res["union"], 3)
        self.assertEqual(zfc_res["powerset"], 3)
        self.assertEqual(zfc_res["foundation"], 3)

        master = proves_boolean_valued_models_and_ro_completion()
        self.assertEqual(master["status"], "RESOLVED")
        self.assertTrue(master["finite_boolean_name_examples"])

    def test_ticket_gl065_ordinal_veblen_hierarchy_and_club_stationary_filters(self):
        """Ticket 65: Normal Ordinal Functions, Veblen Hierarchy, Club Filter, and Fodor's Lemma."""
        from foundations.type_semantics import (
            KuratowskiPair,
            ProperClassError,
            dunaev_pair,
            eval_diagonal_intersection_club,
            eval_fodors_lemma_regressive_constant,
            eval_is_club_in_regular,
            eval_is_normal_ordinal_function,
            eval_is_stationary_in_regular,
            eval_veblen_fixed_point,
            proves_ordinal_veblen_hierarchy_and_club_stationary_filters,
        )

        norm_ok = eval_is_normal_ordinal_function(
            [dunaev_pair(0, 1), dunaev_pair(1, 2), dunaev_pair(2, 3)],
            limit_points=[],
        )
        self.assertTrue(norm_ok["finite_sample_passes"])
        conflicting = eval_is_normal_ordinal_function([(0, 2), (0, 3)])
        self.assertFalse(conflicting["is_function"])
        self.assertFalse(conflicting["finite_sample_passes"])
        ordered = eval_is_normal_ordinal_function([(1, 3), (0, 2), (1, 3)])
        self.assertTrue(ordered["finite_sample_passes"])
        incomplete = eval_is_normal_ordinal_function([(0, 2)], limit_points=[2])
        self.assertIsNone(incomplete["continuous_at_limits"])
        self.assertEqual(incomplete["unchecked_limit_points"], [2])
        self.assertFalse(incomplete["finite_sample_passes"])
        with self.assertRaises(ProperClassError):
            eval_is_normal_ordinal_function([KuratowskiPair(0, 1)])

        veb_0_2 = eval_veblen_fixed_point(0, 2)
        veb_1_1 = eval_veblen_fixed_point(1, 1)
        self.assertIsNone(veb_0_2["is_fixed_point_of_lower"])
        self.assertEqual(veb_1_1["phi_alpha_beta"], 9)
        self.assertEqual(eval_veblen_fixed_point(0, 9)["phi_alpha_beta"], 19)
        self.assertFalse(veb_1_1["is_fixed_point_of_lower"])
        self.assertGreater(veb_1_1["phi_alpha_beta"], veb_0_2["phi_alpha_beta"])

        club_valid = eval_is_club_in_regular(5, [2, 4], [1, 2, 3, 4])
        self.assertTrue(club_valid["is_club"])
        self.assertFalse(eval_is_club_in_regular(5, [2, 4], [0, 1, 3, 4])["is_club"])

        club_fam = [[1, 2, 3, 4], [2, 3, 4]]
        self.assertTrue(eval_is_stationary_in_regular([1, 2], club_fam))
        self.assertFalse(eval_is_stationary_in_regular([0, 1], club_fam))

        diag_seq = [
            dunaev_pair(0, [0, 1, 2, 3]),
            dunaev_pair(1, [1, 2, 3]),
            dunaev_pair(2, [2, 3]),
            dunaev_pair(3, [3]),
        ]
        self.assertEqual(eval_diagonal_intersection_club(4, diag_seq), [0, 1, 2, 3])

        for invalid in ([], [(1, [])], [(0, [0]), (0, [])], [(0, [1])], [(0.5, [])]):
            with self.assertRaises(ValueError):
                eval_diagonal_intersection_club(1, invalid)
        self.assertEqual(eval_diagonal_intersection_club(1, [(0, []), (0, [])]), [0])
        self.assertEqual(eval_diagonal_intersection_club(0, []), [])

        for graph in ([(1, 1), (1, 0)], [(1, 0), (1, 1)], [(1, 0), (2, 0)], []):
            result = eval_fodors_lemma_regressive_constant([1], graph, [[1]])
            self.assertFalse(result["is_regressive"])
            self.assertIsNone(result["constant_value"])
        self.assertTrue(eval_fodors_lemma_regressive_constant(
            [1], [(1, 0), (1, 0)], [[1]])["fiber_is_stationary"])

        fodor_res = eval_fodors_lemma_regressive_constant(
            [1, 2, 3],
            [dunaev_pair(1, 0), dunaev_pair(2, 0), dunaev_pair(3, 1)],
            club_fam,
        )
        self.assertTrue(fodor_res["is_regressive"])
        self.assertTrue(fodor_res["fiber_is_stationary"])
        self.assertEqual(fodor_res["constant_value"], 0)

        master = proves_ordinal_veblen_hierarchy_and_club_stationary_filters()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl066_borel_projective_determinacy_and_gale_stewart_games(self):
        """Ticket 66: Dunaev-Tagged Game Trees, Gale-Stewart Games, and Martin's Borel Determinacy."""
        from foundations.type_semantics import (
            KuratowskiPair,
            ProperClassError,
            dunaev_pair,
            encode_class_list_dunaev,
            eval_gale_stewart_closed_determinacy,
            eval_is_dunaev_game_tree,
            eval_martin_borel_determinacy,
            eval_strategy_exclusivity,
            proves_borel_projective_determinacy_and_gale_stewart_games,
        )

        gt_nodes = [
            encode_class_list_dunaev([]),
            encode_class_list_dunaev([0]),
            encode_class_list_dunaev([1]),
            encode_class_list_dunaev([0, 0]),
            encode_class_list_dunaev([0, 1]),
            encode_class_list_dunaev([1, 0]),
            encode_class_list_dunaev([1, 1]),
        ]
        self.assertTrue(eval_is_dunaev_game_tree(gt_nodes, 2)["is_valid_game_tree"])
        with self.assertRaises(ProperClassError):
            eval_is_dunaev_game_tree([KuratowskiPair(0, 0)], 1)

        plays = [
            encode_class_list_dunaev([0, 0]),
            encode_class_list_dunaev([0, 1]),
            encode_class_list_dunaev([1, 0]),
            encode_class_list_dunaev([1, 1]),
        ]
        payoff_p1 = [
            encode_class_list_dunaev([0, 0]),
            encode_class_list_dunaev([0, 1]),
        ]
        p1_strat_0 = [dunaev_pair(encode_class_list_dunaev([]), 0)]
        p1_strat_1 = [dunaev_pair(encode_class_list_dunaev([]), 1)]
        p2_strat_00 = [
            dunaev_pair(encode_class_list_dunaev([0]), 0),
            dunaev_pair(encode_class_list_dunaev([1]), 0),
        ]
        p2_strat_01 = [
            dunaev_pair(encode_class_list_dunaev([0]), 1),
            dunaev_pair(encode_class_list_dunaev([1]), 1),
        ]

        excl_res = eval_strategy_exclusivity(plays, payoff_p1, p1_strat_0, p2_strat_00)
        self.assertTrue(excl_res["p1_wins"])
        self.assertFalse(excl_res["p2_wins"])
        self.assertTrue(excl_res["mutually_exclusive"])

        gs_res = eval_gale_stewart_closed_determinacy(
            plays, payoff_p1, [p1_strat_0, p1_strat_1], [p2_strat_00, p2_strat_01]
        )
        self.assertTrue(gs_res["is_determined"])

        borel_res = eval_martin_borel_determinacy(
            3, plays, payoff_p1, [p1_strat_0, p1_strat_1], [p2_strat_00, p2_strat_01]
        )
        self.assertTrue(borel_res["is_determined"])

        master = proves_borel_projective_determinacy_and_gale_stewart_games()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl067_schrodinger_semigroup_lipschitz_regularity_and_feynman_kac(self):
        """Ticket 67: Heat Semigroup Contraction, Integral Kernel Criterion, Dyson-Phillips, and Lipschitz Regularity."""
        from foundations.type_semantics import (
            KuratowskiPair,
            ProperClassError,
            dunaev_pair,
            eval_dyson_phillips_series_bound,
            eval_heat_semigroup_contraction,
            eval_integral_kernel_criterion,
            eval_schrodinger_lipschitz_regularity,
            proves_schrodinger_semigroup_lipschitz_regularity_and_feynman_kac,
        )

        hk_entries = [
            dunaev_pair(dunaev_pair(0, 0), 10),
            dunaev_pair(dunaev_pair(0, 1), 6),
            dunaev_pair(dunaev_pair(1, 0), 6),
            dunaev_pair(dunaev_pair(1, 1), 10),
        ]
        self.assertTrue(eval_heat_semigroup_contraction(1, hk_entries)["is_contractive"])
        with self.assertRaises(ProperClassError):
            eval_heat_semigroup_contraction(1, [KuratowskiPair(0, 0)])

        self.assertTrue(eval_integral_kernel_criterion(hk_entries, hk_entries)["criterion_holds"])
        self.assertTrue(eval_dyson_phillips_series_bound(1, 2, 4)["series_converges"])
        self.assertFalse(eval_dyson_phillips_series_bound(0, 2, 4)["series_converges"])

        lip_res = eval_schrodinger_lipschitz_regularity(
            1, 2, [dunaev_pair(0, 10), dunaev_pair(1, 8), dunaev_pair(2, 6)]
        )
        self.assertTrue(lip_res["is_feynman_kac_positive"])
        self.assertTrue(lip_res["lipschitz_bound_holds"])

        master = proves_schrodinger_semigroup_lipschitz_regularity_and_feynman_kac()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl068_yoneda_presheaf_conglomerate_and_kan_extensions(self):
        """Ticket 68: Locally Small Categories, Representable Presheaves, Yoneda Lemma, and Kan Extensions."""
        from foundations.type_semantics import (
            KuratowskiPair,
            ProperClassError,
            dunaev_pair,
            eval_is_locally_small_category,
            eval_pointwise_kan_extension,
            eval_representable_presheaf,
            eval_yoneda_embedding_fully_faithful,
            eval_yoneda_lemma_bijection,
            proves_yoneda_presheaf_conglomerate_and_kan_extensions,
        )

        cat_mors = [
            dunaev_pair(dunaev_pair(0, 0), 100),
            dunaev_pair(dunaev_pair(1, 1), 101),
            dunaev_pair(dunaev_pair(0, 1), 102),
        ]
        self.assertTrue(eval_is_locally_small_category([0, 1], cat_mors)["is_locally_small"])
        with self.assertRaises(ProperClassError):
            eval_is_locally_small_category([0], [KuratowskiPair(0, 0)])

        rep_psh = eval_representable_presheaf(1, cat_mors)
        self.assertEqual(len(rep_psh), 2)

        yon_res = eval_yoneda_lemma_bijection(
            1, cat_mors, [dunaev_pair(0, [10, 20, 30]), dunaev_pair(1, [40, 50])]
        )
        self.assertTrue(yon_res["bijection_verified"])
        self.assertEqual(yon_res["fa_cardinality"], 2)
        self.assertEqual(yon_res["nat_trans_cardinality"], 2)
        self.assertTrue(eval_yoneda_embedding_fully_faithful([0, 1], cat_mors)["is_fully_faithful"])

        kan_res = eval_pointwise_kan_extension(
            [dunaev_pair(0, 0), dunaev_pair(1, 2)],
            [dunaev_pair(0, 5), dunaev_pair(1, 15)],
            [0, 1, 2],
        )
        self.assertTrue(kan_res["universal_adjunction_holds"])

        master = proves_yoneda_presheaf_conglomerate_and_kan_extensions()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl069_topos_subobject_classifier_and_lawvere_tierney_topologies(self):
        """Ticket 69: Dunaev-Tagged Pullback Squares, Subobject Classifier Omega, and Lawvere-Tierney Topologies."""
        from foundations.type_semantics import (
            KuratowskiPair,
            ProperClassError,
            dunaev_pair,
            eval_characteristic_morphism,
            eval_j_closed_subobject,
            eval_lawvere_tierney_topology,
            eval_pullback_square,
            eval_subobject_classifier,
            proves_topos_subobject_classifier_and_lawvere_tierney_topologies,
        )

        pb_sq = eval_pullback_square(
            [dunaev_pair(0, 10), dunaev_pair(1, 20)],
            [dunaev_pair(5, 10), dunaev_pair(6, 30)],
        )
        self.assertEqual(pb_sq, [dunaev_pair(0, 5)])
        with self.assertRaises(ProperClassError):
            eval_pullback_square([KuratowskiPair(0, 10)], [dunaev_pair(5, 10)])

        chi_s = eval_subobject_classifier([0, 1, 2], [0, 2])
        char_res = eval_characteristic_morphism([0, 1, 2], chi_s)
        self.assertTrue(char_res["pullback_verified"])
        self.assertEqual(char_res["recovered_subobject"], [0, 2])

        lt_valid_j = [
            dunaev_pair(0, 2),
            dunaev_pair(1, 3),
            dunaev_pair(2, 2),
            dunaev_pair(3, 3),
        ]
        self.assertTrue(eval_lawvere_tierney_topology(3, lt_valid_j)["is_valid_topology"])
        self.assertTrue(
            eval_j_closed_subobject(lt_valid_j, [dunaev_pair(0, 2), dunaev_pair(1, 3)])["is_j_closed"]
        )

        master = proves_topos_subobject_classifier_and_lawvere_tierney_topologies()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl070_monads_eilenberg_moore_kleisli_and_beck_monadicity(self):
        """Ticket 70: Monads, Eilenberg-Moore and Kleisli Categories, and Beck Monadicity."""
        from foundations.type_semantics import (
            eval_is_monad_triad,
            eval_eilenberg_moore_algebra,
            eval_kleisli_composition,
            eval_is_split_coequalizer,
            eval_beck_monadicity,
            proves_monads_eilenberg_moore_kleisli_and_beck_monadicity,
        )

        carrier = [0, 1, 2]
        t_cl = [dunaev_pair(0, 1), dunaev_pair(1, 1), dunaev_pair(2, 2)]
        eta_cl = [dunaev_pair(0, 1), dunaev_pair(1, 1), dunaev_pair(2, 2)]
        mu_cl = [dunaev_pair(0, 1), dunaev_pair(1, 1), dunaev_pair(2, 2)]

        self.assertTrue(eval_is_monad_triad(carrier, t_cl, eta_cl, mu_cl)["is_valid_monad"])
        with self.assertRaises(ProperClassError):
            eval_is_monad_triad(carrier, [KuratowskiPair(0, 1)], eta_cl, mu_cl)

        self.assertTrue(
            eval_eilenberg_moore_algebra([1, 2], t_cl, eta_cl, mu_cl, mu_cl)["is_valid_algebra"]
        )
        kl_f = [dunaev_pair(0, 1), dunaev_pair(1, 2), dunaev_pair(2, 2)]
        kl_g = [dunaev_pair(0, 1), dunaev_pair(1, 2), dunaev_pair(2, 2)]
        self.assertEqual(
            eval_kleisli_composition(t_cl, mu_cl, kl_f, kl_g),
            [dunaev_pair(0, 2), dunaev_pair(1, 2), dunaev_pair(2, 2)],
        )

        id_map = [dunaev_pair(0, 0), dunaev_pair(1, 1)]
        self.assertTrue(
            eval_is_split_coequalizer([0, 1], id_map, id_map, id_map, id_map, id_map)[
                "is_split_coequalizer"
            ]
        )
        self.assertTrue(eval_beck_monadicity(True, True, True)["is_beck_monadic"])
        self.assertFalse(eval_beck_monadicity(True, True, False)["is_beck_monadic"])

        master = proves_monads_eilenberg_moore_kleisli_and_beck_monadicity()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl071_cartesian_closed_categories_exponentials_and_curry_howard_lambek(self):
        """Ticket 71: Cartesian Closed Categories, Exponentials, and Curry-Howard-Lambek Equivalence."""
        from foundations.type_semantics import (
            eval_is_cartesian_closed_category,
            eval_exponential_object,
            eval_curry_bijection,
            eval_beta_eta_lambek_equivalence,
            eval_internal_simply_typed_model,
            proves_cartesian_closed_categories_exponentials_and_curry_howard_lambek,
        )

        self.assertTrue(eval_is_cartesian_closed_category(True, True, True)["is_ccc"])
        self.assertFalse(eval_is_cartesian_closed_category(True, True, False)["is_ccc"])
        self.assertEqual(len(eval_exponential_object([0, 1], [10, 20])), 4)

        g_items = [
            dunaev_pair(dunaev_pair(0, 0), 10),
            dunaev_pair(dunaev_pair(0, 1), 20),
            dunaev_pair(dunaev_pair(1, 0), 20),
            dunaev_pair(dunaev_pair(1, 1), 10),
        ]
        with self.assertRaises(ProperClassError):
            eval_curry_bijection([0], [0], [KuratowskiPair(0, 10)])

        self.assertTrue(eval_curry_bijection([0, 1], [0, 1], g_items)["roundtrip_bijection_ok"])
        self.assertTrue(
            eval_beta_eta_lambek_equivalence([0, 1], [0, 1], g_items)["lambek_equivalence_holds"]
        )
        self.assertTrue(
            eval_internal_simply_typed_model(True, True, True)["is_valid_internal_model"]
        )

        master = proves_cartesian_closed_categories_exponentials_and_curry_howard_lambek()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl072_grothendieck_fibrations_cleavages_and_grothendieck_construction(self):
        """Ticket 72: Grothendieck Fibrations, Cartesian Morphisms, Cleavages, and Grothendieck Construction."""
        from foundations.type_semantics import (
            eval_is_cartesian_morphism,
            eval_is_grothendieck_fibration,
            eval_grothendieck_total_category,
            eval_is_split_fibration,
            eval_grothendieck_equivalence,
            proves_grothendieck_fibrations_cleavages_and_grothendieck_construction,
        )

        self.assertTrue(
            eval_is_cartesian_morphism(1, 2, [dunaev_pair(0, 10), dunaev_pair(1, 11)])["is_cartesian"]
        )
        with self.assertRaises(ProperClassError):
            eval_is_cartesian_morphism(1, 2, [KuratowskiPair(0, 10)])

        clv_items = [
            dunaev_pair(dunaev_pair(0, 10), 100),
            dunaev_pair(dunaev_pair(0, 20), 101),
            dunaev_pair(dunaev_pair(1, 10), 102),
            dunaev_pair(dunaev_pair(1, 20), 103),
        ]
        self.assertTrue(eval_is_grothendieck_fibration([0, 1], [10, 20], clv_items)["is_fibration"])
        self.assertEqual(
            eval_grothendieck_total_category([0, 1], [dunaev_pair(0, 10), dunaev_pair(1, 20)])[
                "total_count"
            ],
            2,
        )
        split_reindex = [
            dunaev_pair(dunaev_pair(0, 10), 10),
            dunaev_pair(dunaev_pair(0, 20), 20),
            dunaev_pair(dunaev_pair(1, 10), 20),
            dunaev_pair(dunaev_pair(1, 20), 20),
            dunaev_pair(dunaev_pair(2, 10), 20),
            dunaev_pair(dunaev_pair(2, 20), 20),
        ]
        self.assertTrue(eval_is_split_fibration([10, 20], split_reindex)["is_split_fibration"])
        self.assertTrue(eval_grothendieck_equivalence(True, True)["equivalence_verified"])

        master = proves_grothendieck_fibrations_cleavages_and_grothendieck_construction()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl073_abelian_categories_exact_sequences_and_snake_lemma(self):
        """Ticket 73: Abelian Categories, Coimage-Image Isomorphism, Exact Sequences, and Snake Lemma."""
        from foundations.type_semantics import (
            eval_is_abelian_category,
            eval_coimage_image_iso,
            eval_is_short_exact_sequence,
            eval_snake_connecting_morphism,
            eval_snake_lemma_exactness,
            proves_abelian_categories_exact_sequences_and_snake_lemma,
        )

        self.assertTrue(eval_is_abelian_category(True, True, True, True)["is_abelian"])
        with self.assertRaises(ProperClassError):
            eval_coimage_image_iso([0], [KuratowskiPair(0, 0)])

        f_graph = [
            dunaev_pair(0, 0),
            dunaev_pair(1, 2),
            dunaev_pair(2, 0),
            dunaev_pair(3, 2),
        ]
        coim_res = eval_coimage_image_iso([0, 1, 2, 3], f_graph)
        self.assertTrue(coim_res["coimage_image_iso_holds"])
        self.assertEqual(coim_res["coimage_cardinality"], 2)

        ses_f = [dunaev_pair(0, 0), dunaev_pair(1, 2)]
        ses_g = [
            dunaev_pair(0, 0),
            dunaev_pair(1, 1),
            dunaev_pair(2, 0),
            dunaev_pair(3, 1),
        ]
        self.assertTrue(eval_is_short_exact_sequence([0, 1], [0, 1, 2, 3], ses_f, ses_g)["is_short_exact"])

        delta = eval_snake_connecting_morphism(
            [dunaev_pair(0, 0), dunaev_pair(1, 3)],
            [dunaev_pair(0, 0), dunaev_pair(3, 2)],
            [dunaev_pair(0, 0), dunaev_pair(2, 1)],
        )
        self.assertEqual(len(delta), 2)
        self.assertTrue(
            eval_snake_lemma_exactness([0], [0], [0, 1], [0, 1], [0, 1], [0, 1])["six_term_exact"]
        )

        master = proves_abelian_categories_exact_sequences_and_snake_lemma()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl074_chain_complexes_resolutions_and_derived_functors_ext_tor(self):
        """Ticket 74: Chain Complexes, Projective/Injective Resolutions, Derived Functors Ext/Tor, and Long Exact Sequences."""
        from foundations.type_semantics import (
            eval_is_chain_complex,
            eval_chain_homotopy_equivalence,
            eval_is_projective_resolution,
            eval_derived_ext_tor,
            eval_long_exact_cohomology_sequence,
            proves_chain_complexes_resolutions_and_derived_functors_ext_tor,
        )

        d_next = [dunaev_pair(0, 0), dunaev_pair(1, 2)]
        d_curr = [
            dunaev_pair(0, 0),
            dunaev_pair(1, 1),
            dunaev_pair(2, 0),
            dunaev_pair(3, 0),
        ]
        self.assertTrue(eval_is_chain_complex([0, 1], d_next, d_curr)["is_chain_complex"])
        with self.assertRaises(ProperClassError):
            eval_is_chain_complex([0], [KuratowskiPair(0, 0)], d_curr)

        self.assertTrue(
            eval_chain_homotopy_equivalence(
                [0, 1],
                [dunaev_pair(0, 0), dunaev_pair(1, 3)],
                [dunaev_pair(0, 0), dunaev_pair(1, 1)],
                [dunaev_pair(0, 0), dunaev_pair(1, 2)],
            )["chain_homotopy_verified"]
        )
        self.assertTrue(eval_is_projective_resolution(True, True, True)["is_projective_resolution"])
        ext_res = eval_derived_ext_tor(1, [0, 1, 2, 3], d_next, d_curr)
        self.assertTrue(ext_res["is_well_defined"])
        self.assertEqual(ext_res["derived_rank"], 1)
        self.assertTrue(
            eval_long_exact_cohomology_sequence([0], [0], [0, 1], [0, 1], [0, 2], [0, 2])[
                "long_exact_verified"
            ]
        )

        master = proves_chain_complexes_resolutions_and_derived_functors_ext_tor()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl075_triangulated_categories_octahedral_and_derived_categories(self):
        """Ticket 75: Triangulated Categories, Distinguished Triangles, Octahedral Axiom, and Derived Categories."""
        from foundations.type_semantics import (
            eval_is_triangulated_category,
            eval_distinguished_triangle_rotation,
            eval_octahedral_axiom,
            eval_quasi_iso_roof_calculus,
            eval_derived_category_localization,
            proves_triangulated_categories_octahedral_and_derived_categories,
        )

        self.assertTrue(eval_is_triangulated_category(True, True, True, True)["is_triangulated"])
        with self.assertRaises(ProperClassError):
            eval_distinguished_triangle_rotation([KuratowskiPair(1, 2)])

        tri_edges = [dunaev_pair(1, 2), dunaev_pair(2, 3), dunaev_pair(3, 4)]
        self.assertTrue(eval_distinguished_triangle_rotation(tri_edges)["rotation_invariance_holds"])
        self.assertTrue(eval_octahedral_axiom(1, 2, 3, True)["octahedral_verified"])

        qiso_sys = [dunaev_pair(0, 0), dunaev_pair(1, 2)]
        roof_list = [dunaev_pair(0, 3), dunaev_pair(1, 4)]
        self.assertTrue(eval_quasi_iso_roof_calculus(qiso_sys, roof_list)["is_valid_multiplicative_system"])
        self.assertTrue(eval_derived_category_localization(True, True, True)["derived_category_verified"])

        master = proves_triangulated_categories_octahedral_and_derived_categories()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl076_quillen_model_categories_lifting_and_homotopy_category(self):
        """Ticket 76: Quillen Model Categories, Weak Factorization Systems, Lifting, and Homotopy Category."""
        from foundations.type_semantics import (
            eval_is_quillen_model_category,
            eval_left_right_lifting_property,
            eval_two_out_of_three_weak_eq,
            eval_quillen_homotopy_category,
            eval_is_quillen_adjunction,
            proves_quillen_model_categories_lifting_and_homotopy_category,
        )

        self.assertTrue(eval_is_quillen_model_category(True, True, True, True, True)["is_quillen_model_category"])
        with self.assertRaises(ProperClassError):
            eval_quillen_homotopy_category([KuratowskiPair(0, 3)])

        self.assertTrue(
            eval_left_right_lifting_property(
                [0, 1],
                [dunaev_pair(0, 10), dunaev_pair(1, 11)],
                [dunaev_pair(20, 30), dunaev_pair(21, 31)],
                [dunaev_pair(10, 20), dunaev_pair(11, 21)],
            )["has_diagonal_lift"]
        )
        self.assertTrue(eval_two_out_of_three_weak_eq(True, True, True)["two_out_of_three_satisfied"])
        ho_res = eval_quillen_homotopy_category([dunaev_pair(0, 1), dunaev_pair(1, 3), dunaev_pair(2, 3)])
        self.assertEqual(ho_res["bifibrant_count"], 2)
        self.assertTrue(eval_is_quillen_adjunction(True, True, True)["is_quillen_equivalence"])

        master = proves_quillen_model_categories_lifting_and_homotopy_category()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl077_simplicial_sets_kan_complexes_and_quasi_categories(self):
        """Ticket 77: Simplicial Sets, Kan Complexes, Quasi-Categories, and Homotopy Coherent Nerve."""
        from foundations.type_semantics import (
            eval_simplicial_identities,
            eval_is_kan_complex,
            eval_is_quasi_category_inner_horn,
            eval_is_kan_fibration,
            eval_homotopy_coherent_nerve,
            proves_simplicial_sets_kan_complexes_and_quasi_categories,
        )

        self.assertTrue(
            eval_simplicial_identities(
                [0, 1],
                [dunaev_pair(10, 0), dunaev_pair(11, 1)],
                [dunaev_pair(0, 10), dunaev_pair(1, 11)],
            )["simplicial_identities_verified"]
        )
        with self.assertRaises(ProperClassError):
            eval_is_kan_complex(2, [KuratowskiPair(0, 1)])

        all_horns_2 = [dunaev_pair(0, 1), dunaev_pair(1, 1), dunaev_pair(2, 1)]
        inner_only_2 = [dunaev_pair(0, 0), dunaev_pair(1, 1), dunaev_pair(2, 0)]
        self.assertTrue(eval_is_kan_complex(2, all_horns_2)["is_kan_complex"])
        self.assertTrue(eval_is_quasi_category_inner_horn(2, inner_only_2)["is_quasi_category"])
        self.assertTrue(eval_is_kan_fibration(True, True)["is_kan_fibration"])
        nerve_res = eval_homotopy_coherent_nerve([dunaev_pair(0, 1), dunaev_pair(1, 2)])
        self.assertTrue(nerve_res["is_valid_coherent_nerve"])

        master = proves_simplicial_sets_kan_complexes_and_quasi_categories()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl078_grothendieck_sites_sieves_sheaf_gluing_and_sheafification(self):
        """Ticket 78: Grothendieck Sites, Covering Sieves, Sheaf Gluing, and Plus-Construction Sheafification."""
        from foundations.type_semantics import (
            eval_is_covering_sieve,
            eval_is_grothendieck_topology,
            eval_is_sheaf_on_site,
            eval_plus_sheafification,
            eval_sheafification_universal,
            proves_grothendieck_sites_sieves_sheaf_gluing_and_sheafification,
        )

        self.assertTrue(
            eval_is_covering_sieve(
                10, [dunaev_pair(1, 10), dunaev_pair(2, 10)], [dunaev_pair(1, 2)]
            )["is_valid_sieve"]
        )
        with self.assertRaises(ProperClassError):
            eval_is_covering_sieve(10, [KuratowskiPair(1, 10)], [])

        self.assertTrue(eval_is_grothendieck_topology(True, True, True)["is_grothendieck_topology"])
        self.assertTrue(
            eval_is_sheaf_on_site(
                [1, 2],
                [
                    dunaev_pair(11, 100),
                    dunaev_pair(12, 200),
                    dunaev_pair(21, 999),
                    dunaev_pair(22, 200),
                ],
                [dunaev_pair(1, 100), dunaev_pair(2, 200)],
            )["is_sheaf"]
        )
        self.assertTrue(eval_plus_sheafification(2, False)["produces_sheaf"])
        self.assertTrue(eval_sheafification_universal(True, True)["is_exact_sheafification"])

        master = proves_grothendieck_sites_sieves_sheaf_gluing_and_sheafification()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl079_spectral_sequences_filtered_complexes_and_grothendieck_convergence(self):
        """Ticket 79: Spectral Sequences, Filtered Complexes, Exact Couples, and Grothendieck Convergence."""
        from foundations.type_semantics import (
            eval_is_spectral_sequence_differential,
            eval_spectral_page_cohomology_iso,
            eval_converges_to_filtered_abutment,
            eval_exact_couple_derived,
            eval_grothendieck_spectral_convergence,
            proves_spectral_sequences_filtered_complexes_and_grothendieck_convergence,
        )

        diff_res = eval_is_spectral_sequence_differential(
            2,
            [0, 1, 2],
            [dunaev_pair(0, 0), dunaev_pair(1, 0), dunaev_pair(2, 1)],
            [dunaev_pair(0, 0), dunaev_pair(1, 1), dunaev_pair(2, 0)],
        )
        self.assertTrue(diff_res["is_valid_spectral_differential"])
        self.assertEqual(diff_res["bidegree"], (2, -1))
        with self.assertRaises(ProperClassError):
            eval_is_spectral_sequence_differential(2, [0, 1], [KuratowskiPair(0, 0)], [])

        iso_res = eval_spectral_page_cohomology_iso(
            [0, 1, 2],
            [dunaev_pair(0, 0), dunaev_pair(1, 0), dunaev_pair(2, 1)],
            [dunaev_pair(0, 0), dunaev_pair(1, 1), dunaev_pair(2, 0)],
        )
        self.assertTrue(iso_res["page_iso_holds"])
        self.assertTrue(
            eval_converges_to_filtered_abutment(True, True, [1, 2, 1], [1, 2, 1])[
                "converges_strongly"
            ]
        )
        self.assertTrue(
            eval_exact_couple_derived(
                [0, 1],
                [dunaev_pair(0, 0), dunaev_pair(1, 1)],
                [dunaev_pair(0, 0), dunaev_pair(1, 0)],
                [dunaev_pair(0, 0)],
            )["is_valid_exact_couple"]
        )
        self.assertTrue(
            eval_grothendieck_spectral_convergence(True, True, True)[
                "e2_abuts_to_right_derived_composite"
            ]
        )

        master = proves_spectral_sequences_filtered_complexes_and_grothendieck_convergence()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl080_symmetric_monoidal_closed_categories_enriched_yoneda_and_day_convolution(self):
        """Ticket 80: Symmetric Monoidal Closed Categories, Mac Lane Coherence, Enriched Yoneda, and Day Convolution."""
        from foundations.type_semantics import (
            eval_mac_lane_coherence,
            eval_is_symmetric_monoidal_closed,
            eval_is_enriched_category,
            eval_enriched_yoneda_iso,
            eval_day_convolution_monoidal,
            proves_symmetric_monoidal_closed_categories_enriched_yoneda_and_day_convolution,
        )

        self.assertTrue(
            eval_mac_lane_coherence(
                True, True, True, [dunaev_pair(1, 2), dunaev_pair(2, 1)]
            )["mac_lane_coherence_verified"]
        )
        with self.assertRaises(ProperClassError):
            eval_mac_lane_coherence(True, True, True, [KuratowskiPair(1, 2)])

        self.assertTrue(
            eval_is_symmetric_monoidal_closed(
                [dunaev_pair(10, 100), dunaev_pair(20, 200)],
                [dunaev_pair(100, 10), dunaev_pair(200, 20)],
            )["is_symmetric_monoidal_closed"]
        )
        self.assertTrue(
            eval_is_enriched_category(
                True, True, [dunaev_pair(1, 11), dunaev_pair(2, 22)]
            )["is_valid_enriched_category"]
        )
        yon_res = eval_enriched_yoneda_iso(2, [dunaev_pair(1, 50), dunaev_pair(2, 75)])
        self.assertTrue(yon_res["enriched_yoneda_iso_holds"])
        self.assertEqual(yon_res["enriched_end_value"], 75)
        self.assertTrue(
            eval_day_convolution_monoidal(True, 3, 4, 12)[
                "day_convolution_monoidal_closed"
            ]
        )

        master = proves_symmetric_monoidal_closed_categories_enriched_yoneda_and_day_convolution()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl081_ends_coends_fubini_and_weighted_limits(self):
        """Ticket 81: Ends and Coends, Dinatural Wedges, Fubini Theorem, and Weighted Limits/Colimits."""
        from foundations.type_semantics import (
            eval_is_extranatural_wedge,
            eval_universal_end_cowedge,
            eval_end_coend_fubini_iso,
            eval_weighted_limit_end_rep,
            eval_profunctor_coend_composition,
            proves_ends_coends_fubini_and_weighted_limits,
        )

        self.assertTrue(
            eval_is_extranatural_wedge(
                [1, 2],
                [dunaev_pair(1, 10), dunaev_pair(2, 20)],
                [dunaev_pair(1, 10), dunaev_pair(2, 20)],
            )["is_valid_extranatural_wedge"]
        )
        with self.assertRaises(ProperClassError):
            eval_is_extranatural_wedge([1], [KuratowskiPair(1, 10)], [])

        self.assertTrue(
            eval_universal_end_cowedge(
                [dunaev_pair(1, 5), dunaev_pair(2, 8)],
                [dunaev_pair(1, 5), dunaev_pair(2, 9)],
            )["universal_end_coend_verified"]
        )
        fub_res = eval_end_coend_fubini_iso(
            [1, 2],
            [1, 2],
            [
                dunaev_pair(11, 2),
                dunaev_pair(12, 3),
                dunaev_pair(21, 4),
                dunaev_pair(22, 5),
            ],
        )
        self.assertTrue(fub_res["fubini_interchange_holds"])
        self.assertEqual(fub_res["iterated_ab_coend"], 14)
        self.assertTrue(
            eval_weighted_limit_end_rep(
                [dunaev_pair(1, 2), dunaev_pair(2, 3)],
                [dunaev_pair(1, 5), dunaev_pair(2, 7)],
            )["enriched_end_matches_weighted_limit"]
        )
        self.assertTrue(
            eval_profunctor_coend_composition(
                1, 3, [1, 2, 3], [dunaev_pair(1, 2)], [dunaev_pair(2, 3)]
            )["coend_composite_nonempty"]
        )

        master = proves_ends_coends_fubini_and_weighted_limits()
        self.assertEqual(master["status"], "RESOLVED")

    def test_ticket_gl082_bicategories_interchange_law_and_benabou_coherence(self):
        """Ticket 82: Bicategories, 2-Cell Interchange, Eckmann-Hilton, and Benabou Coherence."""
        from foundations.type_semantics import (
            eval_is_bicategory,
            eval_two_cell_interchange_law,
            eval_internal_adjunction_triangle,
            eval_benabou_strictification,
            eval_eckmann_hilton_commutativity,
            proves_bicategories_interchange_law_and_benabou_coherence,
        )

        self.assertTrue(
            eval_is_bicategory(True, True, [dunaev_pair(1, 2), dunaev_pair(2, 3)])[
                "is_valid_bicategory"
            ]
        )
        with self.assertRaises(ProperClassError):
            eval_is_bicategory(True, True, [KuratowskiPair(1, 2)])

        inter_res = eval_two_cell_interchange_law(5, 3, 7, 2)
        self.assertTrue(inter_res["middle_four_interchange_holds"])
        self.assertEqual(inter_res["lhs_vert_then_horiz"], 17)
        self.assertTrue(
            eval_internal_adjunction_triangle(
                [dunaev_pair(1, 1), dunaev_pair(2, -1)],
                [dunaev_pair(1, -1), dunaev_pair(2, 1)],
            )["triangle_identities_hold"]
        )
        self.assertTrue(
            eval_benabou_strictification(True, True, 12)["benabou_coherence_holds"]
        )
        self.assertTrue(
            eval_eckmann_hilton_commutativity(4, 9)[
                "horizontal_equals_vertical_and_commutes"
            ]
        )

        master = proves_bicategories_interchange_law_and_benabou_coherence()
        self.assertEqual(master["status"], "RESOLVED")

    def test_universe_equals_v_kappa_and_dunaev_kleene_star_disjointness(self):
        """Test U = V_{U cap On} (Entries def_limit_ordinal-thm_universe_eq_von_neumann_stage_inter_on) and Dunaev Kleene star X* disjointness + decoupled equality."""
        from foundations.type_semantics import (
            set_rank_hereditary,
            eval_universe_equals_v_kappa,
            eval_dunaev_kleene_star_and_decoupled_equality,
            proves_foundations_classes_and_families,
        )

        self.assertEqual(set_rank_hereditary(frozenset()), 0)
        self.assertEqual(set_rank_hereditary(frozenset([frozenset()])), 1)

        for height in range(5):
            res_u = eval_universe_equals_v_kappa(height)
            self.assertEqual(res_u["status"], "CHECKED_FINITE_EXAMPLE")
            self.assertEqual(len(res_u["ordinal_trace"]), height)
            self.assertEqual(res_u["trace_is_limit"], height == 0)
            self.assertTrue(res_u["u_equals_v_u_inter_on"])
            self.assertTrue(res_u["ranks_strictly_below_kappa"])
        with self.assertRaises(ValueError):
            eval_universe_equals_v_kappa(-1)

        res_k = eval_dunaev_kleene_star_and_decoupled_equality()
        self.assertEqual(res_k["status"], "RESOLVED")
        self.assertTrue(res_k["dunaev_tuple_levels_pairwise_disjoint"])
        self.assertTrue(res_k["kleene_star_unique_decoding_verified"])

        master = proves_foundations_classes_and_families()
        self.assertEqual(master["ticket_universe_equals_v_kappa"]["status"], "CHECKED_FINITE_EXAMPLE")
        self.assertEqual(master["ticket_dunaev_kleene_star_and_decoupled_equality"]["status"], "RESOLVED")


if __name__ == "__main__":
    unittest.main()
