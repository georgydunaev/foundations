# Test the defining fixed-point equation in the finite Veblen example

**Status** Implemented locally

**Priority** High

Reproduced at foundations `53b9f2f`.

In `foundations/classes.py`, eval_veblen_fixed_point(1,1) returns 9 and declares is_fixed_point_of_lower true. Its lower map is n ↦ 2n+1, so it sends 9 to 19. The flag currently tests domination against a different argument. At level zero the same field reports a fixed point without a lower level.

Separate the finite growth illustration from the actual fixed-point predicate. Test the lower function at the returned value. Report the base-level case as inapplicable. Update the aggregate result and the GL065 regression that currently requires the false positive. This concerns the Python illustration; the earlier normal-function manuscript ticket covers a separate claim.

The finite evaluator now checks equality at the returned value. Its base-level result is inapplicable. Tests record both 9 and its lower image 19, and the summary identifies the finite growth example.
