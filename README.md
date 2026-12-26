# Composition skills

Composition is a set of skills for directing coding agents, from one pull request to
several teams working in parallel. The same catalog has skills for designing,
comparing, reviewing and cleaning up work on your own.

**You’re the Composer.** You choose the outcome and where the work should stop.
Start with the smallest team that can get you there. A single pull request usually
needs only `/lead`.

You can direct **several Orchestrators**. Each Orchestrator coordinates
**several Conductors**, one per epic. Each Conductor directs **several Leads**,
one per PR or task.

![The Composer directs two Orchestrators for Access and Collaboration. Each coordinates two Conductors, who each direct two Leads.](docs/overview.svg)

An **epic** is a bundle of related specs.
Each card shows the role above an example session name. The tree branches in pairs
here. Use as many agents as the work needs.

## Install

Install the catalog globally or pick one skill.

```sh
npx skills add jcosta33/composition-skills -g
npx skills add jcosta33/composition-skills --skill lead -g
```

Run `npx skills update -g` later to get new versions. Start a skill by
name, such as `/lead` in Claude Code or `$lead` in Codex.

## Coordination · Where to start

| Scope | Start with | Example request |
| --- | --- | --- |
| One PR or task | [`/lead`](skills/lead/SKILL.md) | Add a Mute button to a thread. Test it and open a draft PR. |
| One epic | [`/conduct`](skills/conduct/SKILL.md) | Bring the mute control and alert filter specs together. Assign one Lead to test them together. |
| Several epics | [`/orchestrate`](skills/orchestrate/SKILL.md) | Coordinate comments and notifications. Agree on how mentions should behave in muted threads. |

The Notifications Conductor gives one Lead the mute control and another the
alert filter. The second Lead also checks that muting a thread stops alerts. The
Collaboration Orchestrator coordinates with the Comments Conductor to
resolve what happens when someone mentions a muted participant.

**Briefs travel down.** Give each participant an outcome, boundaries and a way to
tell when the job is done. Limits and permissions are copied word for word at every
level. **Questions travel up.** Each participant decides within their scope, using
evidence and an advisor when useful. Only the highest active participant brings
a remaining decision to you through a picker.

**Most of the time, coordinators wait.** Leads run the checks. A Lead fixing a
failing test keeps it local. A change that affects both Leads goes to their
Conductor. The Orchestrator gets involved when it affects another epic.
Routine progress stays available in the session or project record.

## Inside a Lead’s task

1. **Design and direct.** The Lead chooses the approach, gives a helper precise
   edits and reads the resulting diff. Helpers work inside the task.
2. **Review one risk at a time.** For a typical change, choose about three distinct
   questions. For muting, check per-user isolation, alert delivery and keyboard access.
   Use one fresh reviewer at a time and run every question once before repeating
   any. Repair confirmed findings together, then recheck only the questions the
   repair could affect. Adjust the count to the change. This happens on the
   committed head before anything is published.
3. **Verify the behavior.** Run automated checks and exercise the change manually.
   Mute one thread, then reply from another account. Confirm that the reply
   stays visible and alerts still arrive for other threads.
4. **Deliver as agreed.** Publish only after the stance review is finished. The
   repository's own review and CI follow and never replace it. Stance findings are
   never posted as that review. The endpoint might be a verified local change, a
   draft PR or a merge. The project decides which approvals count. Completing the review
   cycle alone grants no permission to merge.

<details>
<summary>How assignments, sessions and subagents work</summary>

Only the coordination skills accept an `Assignment brief` naming the exact receiving
skill. An ordinary coding request leaves the role unassigned. `consult` can start on
its own before an agent asks you to choose or chooses for you. Call it yourself to get a verdict. Invoke all other workflows by name.

Each participant's model follows the difficulty of its task. The host's top model
tier is used only when you ask for it. An agent that gets stuck keeps its model and
asks a stronger one for advice.

Conductors and Leads can use standalone sessions or subagents. Parents
and children need two-way communication and enough nesting depth for the Lead
to launch implementation and review helpers. When several arrangements
qualify, the highest active participant asks you once through a picker and passes
your choice down the tree.

A standalone Lead might start as `Lead · EPIC-42 · Mute threads`. When the PR
opens, the title becomes `Lead · EPIC-42 · #318: Add thread muting`. Under a
visible `Conductor · EPIC-42 · Notifications`, the same Lead can use
`Lead · #318: Add thread muting`. Omit the epic ID when there isn't one.

Each wait has an owner and a way to resume. A missed result calls for checking
that assignment. Quiet work needs no status rounds.

Where archiving is available, the highest active participant asks before
archiving completed sessions. The exception is a Lead whose PR has merged and whose
cleanup is done. The agent that started it closes it without asking.

</details>

## Other workflows

Use these independently, even when you're working alone.

| Purpose | Skills |
| --- | --- |
| Reasoning | [dissect](skills/dissect/SKILL.md) traces a code path end to end. [consult](skills/consult/SKILL.md) settles a question from the evidence when you call it. Before an agent asks you to choose, it checks whether the evidence already leaves one answer. It never stands in for your permission. |
| Review | [panel](skills/panel/SKILL.md) compares options independently. [revolver](skills/revolver/SKILL.md) reviews one risk at a time using the cycle above. |
| Design and improvement | [drill](skills/drill/SKILL.md) defines the smallest viable change. [debloat](skills/debloat/SKILL.md) tightens prose. [despaghettify](skills/despaghettify/SKILL.md) untangles code while preserving behavior. |

## Verify

Run `python3 tests/check_catalog.py` for structural and isolated-copy checks. Use the
[coordination scenarios](evals/coordination.md) to check behavior in a client.
See the [decisions](docs/decisions),
[historical archive](history/README.md) and [license](LICENSE).

## Related projects

Each project works independently. For claim verification use
[`yousure`](https://github.com/jcosta33/jam-skills/tree/main/skills/yousure) in Jam.

| Project | Use | Install |
| --- | --- | --- |
| [jam-skills](https://github.com/jcosta33/jam-skills) | Short conversational tasks such as judging a proposal or reporting progress. | `npx skills add jcosta33/jam-skills -g` |
| [corpus-skills](https://github.com/jcosta33/corpus-skills) | Durable Markdown specs, audits, research and epics. | `npx skills add jcosta33/corpus-skills -g` |
| [tracks-cli](https://github.com/jcosta33/tracks-cli) | A CLI that takes a change from an isolated Git worktree through review to merge. | [Build from source](https://github.com/jcosta33/tracks-cli#build-and-set-up) |
