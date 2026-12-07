# Propagate proper-class components through tagged pair sethood checks

**Status** Implemented locally

**Priority** Medium

Reviewed at foundations `2bd760b`.

The size theorem in `070_ordered_pair.tex` says the recursive tagged pair P(A,B) is a set exactly when both components are sets. `DunaevTaggedPair` stores its components but has no sethood predicate. `SET_TYPE` and `KuratowskiPair` default an object without that attribute to a set.

Reproduce with p = dunaev_pair(UNIVERSAL_CLASS, frozenset()). The call has_type(p, SET_TYPE) returns True and kuratowski_pair(p, frozenset()) succeeds. The manuscript’s size criterion makes p proper, so the set-only construction should reject it.

Implement a shared component-aware sethood check for these APIs. Cover a proper component in each position, a nested tagged pair containing that component, and a tagged pair of two sets. Keep projection of proper-class components available.

Tagged pairs now derive sethood from both components. The same predicate drives SET_TYPE and the Kuratowski constructor guard. Regression tests exercise both positions and nested pairs.
