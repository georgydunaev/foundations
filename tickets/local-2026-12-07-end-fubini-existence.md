# Require the outer ends in the Fubini interchange statement

**Status** Implemented locally

**Priority** High

Reviewed at foundations `bb1f9c7`.

The “Ends, Coends” subsection of `category_theory_topics/category_theory_topics.tex` asserts the three displayed isomorphisms when the inner ends exist. Take both index categories to be discrete copies of the natural numbers, and take values in FinSet. At (i,j) put a two-element set on the diagonal and a singleton elsewhere. On a discrete category these ends are products. Every row product and every column product exists in FinSet and has two elements. An outer product would have to represent all binary sequences: maps from a singleton would already form an infinite set. No such finite object exists. Thus both families of inner ends can exist while none of the three displayed outer or combined objects exists.

State a sufficient hypothesis, e.g. small index categories and all required small limits (dually colimits). Alternatively state the precise conditional existence theorem via wedges. Include the diagonal example showing why the inner hypothesis alone is insufficient. Verify the dual example using a singleton on the diagonal and an empty set off it.

The supplementary book now gives the hypothesis and counterexample. [Birgit Richter, From Categories to Homotopy Theory, section on ends](https://www.math.uni-hamburg.de/personen/richter/bookdraft.pdf#page=80)
