# Replace the abbreviated indexed-union argument with the proved tightness lemma

**State:** resolved locally (bounded manuscript/validation repair); GitLab #8179 (closed)
**Date:** 2026-12-03
**Priority:** medium

100_class_theory.tex's “Indexed-Union Closure of Tight Grothendieck Universes”
does not state the actual def_tight_class condition. The kernel uses
B subset U implies (B prec U iff B in U), not merely downward cardinal closure
relative to an x in U. The universe definition has six clauses, which the text
reduces to three. Its proof then invokes single-set union closure without
giving the derivation and conflates Limitation of Size with Replacement.

130_classes_as_types.tex already contains a detailed diagonal proof in
lem:tight_universe_indexed_union for a wellorderable transitive set U containing
omega, closed under pairing, and satisfying the actual tightness condition.
Use this result for the set-universe case; give the universal-class case
separately in its explicit class-theory setting. Do not silently extend the
set-cardinality proof to every proper class.

The SML helper universe_tight_indexed_union_closure only instantiates the
tightness equivalence at Union(Image(F,I)); its name alone is not evidence
that it proves the missing cardinal bound or the desired membership.

Acceptance: state all hypotheses, reference the existing proved lemma, and
separate the prose proof from the exact kernel-backed claim. Audit downstream
uses in 131_class_polynomial_trees.tex after correcting this subsection.

## Completion evidence (2026-12-03)

The manuscript repair is complete. All six clauses were compared with
def_grothendieck_universe in program/newchecker/06_definitions.ML, and Tight
with def_tight_class. The proposition now requires a wellorderable set universe
and cites the existing diagonal proof, including the empty-family case.
The universal-class case is separate and does not identify Replacement with
Limitation of Size. The exact limited role of the SML helper remains explicit.
The polynomial-tree passage now separates transport from universe membership;
its ordinary carriers use prop:WM_universe_closure under set-label and set-arity
hypotheses. Formal closure and encoding obligations have separate local tickets.

No generated files or PDFs were changed. Real TeX validation is unavailable
because pdflatex is not on PATH. No remote synchronization was attempted.

**Done when:** The manuscript states the exact Tight equivalence and cites the full diagonal indexed-union argument without a circular encoding-closure premise.
