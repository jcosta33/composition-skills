# 0003: Authors and reviewers are cheap hands

> Updated by [0004](0004-models-by-difficulty.md): model choice follows task difficulty.

The Lead decides the design, the stances and which findings matter. Implementation
and review subagents execute that judgment, so they run on the cheapest model that
can do the task: the lowest available for simple or mechanical work, and never the
Lead's tier or higher. A step up of one tier follows only a failure caused by
capability. Because reviewers execute, the Lead's stance brief names the probes.

Repairs, including review and CI fixes, go to an implementation subagent after the
Lead approves them. Stance count scales with risk as well as size. Briefs name a
scratch folder that the Lead removes at closure, and authors account for every
removed or rewritten test case.

Motivation: a CI change whose author silently dropped live tests three times, and a
review cycle whose cost came from running full-capability models as executors.
