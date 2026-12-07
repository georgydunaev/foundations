# Distinguish finite Cohen difference conditions from a dense subset

**Status** Implemented locally

**Priority** Medium

For cohen_family_poset(["a","b"], [0]), dense_cohen_difference("a","b",[0],P) returns two of the nine conditions. The condition assigning zero at both coordinates is maximal in information and has no refinement in that subset. Its upward closure meets every dense subset of the finite poset and evaluates both real names to the empty set. The helper’s docstring claims density and distinctness. In the infinite Cohen argument one can always use a fresh coordinate.

In the same example forcing_poset_check(P,G,[{P.one}]) reports is_m_generic_filter=True although it reports that the supplied set is not dense. Describe the finite difference operation accurately. Report meeting the supplied sets separately from being generic for a valid supplied dense family. Test the equal total assignment and an unequal total assignment.
