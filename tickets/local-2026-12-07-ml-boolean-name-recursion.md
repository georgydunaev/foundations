# Evaluate nested Boolean names in the ML example

**Status** Implemented locally

**Priority** High

Reproduced at foundations `13c720f`.

In examples/mktd_foundations.ML, eval_bval_membership [] [(Empty, 3)] returns 0. For the empty name and its singleton with full weight the truth value is 3. lookup_bval_join compares term syntax. The membership loop computes overlap and cannot evaluate an arbitrary nested Boolean name. The Python counterpart now uses mutual recursion.

Give the example a recursively weighted name representation, or document and rename any deliberately restricted operation. Check empty-in-singleton, singleton-in-itself, and nested zero-weight names in compiled Poly/ML self-tests. Check each sample at both atoms of the mask 3 algebra and describe the scope of the axiom examples.

The ML example now exports a recursive name datatype and mutually recursive Boolean evaluators. The existing list entry points accept weights on concrete empty sets, singletons and unordered pairs. Its compiled self-tests cover nested names and distinct truth values at the two atoms.
