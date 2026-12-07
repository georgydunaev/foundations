# Respect the ambient bound in the finite condensation scaffold

**Status** Implemented locally

**Priority** High

Reproduced at foundations `b1cfbb0`.

condensation_lemma_scaffold(0) reports condensation_holds=True and collapsed_stage=2, with lambda_bound=0. The advertised conclusion requires alpha ≤ lambda. The function computes L_lambda but always collapses L_2, even though L_2 is not a substructure of L_0. The same issue occurs at bound 1.

Identify the chosen domain and verify ambient inclusion and the bound before reporting a finite stage match. Separate finite membership/collapse facts from any assertion of elementarity or of the general condensation lemma. Cover bounds 0, 1, 2 and 3.
