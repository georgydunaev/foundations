# Count distinct evaluated Cohen values before reporting an injection

**Status** Implemented locally

**Priority** High

Reproduced at foundations `53b9f2f`.

In `foundations/type_semantics.py`, continuum_size_and_neg_ch({"a": frozenset(), "b": frozenset()}) reports two distinct reals, continuum_ge_aleph_2=True and neg_ch_holds=True with the default illustrative integers 1 and 2. Both indices have the same value. Even two distinct finite values would establish only a finite sample count.

Compute image cardinality from the values and verify injectivity independently of the size threshold. Separate finite sample evidence from the mathematical conditional that uses preserved infinite cardinals. Update master summaries and tests so empty samples, colliding values, insufficiently many distinct values, and an injective finite example all have accurate output.

The finite experiment counts image elements, exposes injectivity, and gives no continuum verdict. Its master example uses the supplied indices and coordinates. Regression cases include the colliding and empty images.
