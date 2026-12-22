# 0006: Fixes from the second audit

- `consult` covers choices that matter to the user. Routine, reversible choices within
  delegated work stay with the agent. Without this it clashed with the coordination skills.
- "Never promote on failure" stands. A stuck Lead, Conductor or Orchestrator keeps its
  model and session and asks an advisor on a higher tier one focused question. Changing the
  model mid-task usually loses the prompt cache. The advisor is never the top tier
  unless the user asks. It only advises and never counts as a review.
- `panel` may recommend reversing a recorded decision when the evidence supports it. The
  owner still decides.
- `lead`, `conduct` and `orchestrate` keep every rule. Their end-of-turn checks moved
  near the top, unchanged, because a client may keep only the start of a long skill when
  it compacts a chat. The owner ruled out deleting hard rules, so nothing was trimmed.
