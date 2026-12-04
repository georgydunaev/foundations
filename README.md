# Foundations of Mathematics

The book *Class-Theoretic Foundations of Mathematics & Applications* is the human-readable side
of the Obelisk proof assistant. It explains the class theory that Obelisk checks: Morse–Kelley
class theory with Tarski's axiom of universes (the core) and the project's extensions of it
(`set_theory_prover/docs/extensions.txt`), and shows how ordinary mathematics is built on that
core. The prover checks; the book explains. The published PDF is `foundations.pdf` on the
Obelisk website.

- What the book is for, and how to tell whether each goal is reached: `GOALS.txt`,
  `GOALS_DETAILED.txt`.
- Layout, commands and rules for working on the repository: `PROJECT.dev.md`.
- Definitions used by the Obelisk chapters: `set_theory_prover/FACTBOOK.md`.

## What is here

- **The book** `001_foundations.tex` with the chapters it includes (`0NN_*.tex` to `3NN_*.tex`)
  and `references.bib`. Only files reached from `001_foundations.tex` belong to the book. Its
  front guide `summary_of_approaches.tex` explains the different foundational approaches the
  book discusses and which of them is the main line; `APPROACHES_INVENTORY.md` lists the files of
  each approach. Each chapter states its own setting and labels its results (theorem with proof,
  cited result, sketch, open question).
- **Separate books**, drafted by an automated assistant and not reviewed or checked in Obelisk:
  `category_theory_topics/`, `set_theory_topics/`.
- **Schrödinger material**, not part of the book: the thesis `thesis_schrodinger.tex` (the formal
  document; plan and source review in `THESIS_RESEARCH_PLAN.md`; build steps in
  `TEXMAKER_BUILD.md`) and the relaxed notes `schrodinger_notes.tex` (explanations and detailed
  proofs). Both contain chapters 293 to 296.
- **Executable illustrations**, not proofs: the Python package `foundations/` and the SML files
  `examples/*.ML`. They compute finite examples; passing their tests does not establish any
  theorem. `presentation.ML` is a design note in SML comments (`PRESENTATION_ML_GUIDE.md`).
- **Older experiments** in other proof assistants (`Coq/`, `code/`). They are not part of the
  book or of Obelisk.
- **Unused drafts** in `archive/`; removed files are listed in `docs/REMOVED_DOCUMENTS.md`.

## Approaches

The main line of the book is approaches 1 and 2 of `APPROACHES_INVENTORY.md` (classical
class theory with total evaluation; predicates and formulas as types). Three further approaches
are kept with their own assumptions and are not imported into the main line:
- three-valued descriptors, `020_descriptors.tex` and `180_many-valued.tex` *(Preserved Alternative 3)*;
- Farmer's partial first-order logic, `210_partial_functions_semantics.tex` *(Preserved Alternative 4)*;
- conglomerate-valued semantics, `030_alternative_semantics.tex` **[OUTDATED] Preserved Alternative 5**.

## Which statements are machine-checked

Only statements proved in `set_theory_prover` by an Obelisk kernel are machine-checked. Their
status is in the generated reports named in `set_theory_prover/PROJECT.dev.md` (for example
`obeliskproofassistant.github.io/generated/theory_db.json`). Nothing in this repository is
checked merely by being written here.

## Building

```bash
python3 run_tests.py                     # Python tests
bash tests/check_preamble.sh             # LaTeX preamble checks
bash tests/test_latex_syntax.sh          # one-pass syntax check of 001_foundations.tex
```

The full build (pdflatex, biber, pdflatex) is described in `PROJECT.dev.md`.
