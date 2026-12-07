# Distinguish density from injectivity in the regular-open completion

**Status** Implemented locally

**Priority** High

Reproduced at foundations `53b9f2f`.

In `foundations/classes.py`, evaluate `eval_regular_open_completion` on the two-condition chain 0 ≤ 1 with top 1. Both principal cones regularize to {0,1}. The map returned as `embedding` therefore identifies 0 and 1, but `dense_embedding_verified` is True. The two cuts and the density calculation themselves are correct.

The paper repair in `tickets/local-2026-12-05-forcing-separative-embedding.txt` already explains this case. Bring the finite API and its master summary into agreement. Report the dense map, injectivity, and order reflection separately. Reserve “embedding” for a map satisfying its embedding criteria or for the induced map from the separative quotient. Test the chain and the branching poset of two incompatible atoms below a top.

The finite completion now exposes its canonical map and separately checks injectivity and order reflection. The chain and the branching Cohen poset cover both outcomes.
