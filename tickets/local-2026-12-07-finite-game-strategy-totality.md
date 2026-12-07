# Require legal responses on every reachable opponent branch

**Status** Implemented locally

**Priority** High

Reproduced at foundations `53b9f2f`.

In `foundations/classes.py`, use the terminal plays (0,0,0) and (0,1,0), with only (0,0,0) in the payoff. Give player I the entries () ↦ 0 and (0,0) ↦ 0. The checker returns True. Player II can choose 1 after the opening move. Player I then has no move specified at (0,1), and the only continuation loses. The implementation excludes that branch from its list of consistent plays.

Construct the prefix tree of the supplied terminal plays. At each reachable node belonging to the candidate player require one legal move. At an opponent node visit every legal continuation. Evaluate the payoff at each reachable terminal. Cover missing, conflicting and illegal moves for both players and a winning strategy on a complete finite tree. State the finite horizon in results used by the determinacy examples.

The finite checker now visits every reachable opponent continuation. Tests cover both players, conflicting and missing moves, illegal replies, and the empty terminal position. The example result records its finite horizon.
