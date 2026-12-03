# Discharge the hierarchy characterization premises

**State:** mathematical proof complete; kernel premise discharge open; not submitted to GitLab
**Date:** 2026-12-03

The corrected 3.90 statement has VStageLaws(S), SetRankLaws(T,S), Universe(U),
unary-union closure, S(B) in U for B in U intersect On, and T(x) in U for x in U.
Source: fm_concl_hyp in set_theory_prover/program/types/universe_definitions.ML;
report: obeliskproofassistant.github.io/generated/theory_db.json, entry 3.90.
The manuscript gives the ordinary set-theoretic induction but the canonical
specialization does not discharge these premises. After resolving the separate
canonical-graph scope issue, prove the laws and closure premises for the intended
wellorderable set universes. Also formalize the diagonal indexed-union lemma:
universe_tight_indexed_union_closure only specializes Tight at the union and
does not prove its cardinal bound. Acceptance: exported derivations with all
remaining assumptions explicit, no weakening of the existing theorem.

## Implemented prerequisites

The canonical graph definition defect is fixed in the library. The book's
prop:canonical_hierarchy_graph_scope now proves the intended interpretation,
including the On argument and the ordinary rank construction, and connects it
to the complete mathematical closure proof for wellorderable set universes.
The tagged tree encoding closure proof is also complete separately.

Remaining acceptance work: kernel derivations of the stage/rank laws for the
corrected constants and the stage/rank membership premises, together with the
diagonal indexed-union theorem. The new class-witness containment lemmas do
not discharge these requirements. No unconditional export is claimed, and
this ticket remains open rather than being closed on prose evidence alone.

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
- [set-rank-construction](../../set_theory_prover/tickets/local-2026-12-03-set-rank-construction.md)
- [canonical-graph-realization](../../set_theory_prover/tickets/local-2026-12-03-canonical-graph-realization.md)
- [tight-indexed-unions](../../set_theory_prover/tickets/local-2026-12-03-tight-indexed-unions.md)
- [universe-premise-discharge](../../set_theory_prover/tickets/local-2026-12-03-universe-premise-discharge.md)

**Done when:** Kernel proofs discharge every explicitly listed stage/rank/universe premise using only the stated hypotheses, with a matching generated formula.
