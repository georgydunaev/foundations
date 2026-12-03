# Audit the size scope of canonical graph intersections

**State:** open local obligation; not submitted to GitLab
**Date:** 2026-12-03

Confirmed source issue: def_v_stage_graph_cert and def_rank_graph_cert use
CHInter(CpKappa(ClassBound ... (ClassFunc ... and laws ...))). A member of a
class comprehension is a set. This is not a quantification over all class
functions as claimed by the old manuscript; global hierarchy and rank graphs
are normally proper classes. The defining expressions alone do not prove their
laws or the intended graph identification. Separately VStageLaws quantifies
over ordinal classes, including On, while ordinary hierarchy recursion is
indexed by set ordinals. Audit existence, functionality, domains, empty
intersection behavior and total evaluation at proper-class arguments before
proposing any definition change. Acceptance: a sound construction or explicit
scope restrictions and proofs connecting it to the conditional theorem 3.90.
No kernel/API change was made in this manuscript batch.
