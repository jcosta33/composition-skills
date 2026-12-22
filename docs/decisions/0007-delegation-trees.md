# 0007: What the research says about delegation trees

Four rules were added to `orchestrate`, `conduct` and `lead`. No existing rule was removed or
reworded. Most sources are preprints, and the changed skills have not been tested.

## Added

| Rule | Where | Evidence |
| --- | --- | --- |
| Split by dependency, not size. Add children only while the parent can read and integrate their work. | `orchestrate`, `conduct` | Measured: 1, 2, 3, 4. Vendor advice: 10 |
| Settle the interface before parallel work starts. When it changes, state the old form, the new form and what callers must change. | `orchestrate`, `conduct` | Measured: 3, 5 |
| Copy limits, holds and permissions down word for word. | All three | Measured: 6, 7. Applying it to coding briefs is our inference. |
| Write reports from the record, never from the last summary. | All three | Measured: 8. Applying it to status reports is our inference. |
| Reports name departures from the brief. | All three | Practitioner experience: 9 |

## Sources

1. [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296), v3, April 2026.
   260 configurations. Results against a single agent ran from +80.8% on work that splits cleanly
   to -70.0% on sequential planning.
2. [When Are Parallel Subagents Effective for Coding?](https://arxiv.org/abs/2611.33893), November
   2026. Parallel subagents raised hidden-test pass rates by about 1 to 5 points at up to 3.8 times
   the cost. The gain shrank with newer models. Most comparisons rest on one to three runs.
3. [CooperBench](https://arxiv.org/abs/2601.13295), 2026. On 46 coding tasks success fell from 68.6%
   with two agents to 46.5% with three and 30.0% with four. A plan in the first message went with
   fewer merge conflicts, 29.4% against 51.5%, though messages did not raise overall success.
   These were peers with no parent, on older models.
4. [Effective Strategies for Asynchronous Software Engineering Agents](https://arxiv.org/abs/2603.21489),
   2026. A manager with engineers in separate worktrees beat one agent, 59.1% against 53.1% with
   Claude Sonnet 4.5 on Commit0-Lite. Two to four engineers helped and eight did worse. It cost
   more and was not much faster.
5. [Passes Alone, Fails Together](https://arxiv.org/abs/2609.25396), September 2026. On Django tasks
   built to conflict, 105 of 108 runs failed after merging. A short, exact description of the
   other change fixed 89. Among 417 real pull request pairs almost none conflicted, so this is a
   severe but probably uncommon failure.
6. [Facts Without Rules](https://arxiv.org/abs/2608.29028), August 2026. A 25-word limit on handoffs
   kept nearly all facts but only about 57% of the markers saying how they may be used. Vague
   wording leaked in 73% and 50% of cases on two models. Explicit limits kept leaks under 15%.
   Synthetic privacy scenarios.
7. [Lost Between Agents](https://arxiv.org/abs/2612.21020), December 2026. Repeated relay lowered the
   final agent's accuracy, and restoring changed constraints raised it. We could read only part of
   the paper, so no figures are quoted.
8. [Agents Cannot Hand Over What They Have Not Yet Understood](https://arxiv.org/abs/2611.18642),
   November 2026. Over eight handoffs, notes written from the full record scored 4.16 of 5, against
   3.77 for notes built on the previous note. Small synthetic worlds, one author.
9. [Towards self-driving codebases](https://cursor.com/blog/self-driving-codebases), Cursor, 2026.
   Each worker's handoff carries findings, concerns and deviations. A vendor's account of its own
   system, not a controlled test.
10. [Agent teams](https://code.claude.com/docs/en/agent-teams), Claude Code documentation. Prefers one
   session or subagents for sequential work, edits to the same file or many dependencies. Advice, not
   a measurement.

## Considered and left out

- **A fixed report template.** [A preregistered study](https://arxiv.org/abs/2612.04274) of over
  8,000 workflows found that no effect of handoff format held up across task sets.
- **More layers.** [Recursive Agent Optimization](https://arxiv.org/abs/2605.06639) gained from depth
  on tasks made of similar parts, with a model trained for it, and was about 18 times slower where
  steps were sequential. That does not justify a deeper tree here.
- **Direct chat between siblings.** In CooperBench it did not raise success. Decisions keep going
  through the parent.
- **Letting the Lead edit code.** [Delegent](https://arxiv.org/abs/2611.33098) had the strong model
  make the edits and a cheap one investigate and run tests. On DeepSWE cost fell to 38% with no loss
  in solved tasks. That is the reverse of the Lead's split and would break its rule never to edit
  production files, so nothing changed. The owner may want to weigh it.
