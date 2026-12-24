# What `positive_foundations.v` defines

## Inductive `Ens` W-type Encoding

The file defines an inductive type `Ens` with a single constructor `sup` that takes a type `A` and a function `f` from `A` to `Ens`, and returns an `Ens`.

## Pair Definition

The `Pair` definition uses `sup bool` to enumerate `A` and `B`. It therefore
represents the unordered pair `{A,B}` under extensional equality. An ordered
pair requires an additional encoding; the identifier `Pair` alone does not
provide ordered projections.

## Equality of Sets

`EQ` recursively defines a proposition expressing extensional equality:
each represented member on either side has an equal member on the other.
Its result type is `Prop`; this is not a claimed decision procedure.

## Membership

`IN` defines a membership proposition by existence of an extensionally equal
member in the represented family. It does not compute a Boolean membership
test.

## Sound Predicates

`SoundPred` and `SoundPredOf` express the condition that a predicate respects
the chosen equality relation. Establishing that condition requires a proof;
the definitions do not enforce it automatically.

## Transitivity and Symmetry of Equality

The source contains proof definitions `EQ_tran` and `EQ_sym` for transitivity
and symmetry. These observations describe the source, not a fresh Coq replay
or a certification of the entire experimental file.

