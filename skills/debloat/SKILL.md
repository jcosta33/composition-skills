---
name: debloat
description: Tighten prose without losing facts.
disable-model-invocation: true
---

# Debloat

Tighten documents, instructions and messages. Preserve every fact, binding rule and warning. Leave source code, commit messages and required repository forms alone.

1. Before editing, list every fact, rule, command, identifier, warning, and required heading the text
   carries.
2. Give each item one home. Cut duplicates, recaps, hedges, pleasantries, and sentences that change no
   action or decision.
3. If the text instructs an agent, cut advice that only repeats default behavior. Preserve binding requirements,
   including permissions, exceptions and acceptance conditions, even when they match a default. Write each remaining rule as "If C, do X" with no hedge, put the
   most important rules first, and flag rules that contradict each other or no longer match the code.
   If more than ten load-bearing rules remain, name the ones you would cut instead of cutting them.
4. Check the result against the list and restore anything missing, except the advice cut in step 3.
