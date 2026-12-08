# ASTRA-F01: check and complete Levy's "union of a set is a set" argument

Status: partial (2026-12-03; paper review and full book build complete; independent review of remaining mathematical qualifications outstanding)

## Background

`080_azriel_levi_union_thm.tex` proves `thm:unionisset` (if A is a set, ⋃A is a set). The
FACTBOOK (§3, `UnionSetAx`) says this follows from limitation of size, powerset, heredity and
pairing, so the axiom can later become a theorem. The chapter, however, uses a global choice
symbol (`def:globalchoice`, lemma "global choice chooses") and an ordinal enumeration of all
sets. In MK, global choice is itself a consequence of limitation of size; the chapter must show
that step or cite it precisely. The final proof is a short chain of displayed implications
without justification of each step.

Read: `080_azriel_levi_union_thm.tex` (all), `090_proving_limitation_of_size.tex`,
`060_axioms.tex`, `/botworkspace/set_theory_prover/FACTBOOK.md` §3.

## Task

1. For each lemma and theorem in the chapter, list the axioms and earlier results it uses.
   Make sure `UnionSetAx` (or anything that depends on it) is **not** used, directly or through
   an ordinal lemma. If it is, find a way around it or report the circularity.
2. Make the global choice step explicit: either prove "limitation of size implies a global well
   ordering" in the chapter, or cite a precise source (author, book, theorem number) and state
   what it assumes.
3. Fill each gap in the proof of `thm:unionisset`: justify every displayed implication
   (definition of `H` and `G`, why `H` is a class function, why `H[a] ⊆ On`, lemma
   `lem:techlem`).
4. Keep the theorem statement unchanged.

## Output

Edited `080_azriel_levi_union_thm.tex`, and a dependency table (result → axioms used) at the end
of this task file. The book builds.

## Done when

Every step has a justification, the dependency table shows no use of the union axiom, and the
book builds.


## Review record (2026-11-29)

Workspace: `/home/gdunaev/foundations`; read the sibling
`../set_theory_prover/FACTBOOK.md` (especially §3). The documented
`/botworkspace/AGENTS.md` is absent. Only chapter 080 and this task record
were edited. The statement and label of `thm:unionisset` are unchanged.

The chapter now gives an explicit global well-order by pulling membership
back along the least-fiber section G. It defines H as the least ordinal
containing G[b], proves its class-function status, and proves the covering
lemma pointwise before applying heredity. All these are paper arguments.
No claim of a kernel formalization is made.

### Circularity audit and dependency boundary

- The elementary route in `150_ordinals.tex` is `ordlem1`, `ordlem2` →
  `subiffel`, together with `tz7.6` → `ordon` → `infordmin`.
  `dford5` refers forward to `ordon`, but the proof of `ordon` does not
  use `dford5`; this is not a circular dependency. Properness follows
  from Ord(On) and irreflexivity if On were a set. Ordinal successors
  are subclasses of P(alpha), so powerset and heredity suffice.
- The recursive pair construction in 070 invokes
  `thm:membership_recursion_on_W` in 120, whose local assumptions include
  union. Importing it here would be circular. Chapter 080 uses only
  Kuratowski pairs of sets, formed by pairing.
- The general relation-evaluation sethood argument in 060 explicitly
  uses union on a fiber. Here evaluation is unique graph lookup for an
  ordinary function, with the empty set off-domain. That theorem and
  the V-default convention are not imported.
- The cardinal default in 090 does not imply an enumeration of V.
  The proof uses the actual surjective-image size axiom in 060.
  `thm:set_image_from_surjective_size` derives set-image by composition
  and contradiction from that axiom; no preimage choice or union is used.
- No remaining union dependence was found in this local paper route.
  Transport to the kernel's tagged-pair function representation remains
  unproved here and is marked `% ASTRA-CHECK:` in 080. FACTBOOK §3's
  assertion that UnionSetAx is derivable must not be read as evidence
  that a checked kernel derivation already exists.

### Validation and unresolved follow-up tasks

- `bash tests/check_preamble.sh`: passed (static preamble check only).
- `git diff --check`: passed.
- The theorem statement was compared against HEAD and is unchanged.
- `pdflatex` and `poly` are absent from PATH. The required book build and
  any Poly/ML kernel check could not run. No PDFs were published.
- **F01-build:** with PdfLaTeX installed, run the single-pass scratch
  build specified in PROJECT.dev.md, inspect errors and cross-references,
  and record its result before marking this task done. Static checks do
  not satisfy the build requirement.
- **F01-kernel-ordinals:** elaborate the elementary comparison/minimum/
  properness route above and powerset-bounded successors; audit every
  resulting proof's axiom footprint for UnionSetAx. The available chapter
  150 paper proofs supply evidence for this route, not kernel certificates.
- **F01-kernel-graphs:** prove the bridge from the kernel's function and
  tagged-pair definitions to the Kuratowski graph convention used here,
  or formalize this argument entirely with the kernel representation.
  In particular audit set-image, graph collection, and unique evaluation
  without using the general union-evaluation lemma from 060. Then
  formalize the restricted diagonal graph and final covering proof.
  Leave UnionSetAx primitive until that checked derivation exists.

## Dependency table (paper proof)

Common baseline **B**: classical logic, extensionality, class comprehension,
membership implies sethood, and ordinary Kuratowski pair coding using set
pairing. **E**: existence of a set and heredity (hence empty set).
**L**: the surjective-image limitation-of-size axiom, not the cardinal
criterion. **I**: set-image, derived from B + L in
`thm:set_image_from_surjective_size`. **O**: elementary ordinal comparison,
transitivity, least members, and properness, derived as detailed above from
B (heredity also permits the elementary NBG reading of ordinal comprehension).
**S**: ordinal set successors, from O + powerset + heredity.
The table records transitive prerequisites through these abbreviations.

| Result in chapter 080 | Axioms and earlier results used | Union audit |
|---|---|---|
| Ordinal-enumeration form of the union argument | B + E, supplied F, I, O, S, heredity; proved by boundedness and covering below | No union axiom; conditional form states its prerequisites |
| V injects into On | B + L + O; least ordinal preimages of the size-axiom witness | No global choice or recursion |
| Injection admits surjective inverse extension | B; one witness in nonempty B; inverse graph and class comprehension | Class binary union only, no set-union closure |
| On surjects onto V (`lem:exOnToVSurj`) | Previous two results + E to ensure V nonempty | No union axiom |
| Induced global well-order (`lem:levy_global_well_order`) | F and least-fiber G, B + O; I + heredity additionally show set-like predecessors | No independent global choice assumption |
| Global choice chooses (`lem:j`) | G, nonempty ordinal-class minimum O, F(G(s)) = s | Applies to proper classes too; no sethood of G[S] assumed |
| Sets of ordinals are bounded (`lem:ssOnBdd`) | B + E + I + O + S + heredity, F; unique graph evaluation; sethood of restricted diagonal graph by I | Global h is never treated as a set |
| One ordinal image covers the union (`lem:techlem`) | H from I + boundedness + O + B; F composed with G is identity; ordinal transitivity | Union exists only as a class by comprehension |
| Union of a set is a set (`thm:unionisset`) | H, I, boundedness, covering lemma, heredity; cumulatively B + E + L + powerset + heredity | Paper route avoids UnionSetAx; kernel transport and book build outstanding |

The fixed F can be chosen by ordinary existential elimination throughout
this paper proof; the displayed Henkin alias additionally invokes the book's
`axm:H` notation principle. No choice of witnesses for an indexed family
is obtained from that alias. The auxiliary definitions tilde, evaluation,
R, Q, h, and beta use comprehension and unique graph values; Q's sethood
uses I, h's existence uses O and heredity, and beta is defined only for
set functions. H uses the same least-member mechanism as G.

## Build follow-up (2026-12-03)

The existing TeX Live 2024 installation under `/tmp/foundations-texlive/2024`
built the current main book with PdfLaTeX, Biber and two further PdfLaTeX
passes in a temporary output directory. The final log has no undefined
references or citations; it still has layout/font/bookmark warnings, so this
is a successful compilation, not a clean typography audit. The 313 Python
tests passed (one skipped). No tracked PDF was overwritten. Kernel graph
transport and axiom retirement remain outside this paper review's completion.

### F01-build done (2026-12-08, Claude Opus 5.5)
The scratch build of PROJECT.dev.md (pdflatex, biber with BIBINPUTS, pdflatex) at foundations
252b1bb gives 0 errors, 0 undefined references and 0 undefined citations; chapter 080 is included.
F01-kernel-ordinals and F01-kernel-graphs remain open, so the status stays "partial".
