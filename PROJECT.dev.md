# PROJECT.dev.md: foundations

Workspace rules: `/botworkspace/AGENTS.md`. Definitions used by the book's Obelisk chapters:
`/botworkspace/set_theory_prover/FACTBOOK.md`.

## Contents

- **The book** `001_foundations.tex`: preamble `000_preamble.tex`, chapters `0NN_*.tex` to
  `3NN_*.tex` included with `\input`, bibliography `references.bib`. Only files reachable from
  `001_foundations.tex` are part of the book. Unused drafts are in `archive/`.
- **Separate books** in subfolders, split from the main book on 2026-11-28. Each one is
  `<folder>/<folder>.tex` and reuses `000_preamble.tex`, `BEGIN.tex` and `END.tex` through
  `\def\mypath{../}`. They were drafted by an automated assistant and are not formalised in
  Obelisk: `category_theory_topics/` and `set_theory_topics/` (forcing, clubs, determinacy).
  Build one with `cd <folder> && pdflatex <folder>.tex`.
- **Schrödinger material**, two documents outside the book, both built in the repository root
  (pdflatex, biber, pdflatex, pdflatex):
  - `thesis_schrodinger.tex`: the thesis, the formal document (plan in `THESIS_RESEARCH_PLAN.md`);
  - `schrodinger_notes.tex`: relaxed notes with explanations, detailed proofs and overviews
    (formerly `schrodinger_kernel_estimates/schrodinger_kernel_estimates.tex`).
  Chapters 293 to 296 are input by both and by nothing else; they are not part of the book.
  When the thesis is condensed, the detailed version moves into the notes, so nothing is lost.
  Do not adapt this material to MKTD1/MKTD2 unless the operator asks and confirms; keep it
  readable without knowing MKTD or Obelisk (`GOALS.txt`).
- **Python package** `foundations/`: finite executable illustrations, not proofs (see its
  docstring). Tests are in `tests/`.
- **SML** `presentation.ML` and `examples/*.ML`.

## Commands

```bash
cd /botworkspace/foundations
python3 run_tests.py                                   # Python tests (about 10 s)
bash tests/check_preamble.sh                           # LaTeX preamble checks
# Build the book into a scratch directory (one pass about 1 min; run detached for the full build)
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
