# Preserve singleton-valued coordinates when reading a Cohen name

**Status** Implemented locally

**Priority** High

Reproduced at foundations `13c720f`.

Take z = frozenset(), o = frozenset({z}), and a one-condition filter {p}. For each i in (z,o), build the name mk_name([(canonical_check_name(i,p),p)]). val_G distinguishes {z} and {o}, while evaluate_cohen_real returns {z} for both inputs. Its final singleton unwrapping confuses a genuine singleton with the wrapper around an atomic Python label.

Specify separate encodings for atomic coordinate labels and mathematical sets. Preserve both existing integer-coordinate examples and round trips for z, o, and nested singleton coordinates. Verify that distinctness checks see distinct evaluated coordinates.
