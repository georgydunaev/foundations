# ASTRA-F01: check and complete Levy's "union of a set is a set" argument

Status: open

## Background

`080_azriel_levi_union_thm.tex` proves `thm:unionisset` (if A is a set, ⋃A is a set). The
FACTBOOK (§3, `UnionSetAx`) says this follows from limitation of size, powerset, heredity and
pairing, so the axiom can later become a theorem. The chapter, however, uses a global choice
symbol (`def:globalchoice`, lemma "global choice chooses") and an ordinal enumeration of all
sets. In MK, global choice is itself a consequence of limitation of size; the chapter must show
that step or cite it precisely. The final proof is a short chain of displayed implications
without justification of each step.

Read: `080_azriel_levi_union_thm.tex` (all), `090_proving_limitation_of_size.tex`,
`060_axioms.tex`, `/botworkspace/set_theory_prover/FACTBOOK.md` §3.

## Task

1. For each lemma and theorem in the chapter, list the axioms and earlier results it uses.
   Make sure `UnionSetAx` (or anything that depends on it) is **not** used, directly or through
   an ordinal lemma. If it is, find a way around it or report the circularity.
2. Make the global choice step explicit: either prove "limitation of size implies a global well
   ordering" in the chapter, or cite a precise source (author, book, theorem number) and state
   what it assumes.
3. Fill each gap in the proof of `thm:unionisset`: justify every displayed implication
   (definition of `H` and `G`, why `H` is a class function, why `H[a] ⊆ On`, lemma
   `lem:techlem`).
4. Keep the theorem statement unchanged.

## Output

Edited `080_azriel_levi_union_thm.tex`, and a dependency table (result → axioms used) at the end
of this task file. The book builds.

## Done when

Every step has a justification, the dependency table shows no use of the union axiom, and the
book builds.
