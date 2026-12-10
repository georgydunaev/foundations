# Assemble the recursion graph on the class of all ordinals

**Status** Completed in MKTD1

Parent #8159. With existence on every set ordinal, the remaining task is to assemble the global class function. Use the existing comprehension or union defining TransfiniteRec(G). For each ordinal A, an approximation on its successor supplies the pair at A. For any two contributing graphs whose domains contain A, `thm_approx_coherence_on_overlap` gives agreement of their values. Use purity to transfer value agreement to the represented tagged pairs.

Prove the global graph is a class function with domain On. Identify its restriction at A with the set approximation on A, derive the recursion equation, and use `thm_recursion_graph_unique` for uniqueness. Check that the release statement has only the total-generator hypotheses and that the graph uses the kernel's marker-pair encoding.

MKTD1 now proves `thm_transfinite_recursion` in `program/types/limit_recursion_approximation.ML`. The construction takes the value at each ordinal from a successor-domain approximation. Coherence identifies restrictions of the resulting graph, and `thm_recursion_graph_unique` supplies uniqueness. The exported statement uses `def_recursion_solution` and assumes only a class function with domain V.
