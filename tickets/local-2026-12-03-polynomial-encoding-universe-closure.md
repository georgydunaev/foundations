# Prove universe membership survives tagged tree encoding

**State:** open local obligation; not submitted to GitLab
**Date:** 2026-12-03

The former 131_class_polynomial_trees.tex passage included bounded universe
filtration among consequences of class-list transport. A bijective transport
alone does not show that either encoding belongs to a chosen universe.
The finite-address proof prop:WM_universe_closure in 130_classes_as_types.tex
uses ordinary Kuratowski products. It applies to A in U and B(a) in U with U
a set satisfying its explicit closure hypotheses; the tightness lemma supplies
indexed unions for wellorderable set universes. Prove that the tagged encoder
and inverse preserve membership under those hypotheses before reinstating
that representation-specific claim. Class label carriers need separate scope.
Acceptance: explicit encoding closure proof, including empty words and empty
arities, with no inference of smallness from class-valued initiality alone.
