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
| `155_ordinal_cardinal_arithmetic.tex` | 2026-12-30, agent `book-text`, `e335665`; read completely | none (the entries on cofinality are shown since 2026-12-31) |
| `130_classes_as_types.tex` | 2026-12-30, agent `book-text`, `e3097f3`; read completely | "Small" and "tiny" type are used in two ways (the subsection on lists of values of a small type, and the subsection on further models of $\Pi$--types); the "axioms" on concatenation of class lists give only its type; the subsection on ordered pairs only refers to `070_ordered_pair.tex` |
| `131_class_polynomial_trees.tex` | 2026-12-30, agent `book-text`, `e3097f3`; read completely | none |
| `132_type_theories.tex` | 2026-12-30, agent `book-text`, `e3097f3`; read completely, compared with the rule and model articles of the prover | The article *Models of MKTD2* states its soundness as a list of obligations, not as a proof (since 2026-12-31 it has a proof on paper; hypothesis (E) stays open) |
| `160_some_order_theory.tex` | 2026-12-30, agent `book-text`, `e335665`; read completely | none |
| `180_many-valued.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | none |
| `225_numbers.tex` | not yet; written by Claude on 2027-01-02 | none |
| `230_analysis.tex` | 2026-12-30, agent `book-text`, `931423b`; read completely | Amann and Escher, *Analysis I--III*, is named as background but is not in `references.bib` |
| `250_topology.tex` | 2026-12-30, agent `book-text`, `4247ad8`; read completely | Section 1.6 of May and Pishevar was not reachable, so not checked; "hereditary" and "weakly hereditary" are undefined, as the text says |
| `260_linear_algebra.tex` | 2026-12-30, agent `book-text`, `931423b`; read completely | none |
| `270_measure_theory.tex` | 2026-12-30, agent `book-text`, `4247ad8`; read completely | The joint completeness proof and the subsection on outer measures and Lebesgue measure are of 2027-01-02 and not yet reviewed |
| `280_functional_analysis.tex` | 2026-12-30, agent `book-text`, `6752d98`; read completely | The two linked lecture notes (Driver, Theorem 11.31, and the Rutgers notes on Dunford--Pettis) were not reachable, so not checked, and are not in `references.bib` |
| `290_probability_theory.tex` | 2026-12-30, agent `book-text`, `6752d98`; read completely | none |
| `300_category_theory.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | If $\Set$ is the category of all sets and $C$ is large, $[C^{op},\Set]$ is not a class of the core; the text assumes a larger framework and does not write the statements out for this case |
| `310_differential_geometry.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | none |
| `198_debruijn_substitution.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | none |
| `199_languages.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | The linked lecture notes (Carnegie Mellon, lecture 21) were not reachable, so not checked, and are not in `references.bib` |
| `200_uniqueness.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | none |
| `210_partial_functions_semantics.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | The paper of Farmer and Guttman was not reachable, so the numbers PFOL7, PFOL8, PFOL10, PFOL11 and the section numbers were not checked against it; it is cited in a footnote and not in `references.bib` |
| `110_family_evaluation.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | The branch "exception \_ else undef" in the first definition (value) is not explained; in the outdated family constructor the remark that "term $s$ can contain $x$ as a free variable" contradicts that $s$ is a variable different from $x$; `lem_family_ext` and `def_pure_graph` have no statement file in `generated/latex/`, so the text only names them |
| `020_descriptors.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | none beyond the design questions that the text itself calls open |
| `030_alternative_semantics.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | none beyond the operation `setify`, which the text itself says is not defined |
| `040_old_variant_of_iota_defs.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | The notation $F(x)$ has three local meanings in the first subsection, as the text announces |
| `050_prooftrees.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | The printed listing `presentation.ML` was not compared with the prover |
| `330_restricted_quantifiers.tex` | 2026-12-30, agent `book-text`, `bc5e907`; read completely | none |

## Second reading of the main line, 2026-12-31

Claude read the statements and proofs of the main line again, from beginning to end (the files `010` to `160` of the table
above, and `180`), at the state of commit `262a66c`. Claude also works on the text of this book, so this reading is not the
"second reader" of goal 2 and does not replace the outside reader of goal 3. The prose between the statements was read only
where a proof depends on it.

- **Changed:** the paragraph on the size axiom in `060_axioms.tex`, which now says that both directions of the axiom are
  used. No proof had to be repaired or labelled as a sketch.
- **No unfinished proof:** every printed theorem of the main line has a proof or an argument in the text. The passages of
  `010_logic.tex` marked "todo", and three proofs that end in dots, are in blocks that are not printed.
- **Statements of the prover:** 51 more entries of MKTD1A are shown with `\pedestalstmt` beside the theorem that they
  belong to, each with a sentence on the difference. A theorem of the main line without such a statement has no entry in
  MKTD1A, or the source says why it is left out (`% no-pedestalstmt: NAME -- reason`).
- **Open:** the points in the last column of the table above. Only the one on cofinality in
  `155_ordinal_cardinal_arithmetic.tex` is settled, because those entries are shown now.

## Repetitions removed, 2027-01-02

Claude wrote the following parts. Nobody else has read them yet.

- **Numbers:** `225_numbers.tex` constructs $\mathbb R$ and $\mathbb C$, proves their uniqueness and then introduces them by
  *admissible axioms*: axioms with exactly the statement that was proved for a model. The later sections use only
  these axioms and their consequences.
- **Intersections:** one theorem on closure rules in `250_topology.tex` replaces seven theorems "intersection of ...".
- **Normed spaces:** the definition, bounded linear maps and the criterion by absolutely convergent series are in
  `260_linear_algebra.tex`. One proof now gives the completeness of $L^1$, $L^2$ and $L^\infty$.
- **Recursion:** membership recursion on $\W$ in `120_induction_recursion.tex` is now a case of set-valued recursion on a founded
  class, and the closure $T_a$ is constructed in one lemma of `150_ordinals.tex` instead of in three proofs.
- **Lebesgue measure** is constructed in `270_measure_theory.tex`.
- **Uniform integrability:** one approximation lemma in `280_functional_analysis.tex` serves three proofs.

## Files split by topic, 2027-01-02

The text was moved without changes, except for headings, introductions and the sections on trees. The rows of the table above name
the files as they were; the reviews hold for the moved text too.

| Old file | Now |
|---|---|
| `010_logic.tex` | `010_logic.tex`, `012_object_language.tex`, `014_incompleteness.tex`, `016_completeness_of_F.tex`; unprinted drafts in `drafts/logic_drafts.tex` |
| `130_classes_as_types.tex` | `130_classes_as_types.tex`, `133_lists.tex`, `134_functions_as_classes.tex`, `135_sigma_pi.tex`, `136_polynomial_functors.tex`, `137_m_types.tex`, `138_w_types.tex` |
| `131_class_polynomial_trees.tex` | `131_class_polynomial_trees.tex`, `139_trees_in_MKTD1A.tex` |
| `150_ordinals.tex` | `150_ordinals.tex`, `151_cardinals.tex`, `152_recursion_principles.tex`, `153_order_types.tex`, `154_universes.tex` |
| `199_languages.tex` | `199_languages.tex`, `201_simply_typed_fragment.tex` |
| `250_topology.tex` | `250_topology.tex`, `251_compactness.tex` |
| `280_functional_analysis.tex` | `280_functional_analysis.tex`, `281_weak_compactness_L1.tex` |

In `136` to `138` the closure of a universe is now one lemma (`lem:tree_universe`) with a short proposition for each type. The M-types
come before the W-types, because the general model of W-types is a part of the M-type.
