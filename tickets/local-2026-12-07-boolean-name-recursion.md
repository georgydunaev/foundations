# Evaluate Boolean membership and equality by rank recursion

**Status** Implemented locally for the Python evaluator

**Priority** High

Reviewed at foundations `bb1f9c7`.

The equations in `set_theory_topics/set_theory_topics.tex` define mutually recursive Boolean truth values. In `foundations/classes.py`, use mask 3, z = frozenset(), and s = frozenset({dunaev_pair(z,3)}). The membership evaluator returns 0 for z ∈ s and 3 for s ∈ s. The equations give 3 and 0, respectively. The implementation searches for common underlying entries. Equality likewise compares Python name encodings instead of recursively comparing their Boolean values.

Implement both atomic operations on well-founded finite names. Check the empty/singleton cases and nested names with syntactically different zero-weight entries but equal Boolean interpretations. Test against ordinary membership and equality in each Boolean atom of a finite powerset algebra. Separate those finite checks from the blanket axiom-validity and name-equivalence claims in the GL064 result.

The Python implementation uses mutual rank recursion. Tests compare both operations on 441 pairs against an independent interpretation at each Boolean atom. The separate ML example has its own follow-up ticket.
