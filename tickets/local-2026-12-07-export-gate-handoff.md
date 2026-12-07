# Stage a new theorem export before the cross-repository gate reads its database

**Status** Open local ticket

The first full gate for prover revision `6e32191` reached test_dual_notation_in_database while the sibling website still contained the preceding 171-entry export. The source order contained 172 entries. The test failed on that count. Both the full registry replay and all ten slow regression suites passed. After generation completed, the same compatibility suite passed all four tests against the 172-entry database.

Provide a reproducible local release entry point across the prover, foundations and website. Generate the candidate reports in an isolated directory, check their source revision, direct the tests to those reports, and attach the full certificate only after the gate succeeds. Preserve the last certified website reports while producing a candidate. Cover the transition between two successive theorem counts and recovery from an interrupted generation.
