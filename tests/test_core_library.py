import unittest

from check_core_library import check_target


class CoreLibraryTest(unittest.TestCase):
    def setUp(self):
        self.target = dict(entry="example", kernel_ast_unicode="A",
                           judgements_unicode="", side_condition_unicode="",
                           allowed_axioms=["base"], allowed_definitions=[])
        self.entry = dict(name="example", num="1", kind="Theorem", status="Verified",
                          verification="Verified", core_only=True, extensions_used=[],
                          axioms_used=["base"], defs_used=[], kernel_ast_unicode="A",
                          judgements_unicode="", side_condition_unicode="")

    def test_exact_core_theorem(self):
        self.assertEqual(check_target(self.target, [self.entry]), [])

    def test_renumbering_keeps_the_same_theorem(self):
        self.assertEqual(check_target(self.target, [dict(self.entry, num="42")]), [])

    def test_weaker_statement_or_extra_dependencies(self):
        for field, value in (("kernel_ast_unicode", "H implies A"),
                             ("side_condition_unicode", "H"),
                             ("judgements_unicode", "H"),
                             ("core_only", None), ("extensions_used", ["reflection"]),
                             ("axioms_used", ["unchecked"]), ("defs_used", ["extra"]),
                             ("kind", "Axiom"), ("verification", "postulated"), ("axioms_used", None)):
            with self.subTest(field=field):
                self.assertTrue(check_target(self.target, [dict(self.entry, **{field: value})]))

    def test_missing_and_ambiguous_evidence(self):
        for entries in ([], [self.entry, self.entry]):
            self.assertTrue(check_target(self.target, entries))

    def test_conditional_entry_cannot_fill_open_obligation(self):
        self.assertTrue(check_target({"obligation": "prove existence"}, [self.entry]))
