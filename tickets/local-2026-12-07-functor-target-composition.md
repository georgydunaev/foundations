# Use target-category composition in the finite functor law

**Status** Implemented locally

**Priority** Medium

Reproduced at foundations `13c720f`.

For the thin category 0 ≤ 1 ≤ 2, encode an arrow i → j by dunaev_pair(i,j). Pass the identity functor the composable triple (0 → 1, 1 → 2, 0 → 2). ClassFunctor.check_composition returns False. It forms a tagged pair of the two mapped arrows where the target composition is the arrow 0 → 2.

Allow callers to supply the target composition law. Check the identity functor on the chain, and a map fixing objects but taking the composite to an incorrect arrow. Document the pair-of-arrows convention for callers using formal composites.
