# Report sound antichain bounds above the finite search cutoff

**Status** Implemented locally

**Priority** High

Reviewed at foundations `2bd760b`.

In `foundations/type_semantics.py`, `forcing_poset_check` enumerates antichains through 14 conditions. Above that size it checks singletons and compares their size with the caller’s upper bound.

Reproduce with carrier 0 through 14, top 14, and p ≤ q exactly when p = q or q = 14. The 14 leaves are mutually incompatible. Calling `is_antichain(range(14), poset)` returns True. Calling `forcing_poset_check(poset, ccc_bound=1)` reports maximum size 1 and a passing bound. The actual maximum is 14. The error concerns a requested finite upper bound. Every finite poset satisfies the usual countable chain condition.

Compute the maximum or expose an explicit unknown result alongside proven bounds when a search is cut short. Only report an upper bound as satisfied when established. Cover the 14/15-condition boundary with stars and chains and verify that a witnessed violation fails.

The checker counts minimal equivalence classes for finite preorders and computes the incompatibility clique size directly on invalid input. Regression tests cover stars and chains of 14 and 15 conditions.
