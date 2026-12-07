# Report which axioms a sampled constructible stage satisfies

**Status** Implemented locally

**Priority** High

At foundations `7c9efac`, the default proves_l_models_zfc() reports l_models_zfc=True. The same result reports stage_eval["pairing"]=False and stage_eval["powerset"]=False. It tests a finite stage, and the reported ZFC verdict is based on just extensionality, the empty set and foundation. Infinity, separation, replacement and choice are listed without any evaluation of those axioms in this call.

Return the tested axioms and outcomes, and compute a fragment verdict from every member of that fragment. Keep any reference to the mathematical inner-model theorem separate from the finite checks. Cover the default finite stage and an explicit iterable of stage elements.
