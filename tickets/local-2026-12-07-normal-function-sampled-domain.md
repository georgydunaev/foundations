# Reject nonfunctional graphs and missing continuity samples

**Status** Implemented locally

**Priority** High

Reproduced at foundations `53b9f2f`.

In `foundations/classes.py`, eval_is_normal_ordinal_function([(0,2),(0,3)]) returns is_normal=True. Equal input indices never enter the increasing comparison, and conversion to a dictionary discards one value. A requested limit point absent from the sample is also skipped and reported as continuous.

Check graph functionality before increasingness. Repeated identical pairs are harmless. Report a missing requested stage as unverified, and distinguish finite order checks from continuity at a genuine limit. Test conflicting and repeated rows, unsorted input and a missing limit sample; propagate the result through the GL065 summary.

The finite evaluator now rejects conflicting graph values and reports requested limit stages as unresolved. Its successful result is explicitly a finite sample check.
