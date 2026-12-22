# 0005: Consult before choosing

`settle` is now `consult`, and it can start on its own before an agent asks the user to
choose or chooses for them. The old name told the agent to close the question. The new
one leaves the decision with its owner.

Agents always see a skill's description but may never open its body, so the description
itself says the skill never stands in for permission. An agent skips the question only
when a fact, a project rule or an earlier decision by the user rules out every other
option. It always asks about permission, steps that are hard to undo, spending, goal or
scope changes, taste and reversing the user's decisions. This costs a few more questions.

A question offers three to five options, or as many as the picker allows, with a
recommendation and a rationale for each. Skills that may need to ask keep a short version,
because each must work when installed alone. A client decides when to load a skill, so an
automatic start is likely but not guaranteed. This updates the explicit-only rule in
[0001](0001-workflow-catalog.md).
