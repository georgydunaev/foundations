# Specify the universe and size condition for the sheafification paragraph

**Status** Implemented locally

**Priority** Medium

Reviewed at foundations `bb1f9c7`.

The “Grothendieck Sites” subsection defines an arbitrary category C and then concludes that its Set-valued sheaves form a Grothendieck topos. The size of the site matters. In a fixed universe take the discrete category on all its ordinals with only the maximal sieve covering. Every presheaf is a sheaf. A transformation from constant 1 to constant 2 can choose either value independently at every ordinal. Already the characteristic transformations of singleton ordinals give a proper class of distinct arrows, so this sheaf category is not locally small in the stated universe.

Assume a small site in a fixed universe for the plus construction and the Grothendieck-topos conclusion, or supply an applicable small presentation and justify the reduction. Explain where matching families and covering sieves form sets. Retain the large discrete example as the size boundary. This concerns the sheafification subsection; the existing Kan extension ticket concerns different (co)limits.

The supplementary book now gives the hypothesis and counterexample. [The Stacks Project, Sites and Sheaves](https://stacks.math.columbia.edu/tag/00UZ)
