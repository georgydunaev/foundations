# Update the website’s foundations PDF to the revised universe definitions

Status: Open

PDF page 107 of the website checkout’s `foundations.pdf` still calls item 3.68 a “Tight Grothendieck universe” and gives its predicate as `def_grothendieck_universe`. The current `100_class_theory.tex` calls 3.68 a class-universe, uses `def_class_universe`, and separately defines a universe as a class-universe that is a set. Item 3.69 also has a revised theorem name.

Rebuild the book with the matching generated LaTeX statements and update the website copy. Complete when the distributed PDF shows the distinction in Definition 19.1, identifies item 3.69 as `thm_universal_class_is_class_universe`, and renders both statements without unresolved references. Record the book source revision and the site revision containing the PDF.
