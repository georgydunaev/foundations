# Make the LaTeX validation script report compilation failures

**State:** open local draft; not submitted to GitLab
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
