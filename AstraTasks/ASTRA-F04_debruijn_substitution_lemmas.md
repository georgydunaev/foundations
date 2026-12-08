# ASTRA-F04: complete the de Bruijn substitution lemmas in `198_debruijn_substitution.tex`

Status: done (2026-12-08, Claude Opus 5.5 in Claude Code; commit: the one that adds these findings)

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


## Findings (2026-12-08, Claude Opus 5.5)

1. Existing results. Lemma `lem:debruijn_shift_scope` and theorem `thm:debruijn_replacement`
   are complete as paper proofs (induction on terms with the cutoff/depth generalised; the
   case k = d of the theorem uses the lemma with n, cutoff 0 and a = d). No gap found.
2. Added subsection "Commutation lemmas" with full proofs by induction on terms:
   - `lem:debruijn_shift_shift`: shift composition (c <= c' <= c + a) and commutation (c' <= c);
   - `lem:debruijn_shift_removal`: shift inside the local slots (c <= d), shift inside the outer
     context (d <= c, with the argument shifted by c - d), removal of an unused slot;
   - `lem:debruijn_substitution_lemma`: R_j(v, R_i(u, t)) = R_i(R_{j-i}(v, u), R_{j+1}(v, t)) for
     i <= j, the de Bruijn form of t[u/x][v/y] = t[v/y][u[v/y]/x].
   The chapter's substitution is binder removal R_d (the argument stays in the outer context
   and is shifted when inserted), so the lemmas are stated for R_d rather than for the
   context-preserving substitution of textbooks. A Python model of the definitions checked all six
   identities on 20,000 random terms each, with no counterexample (an illustration, not a proof).
3. Comparison with `set_theory_prover/program/dependent_eval.ML`:

   | Aspect | This chapter | dependent_eval.ML |
   |---|---|---|
   | Variables | de Bruijn indices, 0 = nearest binder | names (strings) |
   | Substitution | R_d(s, t): removes slot d, shifts s by d when inserted | `subst x replacement t`: t[x := replacement] |
   | Capture avoidance | by shifting (no names) | by renaming a binder y to `fresh y (FV(replacement) @ FV(body))` when y is free in the replacement and x occurs in the body |
   | Cutoff / direction | cutoff c protects the nearest c slots; shifts go up | none |
   | Alpha-equivalence | syntactic equality | `alphaEq` and `alphaEqEnv`, with an environment of corresponding bound names |
   | Binders | `Lam` only | Pi, Sigma, Lam, Let and others; a binder equal to x stops the substitution in its body |

   So the lemmas here do not apply to `dependent_eval.ML` directly; they apply to a de Bruijn
   implementation (for example `examples/debruijn.ML`). The renaming in `subst` picks a name
   that also differs from x (x is free in the body in that branch). No SML was changed.
