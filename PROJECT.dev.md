# PROJECT.dev.md: foundations

Workspace rules: `/botworkspace/AGENTS.md`. Definitions used by the book's Obelisk chapters:
`/botworkspace/set_theory_prover/FACTBOOK.md`.

## Contents

- **The book** `001_foundations.tex`: preamble `000_preamble.tex`, chapters `0NN_*.tex` to
  `3NN_*.tex` included with `\input`, bibliography `references.bib`. Only files reachable from
  `001_foundations.tex` are part of the book.
- **Drafts** that the book does not print: `drafts/logic_drafts.tex`. No file inputs it.
- **One topic in one file.** A new topic gets a file and a section of its own. The order of the book is the order in
  `001_foundations.tex`, not the numbers of the files.
- **Separate books** in subfolders, split from the main book on 2026-11-28. Each one is
  `<folder>/<folder>.tex` and reuses `000_preamble.tex`, `BEGIN.tex` and `END.tex` through
  `\def\mypath{../}`. They were drafted by an automated assistant and are not formalised in
  Obelisk: `category_theory_topics/` and `set_theory_topics/` (forcing, clubs, determinacy).
  Build one with `cd <folder> && pdflatex <folder>.tex`.
- **Schrödinger material** (the thesis `thesis_schrodinger.tex`, the notes `schrodinger_notes.tex`,
  chapters 293 to 296, their plan, figure and scripts) moved on 2026-12-04 to the repository
  `thesis2027`, folder `schrodinger_manuscript/`. It is not part of this book; do not add it back.
- **Review of the chapters**: the agent `.claude/agents/book-text.md` works on the content, chapter by
  chapter; `docs/REVIEW_RECORD.md` says what has been read and what is open.
- **Python package** `foundations/`: finite executable illustrations, not proofs (see its
  docstring). Tests are in `tests/`.
- **SML** `presentation.ML` and `examples/*.ML`.

## Commands

```bash
cd /botworkspace/foundations
python3 run_tests.py                                   # Python tests
# Build the book into a scratch directory (run the full build detached)
pdflatex -interaction=nonstopmode -output-directory=<dir> 001_foundations.tex
(cd <dir> && BIBINPUTS=/botworkspace/foundations biber 001_foundations)
pdflatex -interaction=nonstopmode -output-directory=<dir> 001_foundations.tex
```

After a successful build, copy the PDF to `/botworkspace/obeliskproofassistant.github.io/foundations.pdf`
and commit that repository separately.

## Rules

- Statements of theorems that are machine-checked in `set_theory_prover` must match the kernel
  statement exactly: show them with `\pedestalstmt{NAME}`, which inputs the file of
  that name in the generated folder `generated/latex/`.
- Do not call a Python check a "formalization" or "verification".
- Removed files are listed in `docs/REMOVED_DOCUMENTS.md`.

Run `python3 check_core_library.py` from this repository to compare the
book's proposed MKTD1A core library with the sibling prover's certified
`theory_db.json` export. Exit 0 means every target passes, 1 means a target
is open, and 2 means the required evidence or configuration is unavailable.
The proposed inputs live in `docs/core_library_targets.json`. It pins each theorem by name, typed statement and permitted proof dependencies.
Review changes to the manifest alongside the formal statement. To discharge an open obligation, replace its prose with the exact
index identity, printed typed AST, judgements, side conditions and approved
dependencies once a proof exists. Keep the corresponding ticket reference.
This check consumes the exporter's proof classifications. Independent proof
replay and external mathematical review have separate acceptance criteria.
