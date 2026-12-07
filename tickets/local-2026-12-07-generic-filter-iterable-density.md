# Reuse dense-set iterables across the forcing checks

**Status** Implemented locally

**Priority** Medium

Reproduced at foundations `13c720f`.

For the one-condition poset with carrier {0}, top 0, and equality as order, forcing_poset_check(P, [0], [{0}]) reports a generic filter. Replacing the third argument with [iter([0])] changes is_m_generic_filter to False while all_dense_subsets_valid stays True. is_dense consumes each inner iterable before is_generic uses it.

Materialize each finite dense set once at the common entry point. Test a valid dense singleton supplied both ways and a filter that misses a supplied set.
