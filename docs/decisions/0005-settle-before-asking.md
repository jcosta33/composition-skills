# 0005: Settle before asking

`settle` can now start on its own, before an agent asks the user anything. It checks
the evidence first and asks only when no choice is obvious and essentially inevitable.
A question offers three to five options, or as many as the picker allows, with a
recommendation and a rationale for each.

One skill owns these rules so ordinary chats can follow them too. Skills that may need
to ask keep a short version, because each skill must work when installed alone. A client
decides when to load a skill, so an automatic start is likely but not guaranteed.
This updates the explicit-only rule in [0001](0001-workflow-catalog.md) for `settle`.
