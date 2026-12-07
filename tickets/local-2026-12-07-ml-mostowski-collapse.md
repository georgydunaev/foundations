# Preserve every predecessor in the ML Mostowski collapse

**Status** Open local ticket

**Priority** High

Reproduced at foundations `b1cfbb0`.

Run eval_mostowski_collapse on [GodelCode 0, GodelCode 1, GodelCode 2, GodelCode 3] with the strict order on their integers. The relation is well-founded and extensional. The compiled evaluator assigns exactly the same image to 2 and 3. The last pattern in collapse_elem discards every collapsed predecessor after the second. The condensation example consumes that map.

Use a representation capable of arbitrary finite set images or reject unsupported arities explicitly. Check preservation and reflection of the edge relation for all four inputs, injectivity, and independence from carrier order. Reject a cyclic or nonextensional input before producing a collapse.
