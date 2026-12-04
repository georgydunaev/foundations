# ASTRA-F05: proof review of the Schrödinger kernel chapters

Status: open

The files named below moved on 2026-12-04 to the repository `thesis2027`, folder
`schrodinger_manuscript/`.

## Background

`THESIS_RESEARCH_PLAN.md` describes three separate problems: an abstract criterion for separately
continuous kernels (`294_kernel_criterion.tex`), a jointly continuous Gaussian-bounded kernel for
bounded measurable potentials, and the strong product (Trotter) approximation
(`295_schrodinger_semigroups.tex`), then regularity in a dynamical parameter
(`296_dynamical_schrodinger_kernels.tex`). The plan warns that proving the first does not prove
the second, and that strong operator convergence does not give pointwise kernel convergence.

Read: `THESIS_RESEARCH_PLAN.md`, `294_kernel_criterion.tex`, `295_schrodinger_semigroups.tex`,
`296_dynamical_schrodinger_kernels.tex`.

## Task

1. Check each lemma and theorem (in particular "Bounded separately continuous kernel
   criterion", "The bounded-perturbation expansion", "A continuous Gaussian-bounded kernel",
   "Strong product approximation, uniformly on bounded time intervals"). For each one: are the
   hypotheses stated, is every estimate justified, and are constants consistent with the
   normalisation `H₀ = -Σ ∂ⱼ²` (not Simon's `-½ Σ ∂ⱼ²`)?
2. Watch for the two mistakes the plan names: using separate continuity where joint continuity
   is needed, and passing from operator convergence to kernel convergence.
3. Check the sign convention `V_z(g) = v(T(g, z))` and `K_z(t, g, h) = k_t(T(g, z), h - g)` in
   chapter 296; any mixing of `T(g, z)` and `T(-g, z)` is an error.
4. Do not change cited theorem numbers you cannot check; mark them instead.

## Output

`AstraTasks/reports/ASTRA-F05_report.md`: per result, verdict (complete / gap / error), the
exact location, and a suggested fix. Small, clearly correct fixes may be applied directly with
`% ASTRA-CHECK:` comments; larger ones stay in the report.

## Done when

Every theorem and lemma in the three chapters has a verdict with a location.
