# ASTRA-F02: encode/decode round trip in `010_logic.tex`

Status: partial (2026-12-08, Claude Opus 5.5: formula case for implication proved; rest documented below)

## Background

`010_logic.tex` around line 1190 states that `DecFm(EncFm(φ))` reduces to `φ` for every formula
term, "(without proof via structural induction)", and continues with the class-term version
`t ≡ DecClass(EncClass(t))` under the note "TODO: DOUBLE CHECK HERE". The encoding is the
quotation machinery of Obelisk (`docs/QUOTATION_AND_ANTIQUOTATION_IN_OBELISK.md` in
set_theory_prover; quotation brackets ‹›⟨⟩ are quotation only, ⟦u⟧ is antiquotation).

Read: `010_logic.tex` (the definitions of `Enc*`/`Dec*` and the surrounding section),
`/botworkspace/set_theory_prover/FACTBOOK.md` §4–§6,
`/botworkspace/set_theory_prover/docs/explain/QUOTATION_AND_ANTIQUOTATION_IN_OBELISK.md`.

## Task

1. Collect the exact definitions of `EncFm`, `DecFm`, `EncClass`, `DecClass` (all clauses) and
   say whether each statement is a judgmental equality (`≡`), a reduction (`↝`) or an object
   equality. The two theorems use different relations; decide which is correct for each.
2. Prove both round-trip statements by simultaneous structural induction on formula terms and
   class terms, including binders (variable handling and capture) and the quotation and
   antiquotation cases.
3. If a clause is missing or a case fails (for example a variable, a binder, or a nested
   quotation), state the counterexample and the smallest fix to the definitions.
4. Remove "without proof" and "TODO: DOUBLE CHECK HERE" only when the proof is written.

## Output

The proofs in `010_logic.tex` next to the theorems. The book builds.

## Done when

Both statements have a full induction proof or a documented counterexample with a fix.


## Findings (2026-12-08, Claude Opus 5.5)

1. Definitions present in `010_logic.tex` (section around the theorem): `EncFm` has two clauses,
   a variable (`EncFm(phi) := phi^code`, by the axiom that gives every formula variable a
   class-term code) and implication (`EncFm((phi => psi)) := (EncFm(phi) bold=> EncFm(psi))`).
   `DecFm` has only the variable clause (`phi :== DecFm(phi^code)`). `EncClass` and `DecClass`
   have no clauses in the book (they appear in the SML sketch near line 403 and in equalities).
2. Missing clause, added as a definition: `DecFm((a bold=> b)) ~> (DecFm(a) => DecFm(b))`.
   With it, `DecFm(EncFm(phi)) ~> phi` is proved by structural induction for formulas built from
   variables and `=>` (proof added next to the theorem). The relation is reduction (`~>`, finitely
   many steps); conversion `==` follows from it.
3. Counterexample to the statement as written ("for any formula terms"): for a formula term
   `DecFm(c)`, `DecFm(EncFm(DecFm(c)))` does not reduce at all, since no clause applies to
   `EncFm(DecFm(c))`. Smallest fix: the clause `EncFm(DecFm(c)) ~> c` (decoding then encoding
   cancels). The theorem is now stated for formulas, and the text says so.
4. Still open: the other connectives and quantifiers (binders: variable handling and capture),
   quotation/antiquotation cases, and the class-term round trip `t == DecClass(EncClass(t))`,
   which needs clause-by-clause definitions of `EncClass`/`DecClass` first. The "Not yet
   checked" note in the book stays for these.
