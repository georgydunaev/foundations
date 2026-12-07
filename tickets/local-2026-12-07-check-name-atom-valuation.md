# Make ground labels round-trip through the general forcing valuation

**Status** Open local ticket

**Priority** Medium

At `5f679dc`, val_G(canonical_check_name(7,0),[0]) returns frozenset({7}). For x=frozenset({7}) it returns frozenset({frozenset({7})}). For the one-condition poset with carrier {1}, val_G(generic_name(P),[1]) returns {{1}}, while the supplied filter is {1}. The recent Cohen-coordinate fix decodes that specific representation at its own entry point. The general valuation still sees the singleton wrapper.

Define the accepted ground objects explicitly. For supported Python atom labels, give them a distinct name representation or interpretation so that valuation of a check name gives the original object. Preserve actual singleton sets, ordinary recursively weighted forcing names, and the hereditarily finite set case. Verify the check-name identity and valuation of the generic name with both atom-labelled and set-labelled conditions.
