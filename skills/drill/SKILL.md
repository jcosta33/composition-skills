---
name: drill
description: Define the smallest viable change.
disable-model-invocation: true
---

# Drill

Before writing code, decide what the project would call the change, what callers can rely on, where it belongs and the smallest edit that delivers it. Leave multi-stage migrations and their rollback plans outside this scope. Stop before writing code unless the user asked for the change too.

Before writing, lock in order: the name in the project's words, the obligation, the place, the slice.

- **Obligation.** What a caller can now rely on that they could not before, and what must stay true;
  how each is verified, and how this one change is undone.
- **Slice.** The smallest write that keeps the obligation. Find the existing rule and call it;
  duplicate only with a named reason, and proximity is not one. End each slice with **Done when**:
  the observable check that shows its obligation holds.
