# Identify the local family-record convention in the Python and ML examples

**Status** Implemented locally

**Priority** High

Reviewed at foundations `7866a81`.

In foundations/classes.py, give eval_family_value_at_arg two tagged rows at x with values {0} and {1}. It returns V; eval_relational_image on {x} returns {{0},{1}}. The helpers identify these operations as kernel items `def_value_at_arg` and `def_relational_image`. The generated definitions use guarded fibre union and collect evaluated values: the results here are {0,1} and {{0,1}}. The summary for `def_family` additionally attributes a no-junk requirement to the kernel definition.

Preserve example entry points for the local convention in 110_family_evaluation.tex, label them accurately, and point callers to the finite union evaluator. Audit the matching ML example and aggregate result names. Verify the two answers on the example and the equality of the image conventions on a single-valued family.
