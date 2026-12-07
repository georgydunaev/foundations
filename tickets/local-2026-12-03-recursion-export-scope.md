# Reconcile recursion prose with conditional exports 3.95–3.98

**State:** prose/export audit complete; kernel existence formalization open; GitLab #8178 (open)
**Date:** 2026-12-03

The local generated report confirms extra hypotheses beyond the broad old
mechanical-verification claim in the adjacent subsection of 150_ordinals.tex:
3.95 and 3.97 require graph-agreement implications; 3.96 assumes coherent
approximations at every set ordinal; 3.98 is a conditional step equation rather
than an unconditional global hierarchy existence theorem. The introductory
claim is now qualified and the argument identified as ordinary mathematics.
Audit the remaining helper references and formalize approximation existence,
coherence and global graph construction before claiming full kernel coverage.
Acceptance: exact exported premises visible for every cited helper, with
separate evidence for every discharged hypothesis. This is separate from
identifying the recursion graph with the intersection constant of 3.82.

## Implemented audit and mathematical proof

The book now states every premise and conclusion of 3.95–3.98, using explicit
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

Replacement is now available in entry 3.127. The zero approximation,
coherence and uniqueness are checked. The successor and limit constructions
and the union graph still need checked proofs.

## Implementation dependencies

- [pure-function-graphs](../../set_theory_prover/tickets/local-2026-12-03-pure-function-graphs.md)
- [set-image-replacement](../../set_theory_prover/tickets/local-2026-12-03-set-image-replacement.md)
- [recursion-existence](../../set_theory_prover/tickets/local-2026-12-03-recursion-existence.md)

**Done when:** The book explains the conditional exports and the separately tracked global existence theorem is supplied by a kernel derivation before the whole ticket closes.

Entries 3.123 through 3.125 now derive membership agreement from ClassFunc,
coherence from two approximation hypotheses and graph uniqueness from the
class-function, domain and recurrence hypotheses. Entries 3.126 and 3.127 supply the
ordinal bound and the set-image theorem. The limit construction must still
identify the family of earlier approximations to which it applies.

2026-12-07. MKTD1 entry 3.140 supplies successor extension. The chapter now distinguishes its marker-pair histories from the paper’s Kuratowski histories. Limit and global existence remain open under #8159.
