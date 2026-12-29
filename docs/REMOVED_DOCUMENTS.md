# Removed documents and files

The archive snapshots were removed on 2026-12-07. Historical paths below identify files in earlier Git revisions.


Restore any of them with

    git -C /botworkspace/foundations log --diff-filter=D --format=%h -1 -- <path>
    git -C /botworkspace/foundations show <hash>^:<path>

| Date | Path | Why |
|---|---|---|
| 2026-11-24 | `AUDIT_REPORT.md`, `LATEX_AUDIT_REPORT.md`, `ARCHITECTURE_AND_THEOREMS.md`, `PROJECT_OVERVIEW.md`, `COMPETING_APPROACHES.md`, `TICKET.md` | agent-written reports and overviews from October-November 2026; superseded by `README.md`, `PROJECT.dev.md`, `APPROACHES_INVENTORY.md` |
| 2026-11-24 | `Term`, `test.txt` | empty files |
| 2026-11-24 | `presentation.ML.bak`, `run_tests.py.prev` | stray backups |
| 2026-11-24 | `UNFINISHED_SECTIONS_SOLUTIONS.md` | moved to `archive/` next to the archived `unfinished_sections_completions.tex` |
| 2026-11-24 | 13 orphan `.tex` files | moved to `archive/` (commit 5aefab9) |
| 2026-12-04 | 96 files of `tickets/` (old local tickets, `obelisk_*.md` comparison notes) | moved to `archive/tickets/` (#8120); `tickets/` keeps Astra's `local-2026-12-03-*.md` files |
| 2026-12-04 | `schrodinger_kernel_estimates/schrodinger_kernel_estimates.tex` | renamed to `schrodinger_notes.tex` (repository root), now the relaxed companion of the thesis with chapters 293-296; the overview paragraph removed from `summary_of_approaches.tex` in cd70c05 is in its section "A route through the chapters" |
| 2026-12-04 | `thesis_schrodinger.tex`, `schrodinger_notes.tex`, `293_heat_equation.tex` to `296_dynamical_schrodinger_kernels.tex`, `THESIS_RESEARCH_PLAN.md`, `SCHRODINGER_BECKUS_THESIS_BRIDGE.md`, `schrodinger_kernel_verifier.py`, `pictures/dynamical_potential_locality.{eps,pdf}`, `scripts/plot_dynamical_potential.py` | moved (operator) to the repository `thesis2027`, folder `schrodinger_manuscript/`, with copies of `000_preamble.tex`, `BEGIN.tex`, `END.tex`, `references.bib` |
| 2026-12-28 | `latex/`, `test_preamble.sh`, `tests/check_preamble.sh`, `tests/test_preamble.tex`, `tests/test_main.py`, `tests/test_example.py`, `tests/test_basic.py`, `tests/test_suite.py` | tests of nothing: they checked a preamble of their own, `1 + 1 == 2`, or ran other tests again. `tests/test_preamble.py` checks `000_preamble.tex` |
