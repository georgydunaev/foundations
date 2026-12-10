# Align late evaluation and framework summaries with the active kernels

**State:** implemented; GitLab #8172 (closed)
**Date:** 2026-12-03

The appended summary of entries `def_value_at_arg`–`def_family` in 110_family_evaluation.tex contradicted
their kernel definitions: evaluation is guarded union, `def_relational_image` collects evaluated
values, and Family is concentrated-set-values plus flat-proper-values, without
an added graph-purity condition. Replace duplicated formulas with generated
kernel statements; distinguish raw relational image and stronger canonical graph
conditions. Retain the chapter's explicitly local alternative semantics.

APPROACHES_INVENTORY.md also conflated MKTD2 Prop existentials with strong Sigma.
The final quantifier/reflection summaries in 010_logic.tex conflated MKTD1's
sequent/theory objects with MKTD2 typing. Correct those scopes and make the
admissible-model assumption explicit. Jech is excluded.

Acceptance: compare with newchecker/06_definitions.ML and exported formulas;
check manuscript references and existing organization tests. Compilation needs
pdflatex, which is not installed in this workspace.


Implementation: corrected the three documents, embedded the exact exported
kernel statements for entries `def_value_at_arg`, `def_relational_image` and `def_has_concentrated_values`–`def_family`, and added a concrete
two-value fibre counterexample distinguishing union evaluation and raw image.
Organization and LaTeX validation unit suites pass (20 tests). Full document
compilation remains unavailable without pdflatex; no PDF was published.

**Done when:** The active evaluation/framework summaries match generated statements and organization/reference checks pass.
