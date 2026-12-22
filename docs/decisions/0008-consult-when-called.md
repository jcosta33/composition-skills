# 0008: Consult answers when the user calls it

The rewrite in [0005](0005-consult-before-choosing.md) covered only an agent about to ask
the user something. When the user called `consult` on an open question, the agent asked
the question again instead of settling it.

`consult` now depends on who starts it:

- The user calls it: the agent checks the evidence and gives a verdict with its reasons.
  It asks only for a missing fact or preference that the evidence cannot supply.
- An agent starts it: nothing changes. It asks unless only one answer is left.

A verdict is not permission in either case. A step that needs approval still waits for a
yes. The name stays.
