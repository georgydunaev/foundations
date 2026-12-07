# Distinguish membership closure from existential witness closure

**Status** Open local ticket

**Priority** High

Reproduced at foundations `b1cfbb0`.

Let z be empty, o={z}, and take ambient L_2={z,o}. skolem_hull_l(L_2,[z]) returns {z}. In L_2 the formula exists x (z in x) has witness o, whereas the returned carrier has no witness. The existing tarski_vaught_criterion gives False on this case. skolem_hull_l also ignores the optional relation_pairs argument, and its docstring claims that transitivity ensures elementarity. The ML example likewise adds only predecessors.

Specify the closure actually computed and honor the supplied finite relation. If offering a Skolem hull for a selected formula family, close under its witnesses and report which formulas were checked. Audit lowenheim_skolem_reflection_l and its master summary for inferred elementarity. Cover the two-point example and a custom relation on opaque labels.
