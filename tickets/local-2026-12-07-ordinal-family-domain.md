# Validate indices and functionality in finite club and pressing-down examples

**Status** Implemented locally

**Priority** Medium

Reviewed at foundations `7866a81`.

eval_diagonal_intersection_club(3, []) returns [0,1,2], although the advertised sequence has no value at indices 0, 1 or 2. In eval_fodors_lemma_regressive_constant, take S=[1], club_family=[[1]], and tagged graph rows (1,1),(1,0). It reports is_regressive=True and a stationary fibre. Reversing the same two rows changes both flags to False.

Require a total single-valued indexed family for the stated diagonal intersection, or name and specify a partial-family operation. Reject conflicting function values independently of input order. Specify how extra indices, repeated identical rows and invalid ordinals are treated. Keep the existing valid samples.
