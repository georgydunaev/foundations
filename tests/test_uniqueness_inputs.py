"""Uniqueness is about distinct elements; explicit binder choices are honored."""

import unittest

from foundations.logic import (
    AtMostOne, BinderHygieneError, Eq, ExistsUnique, Neq, Var,
    eval_at_most_one_predicate, eval_exists_unique_predicate, eval_formula,
    expand_at_most_one,
)

from foundations.descriptors import iota_descriptor, unique_choice_descriptor, NonUniqueWitnessError
from foundations.pfol import pfol_iota


class TestUniquenessInputs(unittest.TestCase):
    def test_partial_binder_names_are_preserved(self):
        phi = Neq(Var("z"), Var("x"))
        first = expand_at_most_one(phi, "z", introduced_var1="y2")
        self.assertEqual(first.var, "y2")
        self.assertNotEqual(first.body.var, first.var)
        second = expand_at_most_one(phi, "z", introduced_var2="y1")
        self.assertEqual(second.body.var, "y1")
        self.assertNotEqual(second.var, second.body.var)
        for fm in [first, second]:
            self.assertEqual(fm.free_vars(), {"x"})
            self.assertFalse(eval_formula(fm, [0, 1, 2], {"x": 0}))

    def test_partial_capturing_names_are_rejected(self):
        phi = Neq(Var("z"), Var("x"))
        for kwargs in [{"introduced_var1": "x"}, {"introduced_var2": "x"}]:
            with self.assertRaises(BinderHygieneError):
                expand_at_most_one(phi, "z", **kwargs)

    def test_explicit_forbidden_names_are_rejected(self):
        phi = Eq(Var("z"), Var("z"))
        for kwargs in [{"introduced_var1": "u"}, {"introduced_var2": "u"},
                       {"introduced_var1": "u", "introduced_var2": "v"}]:
            with self.assertRaisesRegex(BinderHygieneError, "forbidden"):
                expand_at_most_one(phi, "z", forbidden={"u"}, **kwargs)

    def test_descriptions_agree_on_repeated_unhashable_witnesses(self):
        for choose in [iota_descriptor, unique_choice_descriptor, pfol_iota]:
            self.assertEqual(choose(lambda _: True, [[1], [1]]), [1])
        with self.assertRaises(NonUniqueWitnessError):
            iota_descriptor(lambda _: True, [[1], [2], [1]])
        self.assertIsNone(pfol_iota(lambda _: True, [[1], [2], [1]]))
        fallback = object()
        self.assertIs(unique_choice_descriptor(lambda _: True, [[1], [2]], fallback), fallback)

    def test_repeated_witnesses_agree_with_expansion(self):
        phi = Eq(Var("z"), Var("z"))
        for domain, at_most, unique in [([], True, False), ([None, None], True, True),
                                       ([[1], [1]], True, True), ([[1], [2], [1]], False, False)]:
            with self.subTest(domain=domain):
                self.assertEqual(eval_formula(AtMostOne("z", phi), domain, {}), at_most)
                self.assertEqual(eval_formula(ExistsUnique("z", phi), domain, {}), unique)
                self.assertEqual(eval_formula(expand_at_most_one(phi, "z"), domain, {}), at_most)
                self.assertEqual(eval_at_most_one_predicate(lambda _: True, domain), at_most)
                self.assertEqual(eval_exists_unique_predicate(lambda _: True, domain), unique)


if __name__ == "__main__":
    unittest.main()
