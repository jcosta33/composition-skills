# 0009: One Lead, one change

Two Conductors gave Leads whose PRs had merged the next problem instead of starting fresh
ones. One explained that when another session's message woke it, the app would not start a
session without the user's click, so it reused open Leads. The reused Leads also kept
their old model, so no model was chosen for the new task.

The rule for fresh Leads already existed, but as one line late in each skill, and nothing
covered a launch that needs a click. Now:

- `conduct` and `orchestrate` state the rule near the top, where it survives compaction.
- A launch that needs approval stays pending. The user gets one grouped request that names
  the model for each launch, and independent work continues.
- `lead` declines a second change from its parent.
- Only an explicit user request overrides this.

The owner also approved closing finished Leads without asking. The parent that launched a
Lead archives it once its PR is merged, its cleanup is done and nothing is pending.
Conductors, Leads without a merged PR and Leads the user started directly still need
consent. Archiving keeps the history.
