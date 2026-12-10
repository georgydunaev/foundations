# Construct an approximation on a nonzero limit ordinal

**Status** Implemented and certified locally

**Priority** High

Parent proof obligation is #8159. With the successor extension in MKTD1 entry `thm_successor_recursion_approximation`, the next independently checkable step in 120_induction_recursion.tex is the limit case. The existing overlap lemma `thm_approx_coherence_on_overlap` supplies agreement below two graph domains. Entry `thm_set_image` proves sethood of a set-indexed image. Neither entry constructs the approximation on the limit.

For a total class-function G on V and a nonzero limit ordinal L, assume that each B in L has a set approximation for G with domain B. Construct a set graph h with Dom(h) = L satisfying TransfiniteApprox(G,h). Show that its restriction to each B agrees with the earlier approximation there. At each index x in L, use that x+1 is still in L to obtain a graph carrying the value at x. The test case L = omega must use the limit hypothesis, without enumerating a fixed finite prefix.

One route is to derive uniqueness on each fixed domain from `thm_approx_coherence_on_overlap` and graph purity, collect those unique sets, and form their union. An equivalent graph-by-comprehension construction can use the available set-image and restriction results. Discharge sethood, functionality, coverage, and the recursion equation in the kernel. Use its marker-pair representation consistently. The global graph on all ordinals remains a separate step under #8159.

Acceptance requires a registered core-only theorem, an exact source-matched export of its sequent and dependencies, and a book coverage update. The successor theorem remains independently usable before this ticket closes.

Prover commit `6e32191` constructs the set graph on L from the values of chosen successor-domain witnesses. It proves equality of the whole restriction at each earlier domain. Pipeline and slow replay passed in the targeted kernel run. The omega specialization discharges the ordinal and limit guards.

Full gate and source-matched export checks passed for `thm_limit_recursion_approximation` at 6e32191.
