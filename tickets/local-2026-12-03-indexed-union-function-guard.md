# Restore the function and domain guards in indexed-union closure

**State:** resolved locally; not submitted to GitLab
**Date:** 2026-12-03

The displayed definition in 150_ordinals.tex quantified over arbitrary relations.
For a nonempty transitive pairing-closed set universe U, choose I={emptyset} and
the relation containing (emptyset,y)_D for every y in U. Its image is U. Since
union U=U (singleton closure gives the reverse inclusion to transitivity), the
old formula forces U in U. This is incompatible with Foundation.

The corrected definition matches the hypotheses in
set_theory_prover/program/types/universe_definitions.ML's
def_indexed_union_closed_cert: I in U, ClassFunc(F), I subset Dom(F), and
Image(F,I) subset U. The chapter now explains why functionality is essential.

Validation: compared the four conjuncts against the defining SML expression;
reviewed the counterexample using singleton closure and Foundation. No kernel
change is required. PDF validation is pending because no TeX compiler is on PATH.

Follow-up validation (2026-12-03): the existing four-conjunct fix was preserved
during the hierarchy rewrite. The repaired validator explicitly reports the
missing pdflatex executable (exit 127); no PDF was regenerated.

**Done when:** Indexed-union statements carry the required function/domain guards and the arbitrary-relation counterexample is excluded.
