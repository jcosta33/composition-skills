# 0006: Fixes from the second audit

- `consult` covers choices that matter to the user. Routine, reversible choices within
  delegated work stay with the agent. Without this it clashed with the coordination skills.
- A Conductor or Orchestrator may step a child's model up one tier after a failure caused
  by capability, never to the top tier unless the user asks. This narrows
  [0004](0004-models-by-difficulty.md), which left a struggling child stuck.
- `panel` may recommend reversing a recorded decision when the evidence supports it. The
  owner still decides.
- `lead`, `conduct` and `orchestrate` keep every rule. Their end-of-turn checks moved
  near the top, unchanged, because a client may keep only the start of a long skill when
  it compacts a chat. The owner ruled out deleting hard rules, so nothing was trimmed.
