# Check the book’s generated statement copies against the prover export

**Status** Implemented locally

**Priority** High

At foundations `c38cfdd`, the unittest for kernel statements accepts a local snippet containing only the TeX command ensuremath with any formula, as long as it contains no hyperlink. Substituting a different theorem’s formula would pass. It also checks theorem verification by substring and skips the no-kernelstmt annotations, including the recursive successor theorem whose full sequent exceeds the print width.

Compare each referenced local snippet with the corresponding generated export bytes, check both theorem status fields for the exact Verified classification, and resolve the documented no-kernelstmt references. Keep the existing rules for axioms, definitions, inference rules and metatheorems. Confirm a deliberately substituted fixture is rejected.
