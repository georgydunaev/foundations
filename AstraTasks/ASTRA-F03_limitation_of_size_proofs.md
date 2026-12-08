# ASTRA-F03: review the proofs in `090_proving_limitation_of_size.tex`

Status: done (2026-12-08, review by Claude Opus 5.5 in Claude Code; commit: the one that adds these findings)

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


## Findings (2026-12-08, Claude Opus 5.5)

Paper review of every proof in `090_proving_limitation_of_size.tex`. No proof is wrong; no
`ASTRA-CHECK` note was needed. Axioms used per result:

1. `lem:limitation_of_size_first_part` ((K in V) => |K| != |V|): the set-size assumption
   (K in V => |K| in On, which in ZF is equivalent to the axiom of choice for sets, as the chapter
   says), |V| = On (lemma "the universal class does not inject into an ordinal set": heredity,
   set-image, V proper) and On not in On. Complete.
2. `lem:limitation_of_size_second_part` (|K| != |V| => K in V): the definition of |K| with
   the convention that the intersection of the empty class is V, heredity, set-image. "Choose a"
   is existential elimination, not choice. Complete; it does not use the set-size assumption
   (now said in the text).
3. Proposition "The extra class-size assertion": V proper, heredity, set-image, class
   Schroeder-Bernstein (assumed, provable in MK). Complete.
4. Theorem "Least class closed under a monotone operation": MK comprehension (the defining
   formula quantifies over classes); members of Phi(C) are sets, so they qualify for C. Complete.
5. Theorem "Intersection of candidate universes" and its corollary: comprehension only;
   heredity for sethood when one U_i is a set. Complete.

Agreement with the kernel (step 3 of the task). The kernel's `axm_size_limitation` is
(X in V) <=> (|X| < |V|) with `def_card_less`: A < B iff not (B <= A). The chapter proves
(K in V) <=> (|K| != |V|). With heredity and set-image these agree: |K| is On or an ordinal set,
and On does not inject into an ordinal set. Added as a remark "Agreement with the kernel axiom"
after the second lemma. `CardLessOrderAx` (|A| < |B| iff A < B) is not used by the chapter;
`TarskiAx` is not used either (the universe results are closure properties, not existence).

Choice (step 4): none is used in the proofs; the set-size premise is itself a form of choice for
sets, and global choice of the core implies it.

Open remark, not a gap: the chapter's own `iaxiom` writes |K| < |V| with an ordinal `<`; the
kernel uses the injection order. The remark above shows they agree here.
