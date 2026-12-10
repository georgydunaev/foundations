# Document how recursion histories change with the ordered-pair encoding

**Status** Implemented locally

**Priority** High

Reviewed at foundations `2bd760b`.

The kernel-coverage paragraph in `120_induction_recursion.tex` calls successor extension open. The prover now implements entry `thm_successor_recursion_approximation` at `af3a1a3`. There is also a mathematical distinction to record when updating this paragraph. The chapter uses Kuratowski pairs throughout its construction. MKTD1 uses the marker pair D described in `070_ordered_pair.tex`. A generator can inspect the graph supplied to it as a set.

Write K for the Kuratowski pair and let G(s) be 1 if s is the singleton containing K(0,0), and 0 otherwise. Both histories start with G(empty) = 0. After the first stage the paper history is {K(0,0)} and the marker history is {D(0,0)}. K(0,0) has one member and D(0,0) has two. At stage one the same set operation therefore gives 1 and 0 respectively.

Update the kernel-coverage paragraph and the existing recursion export-scope ticket against a source-matched export of `thm_successor_recursion_approximation`. Explain that both representations satisfy their own recursion equation. To compare outputs for arbitrary generators, recode the history before applying the generator, or state the required invariance assumption. Include the two-stage example and identify the remaining limit and global-domain obligations. The parent proof ticket is #8159.

The kernel-coverage paragraph now cites `thm_successor_recursion_approximation` and gives the two-stage encoding example. The local theory export at cc8c006 reports the exact restriction and last-value conclusions.
