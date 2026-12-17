#!/usr/bin/env python3
"""Tests for MKTD Standard ML foundations."""

from pathlib import Path
import shutil
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
MKTD_ML = ROOT / "examples" / "mktd_foundations.ML"
POLY = shutil.which("poly")


class TestMKTDML(unittest.TestCase):
    def test_file_exists(self):
        self.assertTrue(MKTD_ML.exists(), f"Missing {MKTD_ML}")

    def test_contents_structure(self):
        content = MKTD_ML.read_text(encoding="utf-8")
        self.assertIn("signature MKTD_FOUNDATIONS", content)
        self.assertIn("structure MKTD_Foundations", content)
        self.assertIn("dunaev_pair", content)
        self.assertIn("dunaev_fst", content)
        self.assertIn("dunaev_snd", content)
        self.assertIn("KuratowskiPair", content)
        self.assertIn("ProperClassKuratowskiException", content)
        self.assertIn("Class_Type", content)
        self.assertIn("total_eval", content)
        self.assertIn("guarded_eval", content)
        self.assertIn("russell_class", content)
        self.assertIn("prove_russell_is_proper_class", content)
        self.assertIn("prove_separation", content)
        self.assertIn("prove_dunaev_pair_injectivity", content)
        self.assertIn("axiom_class_comprehension", content)
        self.assertIn("prove_tau_spec", content)
        self.assertIn("prove_iota_spec", content)
        self.assertIn("prove_epsilon_empty", content)
        self.assertIn("eval_tau", content)
        self.assertIn("eval_iota", content)
        self.assertIn("eval_unique_choice", content)
        self.assertIn("prove_transfinite_induction", content)
        self.assertIn("prove_transfinite_recursion", content)
        self.assertIn("eval_transfinite_recursion", content)
        self.assertIn("cat_pairing_morphism", content)
        self.assertIn("cat_equalizer", content)
        self.assertIn("cat_subobject_comprehension", content)
        self.assertIn("prove_categorical_product", content)
        self.assertIn("relativize", content)
        self.assertIn("eval_sat", content)
        self.assertIn("axiom_tarski_truth", content)
        self.assertIn("axiom_relativization", content)
        self.assertIn("prove_tarski_truth", content)
        self.assertIn("eval_cumulative_level", content)
        self.assertIn("eval_reflects", content)
        self.assertIn("axiom_reflection_schema", content)
        self.assertIn("prove_reflection_schema", content)
        self.assertIn("cat_functor", content)
        self.assertIn("natural_trans", content)
        self.assertIn("cat_identity_functor", content)
        self.assertIn("cat_comp_functors", content)
        self.assertIn("check_naturality", content)
        self.assertIn("cat_dunaev_coprod", content)
        self.assertIn("cat_copairing_morphism", content)
        self.assertIn("cat_pullback_eval", content)
        self.assertIn("cat_pullback_cone_morphism", content)
        self.assertIn("cat_pushout_eval", content)
        self.assertIn("cat_slice_obj", content)
        self.assertIn("cat_slice_morphism_p", content)
        self.assertIn("cat_slice_product", content)
        self.assertIn("axiom_pullback_square", content)
        self.assertIn("axiom_pushout_square", content)
        self.assertIn("axiom_equalizer_pullback_duality", content)
        self.assertIn("axiom_slice_product_pullback", content)
        self.assertIn("axiom_limit_colimit_duality", content)
        self.assertIn("prove_pullback_square", content)
        self.assertIn("prove_pushout_square", content)
        self.assertIn("prove_equalizer_pullback_duality", content)
        self.assertIn("prove_slice_product_pullback", content)
        self.assertIn("prove_limit_colimit_duality", content)
        self.assertIn("mk_hartogs", content)
        self.assertIn("eval_hartogs_finite", content)
        self.assertIn("check_injection_exists", content)
        self.assertIn("axiom_hartogs", content)
        self.assertIn("prove_hartogs", content)
        self.assertIn("scotts_trick_eval", content)
        self.assertIn("axiom_scotts_trick", content)
        self.assertIn("prove_scotts_trick", content)
        self.assertIn("eval_cardinal_size", content)
        self.assertIn("check_limitation_of_size", content)
        self.assertIn("axiom_limitation_of_size", content)
        self.assertIn("prove_limitation_of_size", content)
        self.assertIn("axiom_limitation_of_size_cardinal", content)
        self.assertIn("prove_limitation_of_size_cardinal", content)
        self.assertIn("eval_ord_add", content)
        self.assertIn("eval_ord_mult", content)
        self.assertIn("eval_ord_exp", content)
        self.assertIn("axiom_ord_add_zero", content)
        self.assertIn("axiom_ord_add_succ", content)
        self.assertIn("axiom_ord_mult_zero", content)
        self.assertIn("axiom_ord_mult_succ", content)
        self.assertIn("axiom_ord_exp_zero", content)
        self.assertIn("axiom_ord_exp_succ", content)
        self.assertIn("prove_ord_add_zero", content)
        self.assertIn("prove_ord_add_succ", content)
        self.assertIn("prove_ord_mult_zero", content)
        self.assertIn("prove_ord_mult_succ", content)
        self.assertIn("prove_ord_exp_zero", content)
        self.assertIn("prove_ord_exp_succ", content)
        self.assertIn("prove_ord_addition_noncommutative", content)
        self.assertIn("prove_ord_multiplication_noncommutative", content)

        # Grothendieck Universes, Inaccessible Cardinals, and Internalized Satisfaction
        self.assertIn("axiom_grothendieck_universe", content)
        self.assertIn("prove_grothendieck_universe", content)
        self.assertIn("axiom_inaccessible_universe", content)
        self.assertIn("prove_inaccessible_universe", content)
        self.assertIn("axiom_inaccessible_models_zfc", content)
        self.assertIn("prove_inaccessible_models_zfc", content)
        self.assertIn("axiom_level_reflection", content)
        self.assertIn("prove_level_reflection", content)
        self.assertIn("axiom_internalized_satisfaction", content)
        self.assertIn("prove_internalized_satisfaction", content)
        self.assertIn("eval_is_transitive", content)
        self.assertIn("eval_is_grothendieck", content)
        self.assertIn("eval_internalized_sat", content)

        # Godel Constructible Hierarchy L_alpha, Def(X), and Delta_0 Absoluteness
        self.assertIn("DefPowerset", content)
        self.assertIn("LAlpha", content)
        self.assertIn("LUniv", content)
        self.assertIn("check_is_delta0", content)
        self.assertIn("eval_def_powerset", content)
        self.assertIn("eval_l_stage", content)
        self.assertIn("eval_is_constructible", content)
        self.assertIn("eval_delta0_satisfaction", content)
        self.assertIn("eval_delta0_absoluteness", content)
        self.assertIn("axiom_def_powerset", content)
        self.assertIn("prove_def_powerset", content)
        self.assertIn("axiom_l_zero", content)
        self.assertIn("prove_l_zero", content)
        self.assertIn("axiom_l_succ", content)
        self.assertIn("prove_l_succ", content)
        self.assertIn("axiom_l_limit", content)
        self.assertIn("prove_l_limit", content)
        self.assertIn("axiom_is_constructible", content)
        self.assertIn("prove_is_constructible", content)
        self.assertIn("axiom_v_equals_l", content)
        self.assertIn("prove_v_equals_l", content)
        self.assertIn("axiom_delta0_absoluteness", content)
        self.assertIn("prove_delta0_absoluteness", content)
        self.assertIn("axiom_l_models_zfc", content)
        self.assertIn("prove_l_models_zfc", content)
        self.assertIn("prove_pairing_delta0_absolute", content)
        self.assertIn("prove_union_delta0_absolute", content)
        self.assertIn("prove_empty_set_delta0_absolute", content)
        self.assertIn("prove_bounded_quant_delta0_absolute", content)

        # Canonical Well-Ordering of L, AC in L (L |= AC), and Condensation Scaffolding
        self.assertIn("LWellOrder", content)
        self.assertIn("GodelCode", content)
        self.assertIn("ElemSubmodel", content)
        self.assertIn("TransCollapse", content)
        self.assertIn("ChoiceFnL", content)
        self.assertIn("IsWellOrdered", content)
        self.assertIn("LWellOrders", content)
        self.assertIn("AxiomChoiceL", content)
        self.assertIn("ElemSubmodelFm", content)
        self.assertIn("ExtensionalRel", content)
        self.assertIn("TransCollapseFm", content)
        self.assertIn("CondensationScaffold", content)
        self.assertIn("checksum_fm", content)
        self.assertIn("eval_canonical_well_ordering_l", content)
        self.assertIn("check_is_well_ordered", content)
        self.assertIn("eval_l_choice", content)
        self.assertIn("eval_tarski_vaught", content)
        self.assertIn("eval_mostowski_collapse", content)
        self.assertIn("axiom_canonical_well_order", content)
        self.assertIn("prove_canonical_well_order", content)
        self.assertIn("axiom_well_ordering_l", content)
        self.assertIn("prove_well_ordering_l", content)
        self.assertIn("axiom_l_models_ac", content)
        self.assertIn("prove_l_models_ac", content)
        self.assertIn("axiom_tarski_vaught_criterion", content)
        self.assertIn("prove_tarski_vaught_criterion", content)
        self.assertIn("axiom_mostowski_collapse", content)
        self.assertIn("prove_mostowski_collapse", content)
        self.assertIn("axiom_condensation_scaffold", content)
        self.assertIn("prove_condensation_scaffold", content)

        # Godel Condensation Lemma and Generalized Continuum Hypothesis in L (Ticket 7725)
        self.assertIn("SkolemHull", content)
        self.assertIn("CardSucc", content)
        self.assertIn("PowersetL", content)
        self.assertIn("CondenseTarget", content)
        self.assertIn("IsCardinal", content)
        self.assertIn("IsCardSucc", content)
        self.assertIn("CondensationLemma", content)
        self.assertIn("LowenheimSkolemReflection", content)
        self.assertIn("RankBounding", content)
        self.assertIn("SubclassPowersetL", content)
        self.assertIn("CardPowersetLEq", content)
        self.assertIn("AxiomGCHInL", content)
        self.assertIn("eval_membership_closure_l", content)
        self.assertIn("eval_condensation_lemma", content)
        self.assertIn("eval_rank_bounding", content)
        self.assertIn("eval_constructible_powerset", content)
        self.assertIn("eval_gch_in_l", content)
        self.assertIn("axiom_condensation_lemma", content)
        self.assertIn("prove_condensation_lemma", content)
        self.assertIn("axiom_lowenheim_skolem_l", content)
        self.assertIn("prove_lowenheim_skolem_l", content)
        self.assertIn("axiom_rank_bounding", content)
        self.assertIn("prove_rank_bounding", content)
        self.assertIn("axiom_powerset_l_bound", content)
        self.assertIn("prove_powerset_l_bound", content)
        self.assertIn("axiom_gch_in_l", content)
        self.assertIn("prove_gch_in_l", content)

        # Inner Model Theory and Relative Consistency of AC and GCH (Ticket 7726)
        self.assertIn("GodelF1", content)
        self.assertIn("GodelF2", content)
        self.assertIn("GodelF3", content)
        self.assertIn("GodelF4", content)
        self.assertIn("GodelF5", content)
        self.assertIn("GodelF6", content)
        self.assertIn("GodelF7", content)
        self.assertIn("GodelF8", content)
        self.assertIn("TheoryMK", content)
        self.assertIn("TheoryMK_AC_GCH", content)
        self.assertIn("IsInnerModel", content)
        self.assertIn("OrdInModel", content)
        self.assertIn("ClosedGodelOps", content)
        self.assertIn("FormulaAbsolute", content)
        self.assertIn("ConsistencyOf", content)
        self.assertIn("RelativeConsistency", content)
        self.assertIn("AxiomConMKImpliesConMKACGCH", content)
        self.assertIn("eval_godel_f1", content)
        self.assertIn("eval_godel_f2", content)
        self.assertIn("eval_godel_f3", content)
        self.assertIn("eval_godel_f4", content)
        self.assertIn("eval_godel_f5", content)
        self.assertIn("eval_godel_f6", content)
        self.assertIn("eval_godel_f7", content)
        self.assertIn("eval_godel_f8", content)
        self.assertIn("eval_is_inner_model", content)
        self.assertIn("eval_formula_absoluteness", content)
        self.assertIn("eval_relative_consistency", content)
        self.assertIn("axiom_inner_model", content)
        self.assertIn("prove_inner_model", content)
        self.assertIn("axiom_l_is_inner_model", content)
        self.assertIn("prove_l_is_inner_model", content)
        self.assertIn("axiom_delta0_inner_model_absoluteness", content)
        self.assertIn("prove_delta0_inner_model_absoluteness", content)
        self.assertIn("axiom_relative_consistency_ac_gch", content)
        self.assertIn("prove_relative_consistency_ac_gch", content)
        self.assertIn("axiom_con_zf_implies_con_zfc_gch", content)
        self.assertIn("prove_con_zf_implies_con_zfc_gch", content)

        # Forcing Foundations, Posets, Generic Filters, and Names (Ticket 7727)
        self.assertIn("Poset", content)
        self.assertIn("PosetLeq", content)
        self.assertIn("PosetOne", content)
        self.assertIn("ForcingName", content)
        self.assertIn("CanonicalCheckName", content)
        self.assertIn("GenericName", content)
        self.assertIn("NameValuation", content)
        self.assertIn("GenericExtension", content)
        self.assertIn("CohenPoset", content)
        self.assertIn("PosetCompat", content)
        self.assertIn("PosetIncompat", content)
        self.assertIn("IsAntichain", content)
        self.assertIn("HasCCC", content)
        self.assertIn("IsDense", content)
        self.assertIn("IsDenseBelow", content)
        self.assertIn("IsFilter", content)
        self.assertIn("IsGenericFilter", content)
        self.assertIn("Forces", content)
        self.assertIn("TruthLemmaFm", content)
        self.assertIn("GenericExtensionSat", content)
        self.assertIn("mk_poset", content)
        self.assertIn("eval_compat", content)
        self.assertIn("eval_incompat", content)
        self.assertIn("eval_is_antichain", content)
        self.assertIn("eval_is_dense", content)
        self.assertIn("eval_is_dense_below", content)
        self.assertIn("eval_is_filter", content)
        self.assertIn("eval_is_generic", content)
        self.assertIn("mk_name", content)
        self.assertIn("eval_val_g", content)
        self.assertIn("eval_forces", content)
        self.assertIn("eval_truth_lemma", content)
        self.assertIn("axiom_poset_compatibility", content)
        self.assertIn("prove_poset_compatibility", content)
        self.assertIn("axiom_antichain", content)
        self.assertIn("prove_antichain", content)
        self.assertIn("axiom_dense_subset", content)
        self.assertIn("prove_dense_subset", content)
        self.assertIn("axiom_generic_filter", content)
        self.assertIn("prove_generic_filter", content)
        self.assertIn("axiom_forcing_truth_lemma", content)
        self.assertIn("prove_forcing_truth_lemma", content)
        self.assertIn("axiom_generic_model_existence", content)
        self.assertIn("prove_generic_model_existence", content)

        # Independence of Continuum Hypothesis & Cohen Reals (Ticket 7728)
        self.assertIn("TheoryMK_AC_NegCH", content)
        self.assertIn("TheoryZFC", content)
        self.assertIn("TheoryZFC_CH", content)
        self.assertIn("TheoryZFC_NegCH", content)
        self.assertIn("CohenFamilyPoset", content)
        self.assertIn("CohenRealName", content)
        self.assertIn("Aleph", content)
        self.assertIn("ContinuumSize", content)
        self.assertIn("CardinalsPreserved", content)
        self.assertIn("DistinctCohenReals", content)
        self.assertIn("ContinuumHypothesis", content)
        self.assertIn("NegContinuumHypothesis", content)
        self.assertIn("ContinuumAtLeastAleph2", content)
        self.assertIn("IndependenceOfCH", content)
        self.assertIn("mk_cohen_family_poset", content)
        self.assertIn("mk_cohen_real_name", content)
        self.assertIn("eval_cohen_real_val", content)
        self.assertIn("eval_distinct_reals", content)
        self.assertIn("eval_ccc_cardinal_preservation", content)
        self.assertIn("eval_continuum_at_least_aleph2", content)
        self.assertIn("axiom_ccc_preserves_cardinals", content)
        self.assertIn("prove_ccc_preserves_cardinals", content)
        self.assertIn("axiom_cohen_reals_distinct", content)
        self.assertIn("prove_cohen_reals_distinct", content)
        self.assertIn("axiom_continuum_at_least_aleph2", content)
        self.assertIn("prove_continuum_at_least_aleph2", content)
        self.assertIn("axiom_generic_extension_neg_ch", content)
        self.assertIn("prove_generic_extension_neg_ch", content)
        self.assertIn("axiom_relative_consistency_neg_ch", content)
        self.assertIn("prove_relative_consistency_neg_ch", content)
        self.assertIn("axiom_con_zfc_implies_con_zfc_neg_ch", content)
        self.assertIn("prove_con_zfc_implies_con_zfc_neg_ch", content)
        self.assertIn("axiom_independence_of_ch", content)
        self.assertIn("prove_independence_of_ch", content)

        # Ticket 7729: Martin's Axiom, Suslin Hypothesis, and c.c.c. Forcing
        self.assertIn("SuslinTree", content)
        self.assertIn("TreePoset", content)
        self.assertIn("TheoryMK_AC_MA_NegCH", content)
        self.assertIn("TheoryZFC_MA_NegCH", content)
        self.assertIn("TheoryZFC_Diamond", content)
        self.assertIn("TheoryZFC_SH", content)
        self.assertIn("TheoryZFC_NegSH", content)
        self.assertIn("MartinsAxiom", content)
        self.assertIn("MartinsAxiomFull", content)
        self.assertIn("IsSuslinTree", content)
        self.assertIn("SuslinHypothesis", content)
        self.assertIn("NegSuslinHypothesis", content)
        self.assertIn("DiamondPrinciple", content)
        self.assertIn("MAImpliesSH", content)
        self.assertIn("DiamondImpliesNegSH", content)
        self.assertIn("IndependenceOfSH", content)
        self.assertIn("mk_suslin_tree", content)
        self.assertIn("mk_tree_poset", content)
        self.assertIn("eval_is_suslin_tree", content)
        self.assertIn("eval_ma_kappa", content)
        self.assertIn("eval_ma_implies_sh", content)
        self.assertIn("eval_diamond_implies_neg_sh", content)
        self.assertIn("axiom_suslin_tree_has_ccc_poset", content)
        self.assertIn("prove_suslin_tree_has_ccc_poset", content)
        self.assertIn("axiom_ma_dense_family_filter", content)
        self.assertIn("prove_ma_dense_family_filter", content)
        self.assertIn("axiom_ma_aleph1_implies_sh", content)
        self.assertIn("prove_ma_aleph1_implies_sh", content)
        self.assertIn("axiom_diamond_implies_neg_sh", content)
        self.assertIn("prove_diamond_implies_neg_sh", content)
        self.assertIn("axiom_relative_consistency_sh", content)
        self.assertIn("prove_relative_consistency_sh", content)
        self.assertIn("axiom_con_zfc_implies_con_zfc_sh", content)
        self.assertIn("prove_con_zfc_implies_con_zfc_sh", content)
        self.assertIn("axiom_con_zfc_implies_con_zfc_neg_sh", content)
        self.assertIn("prove_con_zfc_implies_con_zfc_neg_sh", content)
        self.assertIn("axiom_independence_of_sh", content)
        self.assertIn("prove_independence_of_sh", content)

        # Ticket 7730: Easton's Theorem and Levy Collapse
        self.assertIn("EastonFunction", content)
        self.assertIn("EastonPoset", content)
        self.assertIn("LevyCollapsePoset", content)
        self.assertIn("SolovayModel", content)
        self.assertIn("TheoryZFC_Easton", content)
        self.assertIn("TheoryZFC_Inaccessible", content)
        self.assertIn("TheoryZF_DC_Lebesgue", content)
        self.assertIn("TheoryZFC_LevyCollapse", content)
        self.assertIn("IsEastonFunction", content)
        self.assertIn("EastonSupportCondition", content)
        self.assertIn("PreservesCofinalities", content)
        self.assertIn("EastonPowersTheorem", content)
        self.assertIn("IsLevyCollapse", content)
        self.assertIn("LevyCollapsesToOmega1", content)
        self.assertIn("SolovayModelLebesgue", content)
        self.assertIn("RelativeConsistencyEaston", content)
        self.assertIn("RelativeConsistencySolovay", content)
        self.assertIn("mk_easton_function", content)
        self.assertIn("mk_easton_poset", content)
        self.assertIn("mk_levy_collapse_poset", content)
        self.assertIn("eval_is_easton_function", content)
        self.assertIn("eval_easton_support", content)
        self.assertIn("eval_levy_collapse", content)
        self.assertIn("eval_solovay_model", content)
        self.assertIn("axiom_easton_function_conditions", content)
        self.assertIn("prove_easton_function_conditions", content)
        self.assertIn("axiom_easton_poset_preserves_cofinalities", content)
        self.assertIn("prove_easton_poset_preserves_cofinalities", content)
        self.assertIn("axiom_easton_powers_theorem", content)
        self.assertIn("prove_easton_powers_theorem", content)
        self.assertIn("axiom_relative_consistency_easton", content)
        self.assertIn("prove_relative_consistency_easton", content)
        self.assertIn("axiom_levy_collapse_properties", content)
        self.assertIn("prove_levy_collapse_properties", content)
        self.assertIn("axiom_levy_collapses_to_omega1", content)
        self.assertIn("prove_levy_collapses_to_omega1", content)
        self.assertIn("axiom_solovay_model_lebesgue", content)
        self.assertIn("prove_solovay_model_lebesgue", content)
        self.assertIn("axiom_relative_consistency_solovay", content)
        self.assertIn("prove_relative_consistency_solovay", content)

        # Ticket 7731: Large Cardinals, Ultrafilters, and Scott's Theorem
        self.assertIn("InaccessibleCardinal", content)
        self.assertIn("MahloCardinal", content)
        self.assertIn("WeaklyCompactCardinal", content)
        self.assertIn("MeasurableCardinal", content)
        self.assertIn("UltrafilterOn", content)
        self.assertIn("ElementaryEmbedding", content)
        self.assertIn("Ultrapower", content)
        self.assertIn("ZeroSharp", content)
        self.assertIn("TheoryZFC_Mahlo", content)
        self.assertIn("TheoryZFC_Measurable", content)
        self.assertIn("InaccessibleDef", content)
        self.assertIn("IsMahlo", content)
        self.assertIn("IsStationaryIn", content)
        self.assertIn("IsWeaklyCompact", content)
        self.assertIn("HasTreeProperty", content)
        self.assertIn("IsMeasurable", content)
        self.assertIn("IsKappaCompleteUltrafilter", content)
        self.assertIn("IsElementaryEmbedding", content)
        self.assertIn("CriticalPoint", content)
        self.assertIn("IsUltrapower", content)
        self.assertIn("ScottsTheoremVNotL", content)
        self.assertIn("ExistsZeroSharp", content)
        self.assertIn("mk_inaccessible_cardinal", content)
        self.assertIn("mk_mahlo_cardinal", content)
        self.assertIn("mk_weakly_compact_cardinal", content)
        self.assertIn("mk_measurable_cardinal", content)
        self.assertIn("mk_ultrafilter", content)
        self.assertIn("mk_elementary_embedding", content)
        self.assertIn("mk_ultrapower", content)
        self.assertIn("mk_zero_sharp", content)
        self.assertIn("eval_is_inaccessible", content)
        self.assertIn("eval_is_mahlo", content)
        self.assertIn("eval_tree_property", content)
        self.assertIn("eval_is_measurable", content)
        self.assertIn("eval_elementary_embedding", content)
        self.assertIn("eval_scotts_theorem", content)
        self.assertIn("axiom_inaccessible_definition", content)
        self.assertIn("prove_inaccessible_definition", content)
        self.assertIn("axiom_mahlo_characterization", content)
        self.assertIn("prove_mahlo_characterization", content)
        self.assertIn("axiom_weakly_compact_tree_property", content)
        self.assertIn("prove_weakly_compact_tree_property", content)
        self.assertIn("axiom_measurable_ultrafilter", content)
        self.assertIn("prove_measurable_ultrafilter", content)
        self.assertIn("axiom_measurable_elementary_embedding", content)
        self.assertIn("prove_measurable_elementary_embedding", content)
        self.assertIn("axiom_ultrapower_construction", content)
        self.assertIn("prove_ultrapower_construction", content)
        self.assertIn("axiom_scotts_theorem", content)
        self.assertIn("prove_scotts_theorem", content)
        self.assertIn("axiom_relative_consistency_measurable", content)
        self.assertIn("prove_relative_consistency_measurable", content)

        # Ticket 7732: Constructible Universe L, Godel Condensation Lemma, and L |= GCH
        self.assertIn("DefinablePowerSet", content)
        self.assertIn("LStage", content)
        self.assertIn("ConstructibleUniverse", content)
        self.assertIn("TheoryZFC_L", content)
        self.assertIn("IsDefinableSubset", content)
        self.assertIn("InLStage", content)
        self.assertIn("InL", content)
        self.assertIn("LGCHTheorem", content)
        self.assertIn("LWellOrderingTheorem", content)
        self.assertIn("mk_definable_power_set", content)
        self.assertIn("mk_l_stage", content)
        self.assertIn("mk_constructible_universe", content)
        self.assertIn("mk_theory_zfc_l", content)
        self.assertIn("mk_is_definable_subset", content)
        self.assertIn("mk_in_l_stage", content)
        self.assertIn("mk_in_l", content)
        self.assertIn("mk_condensation_lemma", content)
        self.assertIn("mk_l_gch_theorem", content)
        self.assertIn("mk_l_well_ordering_theorem", content)
        self.assertIn("mk_axiom_v_equals_l", content)
        self.assertIn("eval_is_definable_subset", content)
        self.assertIn("eval_in_l_stage", content)
        self.assertIn("eval_condensation_step", content)
        self.assertIn("eval_l_satisfies_ac", content)
        self.assertIn("eval_l_satisfies_gch", content)
        self.assertIn("axiom_l_stage_definition", content)
        self.assertIn("prove_l_stage_definition", content)
        self.assertIn("axiom_constructible_hierarchy_transitive", content)
        self.assertIn("prove_constructible_hierarchy_transitive", content)
        self.assertIn("axiom_l_satisfies_ac", content)
        self.assertIn("prove_l_satisfies_ac", content)
        self.assertIn("axiom_l_satisfies_gch", content)
        self.assertIn("prove_l_satisfies_gch", content)

        # Ticket 63: Class Inner Model Relativization and Forcing Posets with Dunaev Tagged Names
        self.assertIn("RelativizedClassCompr", content)
        self.assertIn("DunaevPName", content)
        self.assertIn("GenericVal", content)
        self.assertIn("PosetPreorder", content)
        self.assertIn("InnerModelCriterionNBG", content)
        self.assertIn("RelativizedAxiomHolds", content)
        self.assertIn("IsForcingPoset", content)
        self.assertIn("IsDunaevPName", content)
        self.assertIn("CheckNameValIdentity", content)
        self.assertIn("mk_relativized_class_compr", content)
        self.assertIn("mk_dunaev_p_name", content)
        self.assertIn("mk_canonical_check_name_dunaev", content)
        self.assertIn("mk_generic_val", content)
        self.assertIn("mk_poset_preorder", content)
        self.assertIn("mk_inner_model_criterion_nbg", content)
        self.assertIn("mk_relativized_axiom_holds", content)
        self.assertIn("mk_is_forcing_poset", content)
        self.assertIn("mk_is_dunaev_p_name", content)
        self.assertIn("mk_check_name_val_identity", content)
        self.assertIn("relativize_nbg_axiom", content)
        self.assertIn("eval_inner_model_nbg_criterion", content)
        self.assertIn("eval_is_forcing_poset", content)
        self.assertIn("eval_has_ccc_bound", content)
        self.assertIn("eval_dunaev_p_name_well_formed", content)
        self.assertIn("eval_recursive_val_g", content)
        self.assertIn("axiom_inner_model_relativization_criterion", content)
        self.assertIn("prove_inner_model_relativization_criterion", content)
        self.assertIn("axiom_forcing_poset_preorder", content)
        self.assertIn("prove_forcing_poset_preorder", content)
        self.assertIn("axiom_ccc_antichain_condition", content)
        self.assertIn("prove_ccc_antichain_condition", content)
        self.assertIn("axiom_dunaev_pname_well_formed", content)
        self.assertIn("prove_dunaev_pname_well_formed", content)
        self.assertIn("axiom_check_name_generic_val", content)
        self.assertIn("prove_check_name_generic_val", content)
        self.assertIn("axiom_generic_extension_inner_model", content)
        self.assertIn("prove_generic_extension_inner_model", content)

        # 6 Obelisk Mathematical Tickets (def_semi_singleton, def_semi_singleton_subclass, def_class_lists, def_value_at_arg-def_family, stm_negation_completeness_of_full_theory, Fact 8, def_class_universe-thm_universal_class_is_class_universe)
        self.assertIn("ClassListDunaev", content)
        self.assertIn("FamilyValueAtArg", content)
        self.assertIn("RelationalImage", content)
        self.assertIn("EvaluatedImage", content)
        self.assertIn("IndexedUnion", content)
        self.assertIn("TheoryTau", content)
        self.assertIn("TheoryFau", content)
        self.assertIn("SemiSingleton", content)
        self.assertIn("SemiSingletonSubclass", content)
        self.assertIn("HasConcentratedValues", content)
        self.assertIn("FlatValues", content)
        self.assertIn("CanonicalFamily", content)
        self.assertIn("SemanticCompleteness", content)
        self.assertIn("NegationCompleteness", content)
        self.assertIn("FmIFV", content)
        self.assertIn("CtxIFV", content)
        self.assertIn("eval_semi_singleton", content)
        self.assertIn("eval_semi_singleton_subclass", content)
        self.assertIn("axiom_def_semi_singleton", content)
        self.assertIn("prove_def_semi_singleton", content)
        self.assertIn("axiom_def_semi_singleton_subclass", content)
        self.assertIn("prove_def_semi_singleton_subclass", content)
        self.assertIn("encode_class_list_dunaev", content)
        self.assertIn("decode_class_list_dunaev", content)
        self.assertIn("eval_class_lists_dunaev", content)
        self.assertIn("axiom_class_list_dunaev_transport", content)
        self.assertIn("prove_class_list_dunaev_transport", content)
        self.assertIn("eval_family_value_at_arg", content)
        self.assertIn("eval_relational_image", content)
        self.assertIn("eval_evaluated_image", content)
        self.assertIn("eval_canonical_family", content)
        self.assertIn("axiom_def_family_canonical", content)
        self.assertIn("prove_def_family_canonical", content)
        self.assertIn("axiom_value_at_arg_vs_relational_image", content)
        self.assertIn("prove_value_at_arg_vs_relational_image", content)
        self.assertIn("eval_semantic_vs_negation_completeness", content)
        self.assertIn("axiom_semantic_completeness_of_fau", content)
        self.assertIn("prove_semantic_completeness_of_fau", content)
        self.assertIn("axiom_semantic_vs_negation_completeness", content)
        self.assertIn("prove_semantic_vs_negation_completeness", content)
        self.assertIn("eval_fm_ifv", content)
        self.assertIn("eval_ctx_ifv", content)
        self.assertIn("eval_ctx_ifv_quantifier_hygiene", content)
        self.assertIn("axiom_ctx_ifv_quantifier_hygiene", content)
        self.assertIn("prove_ctx_ifv_quantifier_hygiene", content)
        self.assertIn("eval_tight_universe_indexed_union_closure", content)
        self.assertIn("axiom_tight_universe_indexed_union_closure", content)
        self.assertIn("prove_tight_universe_indexed_union_closure", content)
        self.assertIn("axiom_universal_class_is_universe", content)
        self.assertIn("prove_universal_class_is_universe", content)

        # Ticket 64: Complete Boolean Algebras & Boolean-Valued Models V^(B) vs V^P
        self.assertIn("CompleteBooleanAlgebra", content)
        self.assertIn("RegularOpenCompletion", content)
        self.assertIn("BValModel", content)
        self.assertIn("BValTruth", content)
        self.assertIn("IsCompleteBooleanAlgebra", content)
        self.assertIn("BValZFCValid", content)
        self.assertIn("ROEmbeddingPreservesIncompat", content)
        self.assertIn("BValDunaevEquiv", content)
        self.assertIn("eval_is_complete_boolean_algebra", content)
        self.assertIn("eval_regular_open_completion", content)
        self.assertIn("eval_bval_membership", content)
        self.assertIn("eval_bval_equality", content)
        self.assertIn("eval_bval_zfc_axioms_valid", content)
        self.assertIn("axiom_ro_embedding_preserves_incompatibility", content)
        self.assertIn("prove_ro_embedding_preserves_incompatibility", content)
        self.assertIn("axiom_bval_extensionality_valid", content)
        self.assertIn("prove_bval_extensionality_valid", content)
        self.assertIn("axiom_bval_dunaev_pname_equivalence", content)
        self.assertIn("prove_bval_dunaev_pname_equivalence", content)

        # Ticket 65: Club Filter, Stationary Subclasses, Fodor's Lemma, and Veblen Hierarchy
        self.assertIn("NormalOrdinalFn", content)
        self.assertIn("VeblenPhi", content)
        self.assertIn("DiagonalIntersection", content)
        self.assertIn("IsNormalOrdinalFn", content)
        self.assertIn("IsVeblenFixedPoint", content)
        self.assertIn("IsClubIn", content)
        self.assertIn("FodorsPressingDown", content)
        self.assertIn("eval_is_normal_ordinal_function", content)
        self.assertIn("eval_veblen_fixed_point", content)
        self.assertIn("eval_is_club_in_regular", content)
        self.assertIn("eval_is_stationary_in_regular", content)
        self.assertIn("eval_diagonal_intersection_club", content)
        self.assertIn("eval_fodors_lemma_regressive_constant", content)
        self.assertIn("axiom_normal_function_has_fixed_points", content)
        self.assertIn("prove_normal_function_has_fixed_points", content)
        self.assertIn("axiom_club_diagonal_intersection_closed", content)
        self.assertIn("prove_club_diagonal_intersection_closed", content)
        self.assertIn("axiom_fodors_pressing_down_lemma", content)
        self.assertIn("prove_fodors_pressing_down_lemma", content)

        # Ticket 66: Gale-Stewart Games, Winning Strategies, and Martin's Borel Determinacy
        self.assertIn("DunaevGameTree", content)
        self.assertIn("GaleStewartGame", content)
        self.assertIn("BorelPayoff", content)
        self.assertIn("IsDunaevGameTree", content)
        self.assertIn("HasWinningStrategyP1", content)
        self.assertIn("HasWinningStrategyP2", content)
        self.assertIn("IsDeterminedGame", content)
        self.assertIn("IsBorelPayoff", content)
        self.assertIn("eval_is_dunaev_game_tree", content)
        self.assertIn("eval_is_winning_strategy_p1", content)
        self.assertIn("eval_is_winning_strategy_p2", content)
        self.assertIn("eval_strategy_exclusivity", content)
        self.assertIn("eval_gale_stewart_closed_determinacy", content)
        self.assertIn("eval_martin_borel_determinacy", content)
        self.assertIn("axiom_gale_stewart_strategy_exclusivity", content)
        self.assertIn("prove_gale_stewart_strategy_exclusivity", content)
        self.assertIn("axiom_gale_stewart_closed_determinacy", content)
        self.assertIn("prove_gale_stewart_closed_determinacy", content)
        self.assertIn("axiom_martin_borel_determinacy", content)
        self.assertIn("prove_martin_borel_determinacy", content)

        # Ticket 67: Schroedinger Semigroup Integral Kernels, Dyson-Phillips Series, and Lipschitz Regularity
        self.assertIn("HeatSemigroupKernel", content)
        self.assertIn("SchrodingerSemigroupKernel", content)
        self.assertIn("DysonPhillipsSeries", content)
        self.assertIn("IsIntegralKernelOperator", content)
        self.assertIn("DysonPhillipsConverges", content)
        self.assertIn("SchrodingerLipschitzRegular", content)
        self.assertIn("FeynmanKacPositivity", content)
        self.assertIn("eval_heat_semigroup_contraction", content)
        self.assertIn("eval_integral_kernel_criterion", content)
        self.assertIn("eval_dyson_phillips_series_bound", content)
        self.assertIn("eval_schrodinger_lipschitz_regularity", content)
        self.assertIn("axiom_integral_kernel_criterion", content)
        self.assertIn("prove_integral_kernel_criterion", content)
        self.assertIn("axiom_dyson_phillips_perturbation_converges", content)
        self.assertIn("prove_dyson_phillips_perturbation_converges", content)
        self.assertIn("axiom_schrodinger_kernel_lipschitz_regularity", content)
        self.assertIn("prove_schrodinger_kernel_lipschitz_regularity", content)

        # Ticket 68: Locally Small Categories, Conglomerate Presheaves, Yoneda Lemma, and Kan Extensions
        self.assertIn("LocallySmallCategory", content)
        self.assertIn("RepresentablePresheaf", content)
        self.assertIn("YonedaEmbedding", content)
        self.assertIn("LeftKanExtension", content)
        self.assertIn("RightKanExtension", content)
        self.assertIn("IsLocallySmallCategory", content)
        self.assertIn("YonedaBijection", content)
        self.assertIn("IsFullyFaithfulFunctor", content)
        self.assertIn("IsPointwiseKanExtension", content)
        self.assertIn("eval_is_locally_small_category", content)
        self.assertIn("eval_representable_presheaf", content)
        self.assertIn("eval_yoneda_lemma_bijection", content)
        self.assertIn("eval_yoneda_embedding_fully_faithful", content)
        self.assertIn("eval_pointwise_kan_extension", content)
        self.assertIn("axiom_yoneda_lemma_bijection", content)
        self.assertIn("prove_yoneda_lemma_bijection", content)
        self.assertIn("axiom_yoneda_embedding_fully_faithful", content)
        self.assertIn("prove_yoneda_embedding_fully_faithful", content)
        self.assertIn("axiom_pointwise_kan_extension_universal", content)
        self.assertIn("prove_pointwise_kan_extension_universal", content)

        # Ticket 69: Elementary Topoi, Subobject Classifiers, and Lawvere-Tierney Topologies
        self.assertIn("PullbackSquare", content)
        self.assertIn("SubobjectClassifier", content)
        self.assertIn("CharacteristicMorphism", content)
        self.assertIn("LawvereTierneyTopology", content)
        self.assertIn("SheafSubobjectClosure", content)
        self.assertIn("IsPullbackSquare", content)
        self.assertIn("IsSubobjectClassifier", content)
        self.assertIn("IsLawvereTierneyTopology", content)
        self.assertIn("IsJClosedSubobject", content)
        self.assertIn("eval_pullback_square", content)
        self.assertIn("eval_subobject_classifier", content)
        self.assertIn("eval_characteristic_morphism", content)
        self.assertIn("eval_lawvere_tierney_topology", content)
        self.assertIn("eval_j_closed_subobject", content)
        self.assertIn("axiom_subobject_classifier_uniqueness", content)
        self.assertIn("prove_subobject_classifier_uniqueness", content)
        self.assertIn("axiom_lawvere_tierney_closure_idempotent", content)
        self.assertIn("prove_lawvere_tierney_closure_idempotent", content)
        self.assertIn("axiom_lawvere_tierney_meet_preservation", content)
        self.assertIn("prove_lawvere_tierney_meet_preservation", content)

        # Ticket 70: Monads, Eilenberg-Moore and Kleisli Categories, and Beck Monadicity
        self.assertIn("MonadTriad", content)
        self.assertIn("EilenbergMooreCategory", content)
        self.assertIn("KleisliCategory", content)
        self.assertIn("MonadicityComparisonFunctor", content)
        self.assertIn("ReflexiveSplitCoequalizer", content)
        self.assertIn("IsMonadTriad", content)
        self.assertIn("IsEilenbergMooreAlgebra", content)
        self.assertIn("IsKleisliMorphism", content)
        self.assertIn("IsSplitCoequalizer", content)
        self.assertIn("IsBeckMonadicFunctor", content)
        self.assertIn("eval_is_monad_triad", content)
        self.assertIn("eval_eilenberg_moore_algebra", content)
        self.assertIn("eval_kleisli_composition", content)
        self.assertIn("eval_is_split_coequalizer", content)
        self.assertIn("eval_beck_monadicity", content)
        self.assertIn("axiom_monad_unit_associativity_coherence", content)
        self.assertIn("prove_monad_unit_associativity_coherence", content)
        self.assertIn("axiom_kleisli_eilenberg_moore_adjunction_uniqueness", content)
        self.assertIn("prove_kleisli_eilenberg_moore_adjunction_uniqueness", content)
        self.assertIn("axiom_beck_monadicity_equivalence", content)
        self.assertIn("prove_beck_monadicity_equivalence", content)

        # Ticket 71: Cartesian Closed Categories, Exponentials, and Curry-Howard-Lambek Equivalence
        self.assertIn("ExponentialObject", content)
        self.assertIn("EvaluationMorphism", content)
        self.assertIn("CurriedMorphism", content)
        self.assertIn("UncurriedMorphism", content)
        self.assertIn("InternalLambdaTerm", content)
        self.assertIn("IsCartesianClosedCategory", content)
        self.assertIn("IsExponentialTranspose", content)
        self.assertIn("SatisfiesBetaEtaLambekEquivalence", content)
        self.assertIn("IsInternalSimplyTypedModel", content)
        self.assertIn("eval_is_cartesian_closed_category", content)
        self.assertIn("eval_exponential_object", content)
        self.assertIn("eval_curry_bijection", content)
        self.assertIn("eval_beta_eta_lambek_equivalence", content)
        self.assertIn("eval_internal_simply_typed_model", content)
        self.assertIn("axiom_exponential_transpose_uniqueness", content)
        self.assertIn("prove_exponential_transpose_uniqueness", content)
        self.assertIn("axiom_curry_uncurry_bijection", content)
        self.assertIn("prove_curry_uncurry_bijection", content)
        self.assertIn("axiom_curry_howard_lambek_beta_eta_soundness", content)
        self.assertIn("prove_curry_howard_lambek_beta_eta_soundness", content)

        # Ticket 72: Grothendieck Fibrations, Cartesian Morphisms, Cleavages, and the Grothendieck Construction
        self.assertIn("GrothendieckCartesianLift", content)
        self.assertIn("FiberCategoryAtBase", content)
        self.assertIn("CleavageAssignment", content)
        self.assertIn("GrothendieckTotalCategory", content)
        self.assertIn("IndexedPseudofunctor", content)
        self.assertIn("IsCartesianMorphism", content)
        self.assertIn("IsGrothendieckFibration", content)
        self.assertIn("IsSplitFibration", content)
        self.assertIn("SatisfiesGrothendieckEquivalence", content)
        self.assertIn("eval_is_cartesian_morphism", content)
        self.assertIn("eval_is_grothendieck_fibration", content)
        self.assertIn("eval_grothendieck_total_category", content)
        self.assertIn("eval_is_split_fibration", content)
        self.assertIn("eval_grothendieck_equivalence", content)
        self.assertIn("axiom_cartesian_lift_unique_up_to_vertical_iso", content)
        self.assertIn("prove_cartesian_lift_unique_up_to_vertical_iso", content)
        self.assertIn("axiom_grothendieck_construction_is_fibration", content)
        self.assertIn("prove_grothendieck_construction_is_fibration", content)
        self.assertIn("axiom_split_fibration_indexed_functor_bijection", content)
        self.assertIn("prove_split_fibration_indexed_functor_bijection", content)

    def test_ticket_gl073_abelian_categories_exact_sequences_and_snake_lemma(self):
        """Ticket 73: verify Abelian Categories, Coimage-Image Isomorphism, Exact Sequences, and Snake Lemma in SML."""
        content = MKTD_ML.read_text(encoding="utf-8")
        for sym in (
            "CategoricalKernel",
            "CategoricalCokernel",
            "CoimageObject",
            "ImageObject",
            "SnakeConnectingMorphism",
            "IsAbelianCategory",
            "SatisfiesCoimageImageIso",
            "IsShortExactSequence",
            "SatisfiesSnakeLemmaExactness",
            "eval_is_abelian_category",
            "eval_coimage_image_iso",
            "eval_is_short_exact_sequence",
            "eval_snake_connecting_morphism",
            "eval_snake_lemma_exactness",
            "axiom_abelian_coimage_image_canonical_iso",
            "prove_abelian_coimage_image_canonical_iso",
            "axiom_short_exact_split_biproduct_equivalence",
            "prove_short_exact_split_biproduct_equivalence",
            "axiom_snake_lemma_six_term_exact_sequence",
            "prove_snake_lemma_six_term_exact_sequence",
        ):
            self.assertIn(sym, content)

    def test_ticket_gl074_chain_complexes_resolutions_and_derived_functors_ext_tor(self):
        """Ticket 74: verify Chain Complexes, Resolutions, Derived Functors Ext/Tor, and Long Exact Sequences in SML."""
        content = MKTD_ML.read_text(encoding="utf-8")
        for sym in (
            "ChainComplex",
            "ProjectiveResolution",
            "InjectiveResolution",
            "RightDerivedExt",
            "LeftDerivedTor",
            "IsChainComplex",
            "IsChainHomotopyEquivalent",
            "IsProjectiveResolution",
            "SatisfiesLongExactCohomologySequence",
            "eval_is_chain_complex",
            "eval_chain_homotopy_equivalence",
            "eval_is_projective_resolution",
            "eval_derived_ext_tor",
            "eval_long_exact_cohomology_sequence",
            "axiom_chain_boundary_squared_zero",
            "prove_chain_boundary_squared_zero",
            "axiom_comparison_theorem_projective_resolutions",
            "prove_comparison_theorem_projective_resolutions",
            "axiom_ext_tor_long_exact_sequence_naturality",
            "prove_ext_tor_long_exact_sequence_naturality",
        ):
            self.assertIn(sym, content)

    def test_ticket_gl075_triangulated_categories_octahedral_and_derived_categories(self):
        """Ticket 75: verify Triangulated Categories, Distinguished Triangles, Octahedral Axiom, and Derived Categories in SML."""
        content = MKTD_ML.read_text(encoding="utf-8")
        for sym in (
            "SuspensionShiftFunctor",
            "DistinguishedTriangle",
            "MappingConeComplex",
            "QuasiIsomorphismRoof",
            "DerivedCategoryLocalization",
            "IsTriangulatedCategory",
            "IsDistinguishedTriangle",
            "SatisfiesOctahedralAxiom",
            "IsMultiplicativeSystemOfQuasiIsos",
            "IsDerivedCategoryUniversal",
            "eval_is_triangulated_category",
            "eval_distinguished_triangle_rotation",
            "eval_octahedral_axiom",
            "eval_quasi_iso_roof_calculus",
            "eval_derived_category_localization",
            "axiom_distinguished_triangle_rotation_invariance",
            "prove_distinguished_triangle_rotation_invariance",
            "axiom_octahedral_mapping_cone_coherence",
            "prove_octahedral_mapping_cone_coherence",
            "axiom_gabriel_zisman_derived_localization_universal",
            "prove_gabriel_zisman_derived_localization_universal",
        ):
            self.assertIn(sym, content)

    def test_ticket_gl076_quillen_model_categories_lifting_and_homotopy_category(self):
        """Ticket 76: verify Quillen Model Categories, Lifting, and Homotopy Category in SML."""
        content = MKTD_ML.read_text(encoding="utf-8")
        for sym in (
            "QuillenModelStructure",
            "WeakFactorizationTriple",
            "DiagonalLiftingWitness",
            "CylinderObjectFactorization",
            "QuillenHomotopyCategory",
            "IsQuillenModelCategory",
            "HasLeftRightLiftingProperty",
            "SatisfiesTwoOutOfThreeWeakEq",
            "IsQuillenAdjunctionPair",
            "eval_is_quillen_model_category",
            "eval_left_right_lifting_property",
            "eval_two_out_of_three_weak_eq",
            "eval_quillen_homotopy_category",
            "eval_is_quillen_adjunction",
            "axiom_quillen_retract_lifting_closure",
            "prove_quillen_retract_lifting_closure",
            "axiom_whitehead_theorem_bifibrant_objects",
            "prove_whitehead_theorem_bifibrant_objects",
            "axiom_total_derived_quillen_adjunction_equivalence",
            "prove_total_derived_quillen_adjunction_equivalence",
        ):
            self.assertIn(sym, content)

    def test_ticket_gl077_simplicial_sets_kan_complexes_and_quasi_categories(self):
        """Ticket 77: verify Simplicial Sets, Kan Complexes, Quasi-Categories, and Homotopy Coherent Nerve in SML."""
        content = MKTD_ML.read_text(encoding="utf-8")
        for sym in (
            "SimplicialSet",
            "StandardSimplexDelta",
            "SimplicialHornLambda",
            "GeometricRealization",
            "HomotopyCoherentNerve",
            "SatisfiesSimplicialIdentities",
            "IsKanComplex",
            "IsQuasiCategoryInnerHorn",
            "IsKanFibrationMap",
            "eval_simplicial_identities",
            "eval_is_kan_complex",
            "eval_is_quasi_category_inner_horn",
            "eval_is_kan_fibration",
            "eval_homotopy_coherent_nerve",
            "axiom_simplicial_face_degeneracy_commutation",
            "prove_simplicial_face_degeneracy_commutation",
            "axiom_kan_complex_is_quasi_category",
            "prove_kan_complex_is_quasi_category",
            "axiom_categorical_nerve_inner_horn_unique_filler",
            "prove_categorical_nerve_inner_horn_unique_filler",
        ):
            self.assertIn(sym, content)

    def test_ticket_gl078_grothendieck_sites_sieves_sheaf_gluing_and_sheafification(self):
        """Ticket 78: verify Grothendieck Sites, Covering Sieves, Sheaf Gluing, and Sheafification in SML."""
        content = MKTD_ML.read_text(encoding="utf-8")
        for sym in (
            "CoveringSieve",
            "GrothendieckSite",
            "MatchingFamilyOnSieve",
            "UniqueAmalgamationWitness",
            "PlusSheafificationFunctor",
            "IsCoveringSieve",
            "IsGrothendieckTopology",
            "IsSheafOnSite",
            "SatisfiesSheafificationLeftAdjointUniversal",
            "eval_is_covering_sieve",
            "eval_is_grothendieck_topology",
            "eval_is_sheaf_on_site",
            "eval_plus_sheafification",
            "eval_sheafification_universal",
            "axiom_grothendieck_sieve_pullback_stability",
            "prove_grothendieck_sieve_pullback_stability",
            "axiom_sheaf_unique_amalgamation_gluing",
            "prove_sheaf_unique_amalgamation_gluing",
            "axiom_plus_plus_sheafification_exact_left_adjoint",
            "prove_plus_plus_sheafification_exact_left_adjoint",
        ):
            self.assertIn(sym, content)

    def test_ticket_gl079_spectral_sequences_filtered_complexes_and_grothendieck_convergence(self):
        """Ticket 79: verify Spectral Sequences, Filtered Complexes, Exact Couples, and Grothendieck Convergence in SML."""
        content = MKTD_ML.read_text(encoding="utf-8")
        for sym in (
            "SpectralSequencePage",
            "FilteredComplex",
            "ExactCoupleTriangle",
            "AbutmentFiltrationGraded",
            "GrothendieckCompositeSpectralSequence",
            "IsSpectralSequenceDifferential",
            "SatisfiesSpectralPageCohomologyIso",
            "ConvergesToFilteredAbutment",
            "SatisfiesGrothendieckSpectralConvergence",
            "eval_is_spectral_sequence_differential",
            "eval_spectral_page_cohomology_iso",
            "eval_converges_to_filtered_abutment",
            "eval_exact_couple_derived",
            "eval_grothendieck_spectral_convergence",
            "axiom_spectral_differential_squared_zero",
            "prove_spectral_differential_squared_zero",
            "axiom_filtered_complex_spectral_convergence",
            "prove_filtered_complex_spectral_convergence",
            "axiom_grothendieck_composite_functor_e2_abutment",
            "prove_grothendieck_composite_functor_e2_abutment",
        ):
            self.assertIn(sym, content)

    def test_ticket_gl080_symmetric_monoidal_closed_categories_enriched_yoneda_and_day_convolution(self):
        """Ticket 80: verify Symmetric Monoidal Closed Categories, Mac Lane Coherence, Enriched Yoneda, and Day Convolution in SML."""
        content = MKTD_ML.read_text(encoding="utf-8")
        for sym in (
            "SymmetricMonoidalStructure",
            "InternalHomObject",
            "EnrichedCategory",
            "EnrichedRepresentableHom",
            "DayConvolutionProduct",
            "SatisfiesMacLaneCoherence",
            "IsSymmetricMonoidalClosed",
            "IsEnrichedCategory",
            "SatisfiesEnrichedYonedaIso",
            "IsDayConvolutionMonoidal",
            "eval_mac_lane_coherence",
            "eval_is_symmetric_monoidal_closed",
            "eval_is_enriched_category",
            "eval_enriched_yoneda_iso",
            "eval_day_convolution_monoidal",
            "axiom_mac_lane_pentagon_triangle_coherence",
            "prove_mac_lane_pentagon_triangle_coherence",
            "axiom_tensor_internal_hom_adjunction_iso",
            "prove_tensor_internal_hom_adjunction_iso",
            "axiom_day_convolution_promonoidal_yoneda",
            "prove_day_convolution_promonoidal_yoneda",
        ):
            self.assertIn(sym, content)

    def test_ticket_gl081_ends_coends_fubini_and_weighted_limits(self):
        """Ticket 81: verify Ends and Coends, Dinatural Wedges, Fubini Theorem, and Weighted Limits/Colimits in SML."""
        content = MKTD_ML.read_text(encoding="utf-8")
        for sym in (
            "CategoricalEnd",
            "CategoricalCoend",
            "ExtranaturalWedge",
            "WeightedLimitObject",
            "WeightedColimitObject",
            "IsExtranaturalWedge",
            "IsUniversalEndCowedge",
            "SatisfiesEndCoendFubiniIso",
            "IsWeightedLimitEndRepresentation",
            "eval_is_extranatural_wedge",
            "eval_universal_end_cowedge",
            "eval_end_coend_fubini_iso",
            "eval_weighted_limit_end_rep",
            "eval_profunctor_coend_composition",
            "axiom_natural_transformations_as_end",
            "prove_natural_transformations_as_end",
            "axiom_end_coend_fubini_interchange_iso",
            "prove_end_coend_fubini_interchange_iso",
            "axiom_weighted_limit_enriched_end_isomorphism",
            "prove_weighted_limit_enriched_end_isomorphism",
        ):
            self.assertIn(sym, content)

    def test_ticket_gl082_bicategories_interchange_law_and_benabou_coherence(self):
        """Ticket 82: verify Bicategories, 2-Cell Interchange, Eckmann-Hilton, and Benabou Coherence in SML."""
        content = MKTD_ML.read_text(encoding="utf-8")
        for sym in (
            "BicategoryStructure",
            "TwoCellGlobe",
            "VerticalComposition2Cell",
            "HorizontalComposition2Cell",
            "InternalBicategoryAdjunction",
            "IsBicategory",
            "SatisfiesTwoCellInterchangeLaw",
            "IsInternalAdjunctionTriangle",
            "SatisfiesBenabouStrictification",
            "eval_is_bicategory",
            "eval_two_cell_interchange_law",
            "eval_internal_adjunction_triangle",
            "eval_benabou_strictification",
            "eval_eckmann_hilton_commutativity",
            "axiom_two_cell_middle_four_interchange",
            "prove_two_cell_middle_four_interchange",
            "axiom_eckmann_hilton_braided_endomorphism_commutativity",
            "prove_eckmann_hilton_braided_endomorphism_commutativity",
            "axiom_benabou_bicategory_strictification_biequivalence",
            "prove_benabou_bicategory_strictification_biequivalence",
        ):
            self.assertIn(sym, content)

    def test_universe_equals_v_kappa_and_kleene_star_in_sml(self):
        """Verify U = V_{U \\cap On} and Dunaev Kleene star disjointness in SML."""
        content = MKTD_ML.read_text(encoding="utf-8")
        for sym in (
            "eval_dunaev_kleene_star_disjointness",
            "eval_universe_equals_v_kappa",
            "axiom_universe_equals_v_inter_on",
            "prove_universe_equals_v_inter_on",
        ):
            self.assertIn(sym, content)

    def test_strict_cakeml_polyml_ascii_purity(self):
        """User Directive #16: Zero raw non-ASCII bytes in SML code for CakeML/PolyML portability."""
        raw_bytes = MKTD_ML.read_bytes()
        non_ascii = [b for b in raw_bytes if b >= 128]
        self.assertEqual(
            len(non_ascii),
            0,
            f"Found {len(non_ascii)} non-ASCII bytes in {MKTD_ML}, violating CakeML/PolyML portability",
        )

    @unittest.skipUnless(POLY, "Poly/ML required for testing SML foundations")
    def test_poly_ml_compiles_and_passes_self_tests(self):
        result = subprocess.run(
            [POLY, "-q", "--use", str(MKTD_ML)],
            cwd=ROOT,
            input="",
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(
            result.returncode,
            0,
            f"Poly/ML execution failed:\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}",
        )

    def test_kernelstmt_references_exist_in_theory_db_and_generated_latex(self):
        """Check displayed and explicitly omitted kernel statements against the export."""
        import json
        import re

        db_path = ROOT.parent / "obeliskproofassistant.github.io" / "generated" / "theory_db.json"
        self.assertTrue(db_path.is_file(), f"Missing {db_path}")
        db = json.loads(db_path.read_text(encoding="utf-8"))
        entries_by_id = {e["name"]: e for e in db.get("entries", [])}

        displayed = re.compile(r"\\kernelstmt\{([A-Za-z0-9_]+)\}")
        omitted = re.compile(r"^\s*%\s*no-kernelstmt:\s*([A-Za-z0-9_]+)", re.MULTILINE)
        found_ids = []
        for tex_file in sorted(ROOT.glob("*.tex")):
            if tex_file.name == "000_preamble.tex":
                continue
            text = tex_file.read_text(encoding="utf-8")
            for pattern in (displayed, omitted):
                found_ids.extend((tex_file.name, m.group(1)) for m in pattern.finditer(text))

        self.assertGreaterEqual(len(found_ids), 3, "Expected at least 3 \\kernelstmt{...} invocations in foundations")
        for tex_name, entry_id in found_ids:
            self.assertTrue(entry_id in entries_by_id, f"{entry_id} in {tex_name} not found in theory_db.json")
            entry = entries_by_id[entry_id]
            # The book also cites rules, axioms and metatheorems with their own proof statuses.
            if entry.get("kind") == "Theorem":
                for field in ("status", "verification"):
                    self.assertEqual(entry[field], "Verified", f"{entry_id} has {field} {entry[field]}")
            self.assertNotIn("No Kernel Proof Linked", entry.get("verification", ""), f"Entry {entry_id}: {entry.get('verification')}")
            ltx_file = ROOT / "generated" / "latex" / f"{entry_id}.tex"
            self.assertTrue(ltx_file.is_file(), f"Missing generated LaTeX statement file {ltx_file}")
            ltx_text = ltx_file.read_text(encoding="utf-8")
            self.assertIn(f"% Entry: {entry_id} ", ltx_text)
            self.assertIn(f"% Kind: {entry['kind']} | Verification: {entry['verification']}", ltx_text)
            plain = re.search(r"^\\ensuremath\{(.*)\}%$", ltx_text, re.MULTILINE)
            self.assertIsNotNone(plain, f"Missing formula in {ltx_file}")
            # The book owns the plain TeX. Compare it to the linked rendering
            # of the same AST in theory_db.json, ignoring link markup and spacing.
            linked = entry["formula_latex_linked"]
            link = re.compile(r"\\(?:href|cssId)\{[^{}]*\}\{")
            while match := link.search(linked):
                depth = 1
                end = match.end()
                while depth and end < len(linked):
                    if linked[end - 1] != "\\":
                        depth += (linked[end] == "{") - (linked[end] == "}")
                    end += 1
                self.assertEqual(depth, 0, f"Unbalanced link in {entry_id}")
                linked = linked[:match.start()] + linked[match.end():end - 1] + linked[end:]
            def tokens(tex):
                return re.sub(r"[\s~]+", "", tex.replace("≤1", r"_{\leq 1}"))
            self.assertEqual(tokens(plain.group(1)), tokens(linked), entry_id)
            self.assertNotIn("\\href{", ltx_text)


if __name__ == "__main__":
    unittest.main()
