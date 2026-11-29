# ASTRA-F02: encode/decode round trip in `010_logic.tex`

Status: open

## Background

`010_logic.tex` around line 1190 states that `DecFm(EncFm(φ))` reduces to `φ` for every formula
term, "(without proof via structural induction)", and continues with the class-term version
`t ≡ DecClass(EncClass(t))` under the note "TODO: DOUBLE CHECK HERE". The encoding is the
quotation machinery of Obelisk (`docs/QUOTATION_AND_ANTIQUOTATION_IN_OBELISK.md` in
set_theory_prover; quotation brackets ‹›⟨⟩ are quotation only, ⟦u⟧ is antiquotation).

Read: `010_logic.tex` (the definitions of `Enc*`/`Dec*` and the surrounding section),
`/botworkspace/set_theory_prover/FACTBOOK.md` §4–§6,
`/botworkspace/set_theory_prover/docs/QUOTATION_AND_ANTIQUOTATION_IN_OBELISK.md`.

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
