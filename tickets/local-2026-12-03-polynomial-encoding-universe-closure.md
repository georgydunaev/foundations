# Prove universe membership survives tagged tree encoding

**State:** resolved locally by mathematical proof; GitLab #8177 (closed)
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

## Implementation

`131_class_polynomial_trees.tex`, prop:tagged_tree_universe_closure, now proves:

- specified image closure from singleton fibres and indexed unions;
- closure under the actual marker formula and Dunaev pairing;
- component recovery using a bound by four unary unions of the pair code;
- finite word encoding/decoding and their graph membership in U;
- tree carriers and both transport graphs in U, preserving child structure
  and well-foundedness;
- the empty word, empty label class, empty branch class and nullary fibres.

The proof uses the precise set-universe assumptions of prop:WM_universe_closure.
It does not infer smallness for class label carriers. The related false `def_class_lists`
citation has been corrected: that item defines mark(A,n), not finite words.
This ticket requests a mathematical closure proof; no kernel certification of
that new proof is claimed.

Validation: 313 foundations tests passed (one skipped), cross-references and
TeX environment nesting checked. Sixteen finite marker examples confirm the
four-union bound and nonempty injective coding as a spot check, not as evidence
for the general mathematical proof. No TeX compiler is installed.

**Done when:** The manuscript proves closure for the actual tagged encoding under its stated universe assumptions and identifies any remaining kernel formalization separately.
