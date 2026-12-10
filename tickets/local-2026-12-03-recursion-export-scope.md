# Reconcile recursion prose with conditional exports `thm_transfinite_approx_coherence`–`thm_von_neumann_hierarchy_by_transfinite_recursion`

**Local state:** prose audit complete; MKTD1 global existence and uniqueness proved. GitLab tracking issue #8178.
**Date:** 2026-12-03

The local generated report confirms extra hypotheses beyond the broad old
mechanical-verification claim in the adjacent subsection of 150_ordinals.tex:
`thm_transfinite_approx_coherence` and `thm_transfinite_recursion_uniqueness` require graph-agreement implications; `thm_transfinite_recursion_equation` assumes coherent
approximations at every set ordinal; `thm_von_neumann_hierarchy_by_transfinite_recursion` is a conditional step equation rather
than an unconditional global hierarchy existence theorem. The introductory
claim is now qualified and the argument identified as ordinary mathematics.
Audit the remaining helper references and formalize approximation existence,
coherence and global graph construction before claiming full kernel coverage.
Acceptance: exact exported premises visible for every cited helper, with
separate evidence for every discharged hypothesis. This is separate from
identifying the recursion graph with the intersection constant of `def_von_neumann_stage_graph`.

## Implemented audit and mathematical proof

The book now states every premise and conclusion of `thm_transfinite_approx_coherence`–`thm_von_neumann_hierarchy_by_transfinite_recursion`, using explicit
Agr, Eqn, Cover and approximation abbreviations matched to formula_unicode in
the local generated report. The mathematical proof no longer treats helper
names as evidence that assumptions were discharged. It supplies coherence,
set-ordinal approximation existence (including zero), coverage, pure global
graph construction and uniqueness. The distinction between pure function
graphs and arbitrary classes containing irrelevant elements is explicit.

Remaining acceptance work: construct kernel derivations of approximation
existence and Cover for the constructed graph.
The exported statements remain conditional. The paper proof and passing
kernel regression checks are not substitutes for those derivations; this
ticket is not closed.

Replacement is now available in entry `thm_set_image`. The zero approximation,
coherence and uniqueness are checked. The successor and limit constructions
and the union graph still need checked proofs.

## Implementation dependencies

- [pure-function-graphs](../../set_theory_prover/tickets/local-2026-12-03-pure-function-graphs.md)
- [set-image-replacement](../../set_theory_prover/tickets/local-2026-12-03-set-image-replacement.md)
- [recursion-existence](../../set_theory_prover/tickets/local-2026-12-03-recursion-existence.md)

**Done when:** The book explains the conditional exports and the separately tracked global existence theorem is supplied by a kernel derivation before the whole ticket closes.

Entries `thm_class_function_agreement` through `thm_recursion_graph_unique` now derive membership agreement from ClassFunc,
coherence from two approximation hypotheses and graph uniqueness from the
class-function, domain and recurrence hypotheses. Entries `thm_set_by_ordinal_injection_bounds` and `thm_set_image` supply the
ordinal bound and the set-image theorem. The limit construction must still
identify the family of earlier approximations to which it applies.

2026-12-07. MKTD1 entry `thm_successor_recursion_approximation` supplies successor extension. The chapter now distinguishes its marker-pair histories from the paper’s Kuratowski histories. Limit and global existence remain open under #8159.

2026-12-10. The source and export now include `thm_transfinite_recursion`. The induction and recursion chapter displays the theorem with `def_recursion_solution`; the ordinals chapter identifies the separate conditional hierarchy step.
