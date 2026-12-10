# Update the website’s foundations PDF to the revised universe definitions

Status: Verified on the deployed site on 2026-12-07 UTC.

PDF page 107 of the website checkout’s `foundations.pdf` still calls the class-universe entry a “Tight Grothendieck universe” and gives its predicate as `def_grothendieck_universe`. The current `100_class_theory.tex` uses `def_class_universe` for the class-universe predicate, and separately defines a universe as a class-universe that is a set. The companion theorem is now named `thm_universal_class_is_class_universe`.

Rebuild the book with the matching generated LaTeX statements and update the website copy. Complete when the distributed PDF shows the distinction in Definition 19.1, identifies `thm_universal_class_is_class_universe` by name, and renders both statements without unresolved references. Record the book source revision and the site revision containing the PDF.

Foundations source `329c795`, website commit `1982fac6`. In the rebuilt PDF, file page 106 gives Definition 19.1 and distinguishes a set universe. File page 107 gives the name and statement of `thm_universal_class_is_class_universe` and its dependence on `CardLessOrderAx`. The final pdfLaTeX log reports no unresolved citations or references and no overfull boxes. The website copy has SHA-256 `d08ef2c0066a23a0eb3bf9038f0a0dc537eb28075c463610915c2d74a73d7aff`.

The [published PDF](https://obeliskproofassistant.github.io/foundations.pdf) matched the local SHA-256 byte for byte. The deployed website revision was `a164fc4d`.
