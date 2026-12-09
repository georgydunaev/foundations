# Guide to `presentation.ML`

<!-- Documentation update: opencode-go/kimi-k3.1-pro (Capability Tier 2) -->

## Overview

`presentation.ML` is a design note written in SML-like mathematical pseudo-code. The whole file is enclosed in SML comments: its declarations describe a proposed class-theoretic language and are **not** executable Standard ML definitions or a proof kernel.

The background theory is Morse–Kelley (MK) class theory together with the draft's Tarski-style universe axioms. MK treats sets and proper classes as first-class objects and permits impredicative class comprehension. The universe axioms are additional strength; they are not part of the definition of MK itself.

The pseudo-code is preserved verbatim after the new documentation header. This guide explains its notation without silently turning the draft's ideas into verified theorems.

## Notation and Syntactic Categories

- `Var`, `Term`, `Fm`, and `Prf` stand for variables, class terms, formulas, and proof objects.
- `Bound Fm` is a formula together with binding information, as needed for class comprehension.
- `phi[t/x]` means substitution of `t` for `x` in `phi`. The source requires substitution to be free for the bound variable and leaves the associated binder rules implicit.
- `A C B` means that `A` is a subclass of `B`; it does not mean proper inclusion.
- Signatures such as `Term * Term -> Fm` describe notation for binary formula constructors, not necessarily ordinary SML function implementations.

## Constructors of Terms and Formulas

### `Sets : Term`

`Sets` denotes the universal class of sets, not the set of all SML terms. Membership `W in Sets` is used as a sethood side condition. In accordance with MK, a proper class is not a member of this universal class.

### `c : Term -> Term`

The source labels `c` **“super global choice”**. It is therefore a choice/descriptor operator on class terms, not a complement operator. Its signature alone does not specify a particular choice function or prove the required choice properties; those must come from the surrounding axioms.

### `Compr : Bound Fm -> Term`

`Compr` turns a bound formula into a class term, corresponding to notation such as `{x | phi}`. Binding records which variable is abstracted and prevents confusion between free and bound occurrences.

In MK, the comprehension formula may quantify over all classes, so this is **impredicative class comprehension**. Comprehension constructs a class; it does not by itself establish that the resulting class is a set. The source's membership rules consequently include the condition `W in Sets` where appropriate.

### Other Constructors

The draft also introduces variables, substitution, falsehood, propositional connectives, quantifiers, singleton and pair notation, power class, domain, range, union, intersection, membership, equality, function predicates, and universe predicates. These are syntactic forms. Their semantic meaning and proof rules must not be inferred solely from their SML-like types.

## Definitions

A generalized class comprehension is written

```text
{t | phi, x bound} = {z | exists x : t = z /\ phi}
```

with `z` fresh for `t` and `phi`. The source alternates between set-builder notation and `Class (...)`/`Compr` notation; these are explanatory presentations of bound syntax rather than competing executable implementations.

Definitions for domain, range, function application, replacement, products, and related operations are then built from comprehension. Some entries are alternatives or unfinished experiments, so later equations should not automatically be read as additional axioms.

## Morse–Kelley and Tarski's Axiom

The axiom section combines class extensionality, substitution of equals, class comprehension, and universe-related principles. The significant MK point is that formulas used for class comprehension are not restricted to NBG-style quantification over sets alone.

The Tarski-style part is expressed through `universe`, `SetUniverses`, and the axiom

```text
Sets C (union SetUniverses)
```

which says in the draft's notation that every set belongs to some set universe. The other universe clauses characterize the relevant closure and size properties. These statements are part of the pseudo-code being documented; this guide does not claim that the comment-only file mechanically proves them.

## Dunaev Tagged Pairs

Dunaev tagged ordered pairs are required when the components may be proper classes. A Kuratowski pair `{{A}, {A,B}}` would require its components to be set members and therefore cannot be used uncritically for proper classes.

The source's tagged pairing of classes uses complementary tags `1` and `0`:

```text
[A, B] := {(1,s) | (s sss A)} u {(0,s) | (s sss B)}
```

The reversed tag order for `B` is intentional in the original draft. Here `sss` is the source's semi-singleton-subset relation, introduced by `(s sss x) <-> (s C x) /\ (s ss)`.

The Ticket 7436 audit confirms that the historical pseudo-code contains no Kuratowski encoding `{{A}, {A,B}}`. Its round-bracket pairing axioms occur under the explicit heading `# Ordered pair of sets` and have sethood quantifiers such as `forall (a, b sets)`; those axioms must not be extrapolated to proper classes. Arbitrary-class pairing instead uses the displayed Dunaev form `[A, B]`, and the family product uses `(x |-> [F(x),G(x)])`. Neither construction inserts a possibly proper class into an outer Kuratowski pair.

The `(x,s)` graph pairs in `Lam` likewise do not pair `x` with the possibly proper class `t` directly: `t` is represented through its semi-singleton subsets `s`. This is a static audit of the preserved design sketch, not a new formal proof of the draft's pairing or projection axioms.

### Dunaev `Lam x.t`

`Lam x.t` is a **big lambda** or class-family constructor, not merely an ordinary SML function `fn x => t`. Its graph presentation is

```text
(Lam x.t) = {(x,s) | (s sss t)}
```

with `x` and the fresh variable `s` bound by the outer comprehension. The value associated with an index is represented through semi-singleton subsets, which lets the surrounding Dunaev encoding handle families whose values can be proper classes. The related application notation `F(x)` is defined using the union of the values selected at `x`.

Thus, the lambda notation and tagged-pair notation serve different roles: `Lam` forms a family/graph, while Dunaev tags encode ordered pairs of possibly proper classes.

## Complexity Annotations

The `compl. = n` comments are provisional **syntactic complexity weights**. The source proposes measuring a definition by the depth or number of constructors and connectives used to expand it. These numbers are not runtime costs, asymptotic complexity, proof lengths, or independent soundness guarantees.

Examples preserved in the pseudo-code include:

| Definition | Annotation |
| --- | ---: |
| Empty class `{ } = {x|Bot}` | 2 |
| Product `A x B` | 4 |
| `F relation` via `F C (V x V)` | 2 |
| Power class `pow B` | 2 |
| Domain `dom R` and range `ran R` | 3 |
| Expanded `Ran F` definitions | 4 |
| Inhabitedness `m inhabited` | 2 |

The file still contains a TODO asking how the measure should be defined. Consequently, no global weighting algorithm should be inferred from the examples, and alternative expansions of the same operation need not have the same annotation.

## Conclusion

Read `presentation.ML` as a historical mathematical design sketch: `Sets` supplies sethood, `c` is global choice, `Compr` forms MK classes from bound formulas, Dunaev `Lam` forms class-families, and `compl.` values are draft syntactic weights. Executable validation can check that the SML comments are well formed, but it cannot by itself certify the mathematical axioms or proofs sketched inside those comments.

## Executable Standard ML Architecture in `examples/mktd_foundations.ML` (Tickets 7486 & 7487)

Whereas `presentation.ML` is a preserved comment-only design note whose 10,460-byte historical suffix is kept byte-for-byte immutable, the executable Standard ML illustrations reside in `examples/mktd_foundations.ML` (run with Poly/ML; not a proof kernel, see its header).

### 1. Segregation of Morse-Kelley Class Primitives from Set-Level Operations (Ticket 7486)

In `examples/mktd_foundations.ML`, the module interface `signature MKTD_FOUNDATIONS` and implementation `structure MKTD_Foundations` segregate primitive Morse–Kelley class-theoretic syntax and judgements from derived set-level and model-theoretic operations:

- **Core Class & Formula AST Primitives**:
  - `class_term` constructors for universal class `Univ`, empty class `Empty`, class variables `Var`, Dunaev Tagged Ordered Pairs `TagPair`, guarded Kuratowski pairs `KuratowskiPair` (raising `ProperClassKuratowskiException` on proper classes), impredicative class comprehension `Compr`, and choice/definite descriptors `Tau`, `Epsilon`, `Iota`.
  - `fm` constructors for membership `In`, equality `Eq`, subclass `Subclass`, propositional connectives, quantifiers (`Forall`, `Exists`, `ExistsUnique`), sethood `IsSet`, and proper-class predicate `ProperClass`.
  - `thm` kernel sequent judgment wrapper isolating axiom schemas (`axiom_*`) and checked derivations (`prove_*`) from raw formula construction.
- **User-Level & Set-Theoretic Operations**:
  - Derived evaluators (`total_eval`, `guarded_eval`, `eval_family_value_at_arg`, `eval_relational_image`, `eval_class_lists_dunaev`), ordinal arithmetic (`eval_ord_add`, `eval_ord_mult`, `eval_ord_exp`), cumulative and constructible hierarchy stages (`eval_cumulative_level`, `eval_l_stage`), and forcing/large-cardinal evaluators are layered above the primitive AST and sethood guards without mutating kernel constructors.

### 2. Subgoal Unification Cache & Structural Lookup Discipline (Ticket 7487)

For deep proof-tree verification and repeated subgoal checks across `MKTD1-system` and `MKTD3-system`, structural equality and canonical term/formula indexing follow a pure SML'97 functional lookup discipline:

- **Canonical Structural Keys**: Formula codes (`godel_number_fm` / `FmCode`) and canonical pair-record lists (`encode_class_list_dunaev` over `TagPair`) provide deterministic structural keys for memoizing and discharging repeated subgoals without imperative pointer mutation.
- **Context-Hygiene Pre-Filtering**: Quantifier and binder rules (`eval_fm_ifv`, `eval_ctx_ifv`, `eval_ctx_ifv_quantifier_hygiene`) pre-compute free-variable membership over hypothesis contexts $\Gamma$ in a single structural pass, preventing redundant subgoal expansion when eigen-variable freshness $\neg \mathrm{Ctx.IFV}(x, \Gamma)$ is violated.
