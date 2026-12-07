# Derive approximation existence on every set ordinal by induction

**Status** Open local ticket

Parent #8159. Entries 3.132 and 3.140 supply zero and successor cases. The new limit construction in prover commit 6e32191 supplies the limit case from existence on all earlier stages. The next assertion is that for every set ordinal A and total class-function G on V there exists a set approximation g with Dom(g)=A. The class graph whose domain is all ordinals is a subsequent construction.

Instantiate induction with the class of set ordinals admitting an approximation for the fixed generator. Show it contains zero, is closed at successors, and meets the limit theorem’s hypothesis at nonzero limit ordinals. If using a least counterexample, discharge the ordinal decomposition into zero, successor, and nonzero limit from kernel facts. Check that the exported conclusion has no remaining assumption of approximation existence. Specialize at omega to remove the earlier-stage premise from the conditional omega regression.
