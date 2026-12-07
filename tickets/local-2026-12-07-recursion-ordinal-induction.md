# Derive approximation existence on every set ordinal by induction

**Status** Open local ticket

Parent #8159. Entries 3.132 and 3.140 supply zero and successor cases. The new limit construction in prover commit 6e32191 supplies the limit case from existence on all earlier stages. The next assertion is that for every set ordinal A and total class-function G on V there exists a set approximation g with Dom(g)=A. The class graph whose domain is all ordinals is a subsequent construction.

Instantiate induction with the class of set ordinals admitting an approximation for the fixed generator. Show it contains zero, is closed at successors, and meets the limit theorem’s hypothesis at nonzero limit ordinals. If using a least counterexample, discharge the ordinal decomposition into zero, successor, and nonzero limit from kernel facts. Check that the exported conclusion has no remaining assumption of approximation existence. Specialize at omega to remove the earlier-stage premise from the conditional omega regression.

Prover commit `f9aa748` applies transitive-class induction (3.71) to the class of stages carrying a witness. For each x in the target ordinal, 3.140 extends the induction witness on x to its successor. Those witnesses supply every index needed by the graph construction of 3.141, including when the target itself is a successor. At the empty ordinal the coverage condition is vacuous. The resulting sequent has exactly the class-function, total-domain and set-ordinal guards and an existential approximation with that domain. A load-time check specializes it at omega.
