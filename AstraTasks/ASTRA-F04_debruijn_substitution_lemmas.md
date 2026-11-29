# ASTRA-F04: complete the de Bruijn substitution lemmas in `198_debruijn_substitution.tex`

Status: open

## Background

The chapter has a lemma "Insertion of slots preserves scope and variable reference" and a
theorem "Scope and capture avoidance for binder removal". The standard companion lemmas
(shift/shift commutation, shift/substitution commutation, the substitution lemma) are what an
implementation actually needs; MKTD2 substitution (`program/dependent_eval.ML`) and the subject
reduction task (`set_theory_prover/AstraTasks/ASTRA-02`) depend on them.

Read: `198_debruijn_substitution.tex`, `001_foundations.tex` around the Standard ML sketch of
de Bruijn variables (line ~372), `/botworkspace/set_theory_prover/program/dependent_eval.ML`
(only the shift and substitution functions).

## Task

1. Check the existing lemma and theorem; fill any gaps in their proofs.
2. Add, with full proofs by induction on terms, the lemmas: shift composition, shift/substitution
   commutation, and the substitution lemma `t[u/i][v/j] = t[v'/j'][u'/i']` with the exact index
   adjustments.
3. Compare the chapter's definitions with the shift and substitution functions in
   `dependent_eval.ML`: same conventions (cutoff, direction, 0- or 1-based)? Report differences
   as a short table; do not change the SML.

## Output

Edited `198_debruijn_substitution.tex` with the new lemmas, and the comparison table at the end of
this task file. The book builds.

## Done when

The three lemmas have complete proofs and the comparison with the SML is written down.
