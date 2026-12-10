# Correct the `def_class_lists` finite-list attribution

**State:** resolved locally; GitLab #8171 (closed)
**Date:** 2026-12-03

Follow-up inspection confirmed that def_class_lists_cert in
set_theory_prover/program/types/universe_definitions.ML defines mark(A,n),
with a header and triple-singleton payloads. Its historical def_class_lists name
does not make it the finite-word class. The old manuscript also used an
intersection over a class of closed classes, accidentally restricting that
collection to sets.

100_class_theory.tex now displays the actual marker formula and separately
defines finite words by finite recursion. It proves injectivity and structural
induction by word length, and gives a correctly scoped MK membership
comprehension as an equivalent characterization. The downstream polynomial
tree passage uses that mathematical construction and references the new
encoding closure proof. Existing labels and index identifiers are retained.

**Done when:** The book distinguishes the marker definition from finite-word classes and no longer attributes the latter to index entry `def_class_lists`.
