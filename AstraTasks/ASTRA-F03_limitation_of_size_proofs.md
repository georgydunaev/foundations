# ASTRA-F03: review the proofs in `090_proving_limitation_of_size.tex`

Status: open

## Background

The chapter proves the two parts of the limitation of size statement
(`lem:limitation_of_size_first_part`, `lem:limitation_of_size_second_part`), discusses assigning
the default `On` to proper classes, and proves results on least closed classes and on the
intersection of candidate universes. These results are used by the union chapter (ASTRA-F01) and
match kernel axioms (`SizeLimAx`, `TarskiAx`, `CardLessOrderAx` in FACTBOOK §3).

Read: `090_proving_limitation_of_size.tex`, `060_axioms.tex`, `150_ordinals.tex` (only the
results it cites), `/botworkspace/set_theory_prover/FACTBOOK.md` §3.

## Task

1. For each lemma and theorem: check every step, list the axioms used, and mark unjustified
   steps with `% ASTRA-CHECK:` plus a short reason.
2. Fill the gaps you can. Where a statement is false as written, give a counterexample and the
   corrected statement, and list every place in the book that cites it (`grep` its label).
3. Check that the statements agree in meaning with the kernel axioms they correspond to
   (`SizeLimAx`, `CardLessOrderAx`, `TarskiAx`). Report differences; do not change the kernel.
4. Note any use of choice (global or local) and whether it is available at that point.

## Output

Edited `090_proving_limitation_of_size.tex` and a findings list at the end of this task file.
The book builds.

## Done when

Every proof in the chapter is either complete or carries an `ASTRA-CHECK` note explaining the
remaining gap.
