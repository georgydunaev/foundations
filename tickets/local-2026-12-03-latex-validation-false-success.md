# Make the LaTeX validation script report compilation failures

**State:** resolved locally (bounded manuscript/validation repair); not submitted to GitLab
**Date:** 2026-12-03
**Priority:** medium

While checking the mathematical edits, inspection of tests/test_latex_syntax.sh
found that it reads the exit status of find after `-exec pdflatex ...` (and
latexmk). A failing executed compiler does not necessarily make find fail, so
the script can print “All LaTeX files have valid syntax” after compiler errors.
It also compiles chapter fragments as standalone documents and writes build
outputs throughout the source tree.

Follow-up: compile documented master documents into scratch directories, use
halt-on-error, propagate each compiler failure, and report missing compilers.
Test failure propagation using a stub compiler and a temporary miniature tree.
No broad installation or full-book build is needed for that test.

## Completion evidence (2026-12-03)

Implemented explicit master arguments and a main-book default, per-master
scratch outputs, halt-on-error, and direct propagation of compiler failures.
No recursive fragment compilation or automatic second compiler remains.
Five temporary-fixture tests pass: default/scratch cleanup, explicit paths with
spaces and multiple masters, failure propagation/stop/cleanup, missing compiler,
and missing master. Real invocation exits 127 because pdflatex is absent.
README documents syntax checks, model builds, SML exports and stale-PDF policy.

No generated files or PDFs were changed. Real TeX validation is unavailable
because pdflatex is not on PATH. No remote synchronization was attempted.

Final validation: `PYTHONDONTWRITEBYTECODE=1 python3 run_tests.py` ran 313
tests successfully (one skipped), including the five validator fixtures.
`bash -n tests/test_latex_syntax.sh` and `git diff --check` passed.
Edited-section environment nesting and cross-reference targets were checked.

**Done when:** Validation propagates compiler failures, checks masters in scratch directories, and all validator fixture tests pass.
