# AstraTasks: tasks prepared for GPT-6 Astra (OpenAI Codex)

Mathematical tasks for the book `001_foundations.tex` and the Schrödinger chapters, chosen for
Astra's strengths: careful reading of long proofs, filling gaps, and finding errors. None of them
needs work on git remotes, credentials, containers or scanning tools.

## How to run a task

1. Start Codex inside `/botworkspace/foundations` and give it one task file, for example:
   `Do the task in AstraTasks/ASTRA-F01_levy_union_proof_check.md`.
2. One task per session. Keep the session short; split a task if it grows.
3. Read first: `PROJECT.dev.md` (build commands) and
   `/botworkspace/set_theory_prover/FACTBOOK.md` (definitions used by the Obelisk chapters).
4. When the task is done, set its `Status:` line to `done (<date>, <commit>)` and commit.
5. Push to GitHub (Astra's host cannot reach the local GitLab). Pull from GitHub right before
   starting and again before pushing, keep commits small, and do not commit regenerated files
   that you did not need to change. A host script (`scripts/pushingwatchdog.sh`) merges GitHub
   commits into the workspace; a real conflict is not merged but reported to the operator.

## Common rules for every task

- A paper proof is called a paper proof. Do not call it "verified" or "formalised"; Python
  checks in `foundations/` are illustrations, not proofs.
- Statements that are machine-checked in `set_theory_prover` must keep the kernel's wording.
- Check that the book still builds after an edit (one `pdflatex` pass into a scratch directory,
  see `PROJECT.dev.md`; under 2 minutes).
- Mark doubtful steps with `% ASTRA-CHECK:` comments instead of silently changing a theorem.
- If Codex shows "Daybreak isn't available for Astra", stop, note the request ID in the task file
  under `Blocked:`, and hand the task to another agent.

## Task list

| File | Chapter | Output |
|---|---|---|
| ASTRA-F01 | `080_azriel_levi_union_thm.tex`: Levy's union-of-a-set argument | checked and completed proof, axiom list per lemma |
| ASTRA-F02 | `010_logic.tex`: encode/decode round trip ("DOUBLE CHECK HERE") | structural-induction proof |
| ASTRA-F03 | `090_proving_limitation_of_size.tex` | checked proofs, gaps marked |
| ASTRA-F04 | `198_debruijn_substitution.tex` | full substitution lemmas |
| ASTRA-F05 | `294`–`296` Schrödinger kernel chapters | proof review report |

Order: F01 first (it feeds `set_theory_prover/AstraTasks/ASTRA-06`), then F02, F04, F03, F05.
