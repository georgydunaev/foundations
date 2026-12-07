# Validate formulas consistently in the finite forcing experiment

**Status** Implemented locally

**Priority** High

Reviewed at foundations `2bd760b`.

For the one-condition poset with top 0, take G = {0} and the generic-filter sample [{0}]. With an empty names environment, `verify_truth_lemma(G, poset, ("unsupported", "x"), {}, sample)` reports satisfaction, witnessing condition 0, and a passing truth lemma. With ("eq", "u", "v") the satisfaction side equates two missing lookups, while the forcing side compares the two literal strings and returns false. Neither call interprets a well-scoped atomic formula.

Give `forces` and `verify_truth_lemma` a shared finite atomic-formula evaluator with a documented operand convention. Report unsupported operators, incorrect arity and unbound names before comparing truth values. Test both predicates on well-formed equality and membership, including false examples, and on the two malformed examples above. Apply the same validation when the optional filter sample is omitted.

Both paths now validate and evaluate the same two atomic forms. The regression suite checks positive and negative outcomes, malformed inputs and omitted samples.
