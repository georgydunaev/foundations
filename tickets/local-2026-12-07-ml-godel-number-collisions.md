# Distinguish Standard ML formula codes from finite hashes

**Status** Open local ticket

**Priority** Medium

Reviewed at foundations `7866a81`.

In examples/mktd_foundations.ML, hash_string "Aa" = hash_string "BB" = 112. Both godel_number_fm (In (Var "Aa", Empty)) and godel_number_fm (In (Var "BB", Empty)) therefore evaluate to 1142. A fixed-size modulo-1000 identifier space and linear constructor encodings cannot distinguish the full syntax.

Specify whether this example requires a real Gödel numbering. Provide an injective unbounded encoding and constructor/identifier tests if it does. If the example only needs a sample checksum, name and document that restriction, remove claims of unique coding, and test that consumers do not infer syntax equality from a hash.
