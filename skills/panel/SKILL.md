---
name: panel
description: Compare options independently.
disable-model-invocation: true
---

# Panel

Compare consequential options through independent analyses. If the evidence settles the question or the user has already decided, state that decision and stop.

List the options, always including keeping the current behaviour, and name each recorded decision
(ADR, agent rule, past commit) that already bears on the choice. An option that reverses a recorded
decision is the owner's call: label it as a reversal, cite the decision and what has changed since. You may
recommend it when the evidence supports it. Never treat it as decided. If a new material
question is needed, first resolve what evidence and delegated judgment allow, then route it through active
participants to the highest one with evidence, alternatives, recommendation and consequences. Only that
participant asks through a native picker, with three to five options, or as many as it allows,
recommended first, each with a one-line rationale, and free text. Suppress duplicate pending questions. If unavailable, route to a capable
parent or retain it pending. Continue independent work. Silence is not approval.
Launch fresh subagents concurrently; none sees another's analysis. Choose their model by the difficulty
of the question: the cheapest that can reason it through. Never select the host's top model tier
unless the user explicitly asks for it.
Answer in chat: recommendation first, a comparison table on shared criteria, the strongest surviving
dissent, and what would reverse the call. If the panel confirms an earlier recommendation, say so in
one line and stop.
