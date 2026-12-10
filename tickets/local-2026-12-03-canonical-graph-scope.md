# Audit the size scope of canonical graph intersections

**State:** resolved locally (definition, scope proof and checked bridges); GitLab #8170 (closed)
**Date:** 2026-12-03

Confirmed source issue: def_v_stage_graph_cert and def_rank_graph_cert use
CHInter(CpKappa(ClassBound ... (ClassFunc ... and laws ...))). A member of a
class comprehension is a set. This is not a quantification over all class
functions as claimed by the old manuscript; global hierarchy and rank graphs
are normally proper classes. The defining expressions alone do not prove their
laws or the intended graph identification. Separately VStageLaws quantifies
over ordinal classes, including On, while ordinary hierarchy recursion is
indexed by set ordinals. Audit existence, functionality, domains, empty
intersection behavior and total evaluation at proper-class arguments before
proposing any definition change. Acceptance: a sound construction or explicit
scope restrictions and proofs connecting it to the conditional theorem `thm_universe_eq_von_neumann_stage_inter_on`.
No kernel/API change was made in this manuscript batch.

## Implementation

The library now defines each graph by `{z | forall F, qualifies(F) -> z in F}`.
Only z is subject to comprehension's membership sethood restriction; F ranges
over arbitrary classes. The conservative definition certificates retain their
names and the index identifiers. Their extra-bound variable lists and all
KernelDef instantiations were updated together. No inference rule changed.
Producer text in symbol_pages.ML and the FACTBOOK/sidecar describe the new scope;
generated site files were not hand-edited or published.

The book's prop:canonical_hierarchy_graph_scope proves in ordinary MK:
existence of the intended witnesses, agreement of all witnesses at each set
argument, the proper-class On law instances, and the equality of each common
graph to the intended hierarchy/rank graph. It then connects those graphs to
all premises of the conditional characterization for wellorderable set universes.
It also proves why the old set-graph collections were empty.

New derived library lemmas `thm_v_stage_graph_sub_witness` and
`thm_set_rank_graph_sub_witness` express containment in any qualifying witness,
without Set(witness). They are registered in all_universe_v_kappa_theorems for
kernel checking. They do not assert witness existence or discharge the laws.
Those kernel formalization tasks remain explicitly in the hierarchy-premises
ticket; the mathematical scope/definition defect is repaired here.

Validation: `bash tools/verify_kernels.sh --full` passed in set_theory_prover
with both new bridge lemmas included. This checks all library proofs; it is
not a claim that the separate hierarchy-law existence obligations are proved.
The foundations suite ran 313 tests successfully (one skipped). Environment
nesting and referenced labels in all changed book sections were checked.
Real PDF compilation remains unavailable because pdflatex is absent.

**Done when:** The manuscript and checked definitions quantify over class witnesses and distinguish graph existence from conditional scope lemmas.
