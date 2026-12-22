# 0004: Models follow task difficulty

No skill selects the host's top model tier for any role unless the user explicitly
asks for it. Each parent chooses a model for each child by the difficulty of that
child's task and names it in the brief. One flat choice for every child is wrong.

This replaces the rule that every Lead runs exactly one tier below the top. That
rule was a flat choice, and it left a Lead pending when the user invoked it directly
on another model. A direct invocation now accepts the user's choice. An assigned
Lead still verifies its runtime against the brief. Helpers stay below the Lead's
tier as [0003](0003-cheap-hands.md) decided, or match it when the Lead already
runs the lowest tier.

[0001](0001-workflow-catalog.md) recorded eleven skills. The catalog has ten since
`bulletproof` moved to jam-skills as `yousure`.
