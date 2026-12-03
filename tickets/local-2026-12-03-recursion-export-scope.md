# Reconcile recursion prose with conditional exports 3.95–3.98

**State:** prose/export audit complete; kernel existence formalization open; not submitted to GitLab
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
existence, Cover and the graph-agreement premises for the constructed graphs.
The exported statements remain conditional. The paper proof and passing
kernel regression checks are not substitutes for those derivations; this
ticket is not closed.

Concrete dependency found during implementation: the library has no general
Replacement/image-of-a-set theorem yet. `program/types/entries.ML` explicitly
records this at ThmDependentProductLambda, and the header of
`program/types/type_former_models.ML` lists Replacement and size theorems as
unformalized. The ordinary proofs here use Replacement to collect the unique
approximations and rank bounds. The kernel work therefore needs that derived
library theorem as well as the induction and graph constructions; invoking
Replacement by name would not be a checked proof.

## Implementation dependencies

- [pure-function-graphs](../../set_theory_prover/tickets/local-2026-12-03-pure-function-graphs.md)
- [set-image-replacement](../../set_theory_prover/tickets/local-2026-12-03-set-image-replacement.md)
- [recursion-existence](../../set_theory_prover/tickets/local-2026-12-03-recursion-existence.md)

**Done when:** The book explains the conditional exports and the separately tracked global existence theorem is supplied by a kernel derivation before the whole ticket closes.
