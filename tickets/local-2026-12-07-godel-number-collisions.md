# Make formula Gödel numbers injective

**Status** Implemented locally

**Priority** High

At foundations `7c9efac`, godel_number_formula(("in","abcdef","x")) and godel_number_formula(("in","fbcdea","x")) both return 289060161. The identifier encoder recycles weights every five letters. The fallback 999 also maps unsupported formula constructors to the same successful-looking code.

Choose a uniquely decodable encoding of constructors, argument boundaries, and variable names. Preserve the documented truth codes 0 and 1. Specify the supported grammar and aliases, reject malformed input, and verify round trips or injectivity over generated formulas and Unicode variable names.
