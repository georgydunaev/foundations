# Reconcile the hierarchy subsection with the actual conditional kernel theorems

**State:** resolved locally (bounded manuscript/validation repair); GitLab #8174 (closed)
**Date:** 2026-12-03
**Priority:** high

## Confirmed discrepancies

In 150_ordinals.tex, the subsection beginning “Grothendieck--Tarski Universes”:

1. The fourth VStageLaws clause asserts that every member of every V_kappa
   belongs to an earlier V_alpha. This is false at successors: emptyset belongs
   to V_1 but not V_0. The current SML definition instead has an ordinal
   zero/successor/limit disjunction, alongside value-based recursion equations.
2. The text defines VStageGraph using all relations. The current definition
   intersects class functions satisfying the stage laws. The rank laws also
   have two parameters R,V in SML, whereas the manuscript shows one.
3. The text calls the unqualified universe characterization mechanically
   verified. The exported `thm_universe_eq_von_neumann_stage_inter_on` statement and source then required stage laws, rank
   laws, unary-union closure, V(B) in U for B in U intersect On, and R(x) in U
   for x in U. Specializing the graph names does not discharge those premises.
4. The text allows arbitrary proper-class universes but calls U intersect On
   an ordinal. Under the ordinary set-ordinal reading, U=V gives On, which is
   not a set ordinal. Resolve the project's exact Ord convention before
   transporting the ordinary set theorem to that setting.

## Evidence and bounded follow-up

Compare def_v_stage_laws_cert, def_v_stage_graph_cert, def_rank_laws_cert, and
fm_concl_hyp in program/types/universe_definitions.ML with the local generated
theory_db.json entry `thm_universe_eq_von_neumann_stage_inter_on`. The generated
comment already lists the extra hypotheses. Correct the manuscript first;
do not remove those hypotheses from the kernel theorem to match the prose.

First ticket-sized step: rewrite the displayed stage/rank definitions from
the current defining expressions, and qualify the verification claim with
the exact exported premises. A separate mathematical task can discharge
the stage/rank closure premises for wellorderable set universes.

Acceptance: V_0,V_1,V_2 satisfy the displayed recursion; no continuity at
successors is asserted; all exported premises remain visible; set universes
and proper-class universes have explicit, separate scopes.

Primary background for the ordinary set-universe characterization:
N. H. Williams, *On Grothendieck universes* (1969), Theorems 1–2,
https://www.numdam.org/article/CM_1969__21_1_1_0.pdf

The missing function/domain guards in IndexedUnionClosed were fixed separately
in local-2026-12-03-indexed-union-function-guard.md.

## Completion evidence (2026-12-03)

The manuscript repair is complete. Definitions were compared directly with
`def_v_stage_laws_cert`, `def_v_stage_graph_cert`, `def_rank_laws_cert`, and
`def_rank_graph_cert`. In the December 3 version the six premises and both conclusions of `thm_universe_eq_von_neumann_stage_inter_on` match
`fm_concl_hyp` and the local generated report's `formula_unicode` (Verified).
The original ordinal concern (item 4) is resolved: `def_ordinal_class` is
transitivity plus transitivity of members, without sethood. Thus Ord(On) is
not a contradiction. Ordinary set-indexed stages and kernel values at ordinal
classes are now distinguished. V0, V1 and V2 were checked explicitly; the
false successor-continuity clause is removed. The existing function/domain
fix is preserved. Further work is tracked separately in the hierarchy-premises,
canonical-graph-scope, and recursion-export-scope tickets.

No generated files or PDFs were changed. Real TeX validation is unavailable
because pdflatex is not on PATH. No remote synchronization was attempted.

**Done when:** The hierarchy prose reproduces the actual conditional hypotheses and labels stronger unproved conclusions explicitly.
