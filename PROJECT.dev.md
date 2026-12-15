# PROJECT.dev.md: foundations

Workspace rules: `/botworkspace/AGENTS.md`. Definitions used by the book's Obelisk chapters:
`/botworkspace/set_theory_prover/FACTBOOK.md`.

## Contents

- **The book** `001_foundations.tex`: preamble `000_preamble.tex`, chapters `0NN_*.tex` to
  `3NN_*.tex` included with `\input`, bibliography `references.bib`. Only files reachable from
  `001_foundations.tex` are part of the book.
- **Separate books** in subfolders, split from the main book on 2026-11-28. Each one is
  `<folder>/<folder>.tex` and reuses `000_preamble.tex`, `BEGIN.tex` and `END.tex` through
  `\def\mypath{../}`. They were drafted by an automated assistant and are not formalised in
  Obelisk: `category_theory_topics/` and `set_theory_topics/` (forcing, clubs, determinacy).
  Build one with `cd <folder> && pdflatex <folder>.tex`.
- **Schrödinger material** (the thesis `thesis_schrodinger.tex`, the notes `schrodinger_notes.tex`,
  chapters 293 to 296, their plan, figure and scripts) moved on 2026-12-04 to the repository
  `thesis2027`, folder `schrodinger_manuscript/`. It is not part of this book; do not add it back.
- **Python package** `foundations/`: finite executable illustrations, not proofs (see its
  docstring). Tests are in `tests/`.
- **SML** `presentation.ML` and `examples/*.ML`.

## Commands

```bash
cd /botworkspace/foundations
python3 run_tests.py                                   # Python tests
bash tests/check_preamble.sh                           # LaTeX preamble checks
# Build the book into a scratch directory (run the full build detached)
pdflatex -interaction=nonstopmode -output-directory=<dir> 001_foundations.tex
(cd <dir> && BIBINPUTS=/botworkspace/foundations biber 001_foundations)
pdflatex -interaction=nonstopmode -output-directory=<dir> 001_foundations.tex
```

After a successful build, copy the PDF to `/botworkspace/obeliskproofassistant.github.io/foundations.pdf`
and commit that repository separately.

## Rules

- Statements of theorems that are machine-checked in `set_theory_prover` must match the kernel
  statement exactly (GitLab #8088 will generate them).
- Do not call a Python check a "formalization" or "verification".
- Removed files are listed in `docs/REMOVED_DOCUMENTS.md`.

Run `python3 check_core_library.py` from this repository to compare the
book's proposed MKTD1 core library with the sibling prover's certified
`theory_db.json` export. Exit 0 means every target passes, 1 means a target
is open, and 2 means the required evidence or configuration is unavailable.
The proposed inputs live in `docs/core_library_targets.json`. It pins each theorem by name, typed statement and permitted proof dependencies.
Review changes to the manifest alongside the formal statement. To discharge an open obligation, replace its prose with the exact
index identity, printed typed AST, judgements, side conditions and approved
dependencies once a proof exists. Keep the corresponding ticket reference.
This check consumes the exporter's proof classifications. Independent proof
replay and external mathematical review have separate acceptance criteria.

## Recursion result on 2026-12-10

The MKTD1 export contains `thm_transfinite_recursion`. For each class function with domain V, it gives a unique recursion solution. The definition `def_recursion_solution` specifies a class function with domain On satisfying the recursion law at every ordinal. The transfinite-recursion target now pins this statement and its dependency lists. The certified-release check still requires a matching kernel receipt and report.

The dependency lists record the biconditional introduction and elimination
rules used by each proof. The pair-projection proof also uses disjunction
elimination and the definitions of tagged classes, numerals and successor.
The omega proof unfolds successor. Two mathematical obligations remain.
The universal-class proof uses the cardinal-order extension to establish
tightness. The set-universe characterization still assumes stage and rank
laws and closure properties that must follow from its universe hypotheses.

## Recursion progress on 2026-12-07

MKTD1 entry `thm_successor_recursion_approximation` extends a set approximation on an ordinal to its successor.
The kernel checks the zero-to-one instance by applying it to entry `thm_empty_recursion_approximation`.
Entry `thm_limit_recursion_approximation` constructs an approximation on a nonzero set limit ordinal from
earlier witnesses. Entry `thm_ordinal_recursion_approximation` in prover commit `f9aa748` applies induction
on On to the class of stages carrying an approximation. Its omega instance
requires a total class function on V. Chapter 120 describes the encoding of
the generator's argument. The remaining obligation is to
[assemble the global class graph](tickets/local-2026-12-07-recursion-global-assembly.md)
and derive its domain and recursion law under #8159.
