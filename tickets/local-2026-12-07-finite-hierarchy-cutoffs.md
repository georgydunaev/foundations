# Make finite cutoffs explicit in cumulative and constructible hierarchy evaluation

**Status** Implemented locally

**Priority** High

Reproduced at foundations `53b9f2f`.

In `foundations/type_semantics.py`, both `cumulative_hierarchy_stage` and `constructible_hierarchy_stage` return exactly stage 4, of size 16, for Ordinal.omega(). For Ordinal.omega() + Ordinal.one(), both return stage 3, a strictly smaller set. Thus the exported operations even violate inclusion between successive requested stages. Their integer computations at small finite stages have a different contract and are useful.

Expose an explicit bounded approximation or reject unsupported transfinite inputs. Remove the fallback to stage 3 for unrecognized values. Update callers and tests to distinguish the requested ordinal, any sampling bound, and the actual finite result. Check finite 0 through 4, omega, omega + 1 and an invalid input. A finite sample cannot establish membership failure in the full limit.

Both APIs now enumerate exact finite stages. Unsupported infinite indices raise ValueError, and inputs of the wrong type raise TypeError. Tests compare integer and ordinal inputs at every stage from zero through four.
