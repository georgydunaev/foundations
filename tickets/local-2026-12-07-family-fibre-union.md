# Compute the union of a finite family fibre in the evaluation prototype

**Status** Implemented locally

**Priority** Medium

Reviewed at foundations `2bd760b`.

The paper distinguishes the raw fibre from its union in `110_family_evaluation.tex`. In `foundations/type_semantics.py`, both `total_evaluation` and `guarded_evaluation` return the list of outputs whenever at least two rows match. With rows [("x", frozenset({0})), ("x", frozenset({1}))], each returns a two-element list of sets. The union is frozenset({0, 1}). Reordering rows changes the returned list, and repeating a singleton row changes the return type.

Implement finite set-valued fibre union for both APIs and specify how opaque prototype values are handled. Preserve documented empty-fibre defaults and existing single-value examples. Add tests for overlapping values, reordered rows, duplicates, and the guarded out-of-domain case. The earlier evaluation-and-framework ticket fixed the manuscript; this ticket concerns the executable model.

Both evaluators now share finite union evaluation. Reordering and duplicate rows preserve the value, and a mixed fibre of opaque outputs raises an explicit type error.
