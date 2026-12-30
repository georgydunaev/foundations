# Review record of the book

Which chapters somebody other than their author has read for the mathematics (goal 2 of `GOALS_DETAILED.txt`), in the order
of the book. The agent `.claude/agents/book-text.md` works through this list and keeps it. A review by an agent is recorded as
one; it does not replace the outside reader of goal 3.

The main line (`010` to `160` in this table) comes before the applications, and the alternatives come last.

| Chapter | Reviewed (date, reader, commit read) | Open |
|---|---|---|
| `010_logic.tex` | 2026-12-30, agent `book-text`, `e335665`; read completely | Undefined: the canonical model $\mathcal M_{\Wau}$ for $\Wau\ne\Fau$; two readings of "large types" in the note on sizes of types; the intended compatibility of $\sim$ with the encoding for $\Fau$ fails for injective codings; the axioms `axm_prop_*` and the rules of modus ponens and instantiation are not shown; the tree of theories at the end of the chapter (`MYTREECOPY.tex`) has no caption or explanation |
| `060_axioms.tex` | 2026-12-30, agent `book-text`, `eb6ff21`; read completely | For a variable $n\in\omega$ the text does not say what a sequence $A_1,\dots,A_n$ of classes is (definition of Dunaev $n$-tuples) |
| `070_ordered_pair.tex` | 2026-12-30, agent `book-text`, `eb6ff21`; read completely, the Coq excerpt not compiled | Morse's pair: no source, and its injectivity is not stated or proved |
| `100_class_theory.tex` | 2026-12-30, agent `book-text`, `c59b220`; read completely | The source of the relative consistency of set choice without global choice (Hamkins, MathOverflow 301017) was not reachable, so not checked |
| `140_setness.tex` | 2026-12-30, agent `book-text`, `c59b220`; read completely | none |
| `190_union_intersection.tex` | 2026-12-30, agent `book-text`, `c59b220`; read completely | none |
| `220_simpler_img_thms.tex` | 2026-12-30, agent `book-text`, `c59b220`; read completely | none |
| `150_ordinals.tex` | 2026-12-30, agent `book-text`, `e335665`; read completely | The citation of Takeuti and Zaring, Exercise 9.22, was not checked; the work is not in `references.bib` |
| `120_induction_recursion.tex` | 2026-12-30, agent `book-text`, `c59b220`; read completely | |
| `170_paradoxes.tex` | 2026-12-30, agent `book-text`, `c59b220`; read completely | |
| `080_azriel_levi_union_thm.tex` | 2026-12-30, agent `book-text`, `c59b220`; read completely | |
| `090_proving_limitation_of_size.tex` | 2026-12-30, agent `book-text`, `c59b220`; read completely | |
| `155_ordinal_cardinal_arithmetic.tex` | 2026-12-30, agent `book-text`, `e335665`; read completely | Six entries on cofinality have no statement file in `generated/latex/` yet, so the text only names them |
| `130_classes_as_types.tex` | 2026-12-30, agent `book-text`, `e3097f3`; read completely | "Small" and "tiny" type are used in two ways (the subsection on lists of values of a small type, and the subsection on further models of $\Pi$--types); the "axioms" on concatenation of class lists give only its type; the subsection on ordered pairs only refers to `070_ordered_pair.tex` |
| `131_class_polynomial_trees.tex` | 2026-12-30, agent `book-text`, `e3097f3`; read completely | none |
| `132_type_theories.tex` | 2026-12-30, agent `book-text`, `e3097f3`; read completely, compared with the rule and model articles of the prover | The article *Models of MKTD2* states its soundness as a list of obligations, not as a proof |
| `160_some_order_theory.tex` | 2026-12-30, agent `book-text`, `e335665`; read completely | none |
| `180_many-valued.tex` | not yet | |
| `230_analysis.tex` | 2026-12-30, agent `book-text`, `931423b`; read completely | Amann and Escher, *Analysis I--III*, is named as background but is not in `references.bib` |
| `250_topology.tex` | 2026-12-30, agent `book-text`, `4247ad8`; read completely | Section 1.6 of May and Pishevar was not reachable, so not checked; "hereditary" and "weakly hereditary" are undefined, as the text says |
| `260_linear_algebra.tex` | 2026-12-30, agent `book-text`, `931423b`; read completely | none |
| `270_measure_theory.tex` | 2026-12-30, agent `book-text`, `4247ad8`; read completely | Lebesgue measure on $\mathbb R$ is not constructed in the book, but examples in `280_functional_analysis.tex` and `290_probability_theory.tex` use it without a citation |
| `280_functional_analysis.tex` | 2026-12-30, agent `book-text`, `6752d98`; read completely | Lebesgue measure is used in examples and not constructed in the book; the two linked lecture notes (Driver, Theorem 11.31, and the Rutgers notes on Dunford--Pettis) were not reachable, so not checked, and are not in `references.bib` |
| `290_probability_theory.tex` | 2026-12-30, agent `book-text`, `6752d98`; read completely | Lebesgue measure in the examples is taken as given, without a citation |
| `300_category_theory.tex` | not yet | |
| `310_differential_geometry.tex` | not yet | |
| `198_debruijn_substitution.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | none |
| `199_languages.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | The linked lecture notes (Carnegie Mellon, lecture 21) were not reachable, so not checked, and are not in `references.bib` |
| `200_uniqueness.tex` | not yet | |
| `210_partial_functions_semantics.tex` | not yet | |
| `110_family_evaluation.tex` | not yet | |
| `020_descriptors.tex` | not yet | |
| `030_alternative_semantics.tex` | not yet | |
| `040_old_variant_of_iota_defs.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | The notation $F(x)$ has three local meanings in the first subsection, as the text announces |
| `050_prooftrees.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | The printed listing `presentation.ML` was not compared with the prover |
| `330_restricted_quantifiers.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | none |
