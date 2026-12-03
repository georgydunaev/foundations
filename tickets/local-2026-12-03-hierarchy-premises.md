# Discharge the hierarchy characterization premises

**State:** open local obligation; not submitted to GitLab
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
