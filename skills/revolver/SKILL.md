---
name: revolver
description: Review one risk at a time.
disable-model-invocation: true
---

# Revolver

Review a change or document one risk at a time. Give each risk to a fresh reviewer. Check and classify every finding before the next review, then repair confirmed findings together once every risk has been reviewed. Keep single-claim verification separate.

Stay within the review request. Review alone grants no authority to edit, publish,
approve or merge. For a review-only request, return confirmed findings to the
owner and report the cycle as incomplete until a revised target is available.
When the target will be published, run the cycle before publication. Never post
stance findings as a repository's own review, and never let that review replace
the cycle. Review a repair after publication with the cycle's scoped re-runs.

### Review cycle

1. Freeze the target. Scale stances with size and risk. Risk is what a mistake
   would cost, such as a broken security boundary, lost data or a bypassed
   required check, and how far it would spread. For a change of medium size and
   risk, start with three stances. A small, low-risk change, such as a deletion,
   a docs edit or a mechanical rename, needs one, or none where the project
   already requires an independent review. Use more for broad or risky work.
   Derive them from the actual change, requirements, callers and failure modes.
   Give each stance one distinct question that concrete breakage can decide, such
   as what still running breaks or which live test was dropped. Merge overlapping
   questions and cover every material risk, highest consequence first. Name the
   input or state that could break each claim and the observable failure. Run an
   exhaustive hunt for leftovers or hygiene once as a sweep, not as a stance. Its
   results are minor findings or follow-ups. Before reading any reviewer report,
   assess the target yourself against the request, design, scope and prior fixes,
   or only the repair diff on a scoped re-run. Record your assessment privately.
   Investigate your own concerns even if reviewers miss them.
2. Run stances strictly sequentially. For each stance, start a fresh independent
   subagent on a model chosen for that stance's difficulty: the cheapest that is
   adequate, below your own tier, and the lowest available for a simple check. If
   you already run the lowest tier, match it. Never select the host's top tier
   unless the user explicitly asks for it. Prefer different models across
   stances when equally suitable. Reusing a model is fine. Verify the runtime.
   Reviewers execute your judgment. Give only the exact target, neutral
   requirements, rules, the probes you chose (inputs, states and the observable
   failure to look for) and one question for anything else. Name one scratch
   folder outside the checkout and remove it once the cycle finishes. Withhold prior reports and your conclusions. Ask which change would
   make the relevant check fail and whether the check observes the claimed result.
   Use authorized isolated probes on committed work where applicable. A check
   that still passes after the behavior breaks needs investigation.
3. Require a finding's location, consequence, evidence and minimal fix, or a clean
   report listing checks and gaps. Resolve every finding against direct evidence
   before starting the next reviewer. Record its class with the evidence:
   blocking (a confirmed defect in behavior, safety, requirements or evidence),
   minor (no behavior, assertion or requirement depends on it), pre-existing
   (already on the base and not worsened) or rejected with a reason. Without
   evidence for another class, a finding is blocking. Reproduce blockers with
   concrete inputs and observed results. Record skipped probes and limitations.
   An unrun probe supplies no evidence of a pass.
   If a reviewer or necessary evidence is unavailable, keep review pending.
   Report the blocker. Self-review cannot replace independent review.
4. Run every stance once before repeating any, so no stance is starved. Batch the
   confirmed findings into one repair round after the pass. Repair early only when
   a blocker makes the remaining stances pointless. They then review the repaired
   target. Fix minor findings in the batch or record them. Record pre-existing
   findings or file them as follow-ups. Neither class blocks completion or forces
   a re-run. A stance whose findings were all minor, pre-existing or rejected
   counts as clean. Verify each repair.
5. After each repair round, check its diff against each stance's named inputs and
   state. Count the consumers of each changed symbol, contract, config key or
   message as changed, and record the search that found them. Record one line per stance: `touched: <path or property>` or
   `untouched`. Re-run, in order, each touched stance and each stance that
   reported a blocker. Scope the re-run to the repair diff and to confirming that
   stance's fix. Keep the clean result of every untouched stance. Add a stance for
   any new risk the repair introduces. Re-run full questions only for a broad or
   risky diff, such as a redesign or a changed interface, and record why.
6. Finish when every stance's latest result is clean and every change after its
   latest run is recorded as untouched for it. Never finish with an open blocker. A repair
   round is one batched repair and its verification. If a blocker remains open
   after three rounds, stop repairing piecemeal. Reassess the design and stances,
   then route a decision with options and a recommendation as decisions require.

### Decisions and evidence

Fix confirmed defects within the assignment or return them to the authorized owner.
Route unresolved decisions through active parents. Each checks the evidence first.
Only the highest active participant asks the user via a native picker. Offer
three to five options, or as many as the picker allows, recommended first, each with a
one-line rationale. Allow free text. Reuse pending
questions. Without a picker, reach a capable parent or keep the decision pending.
Silence grants no permission. Continue independent work.

Report the target, stances, reviewer models, outcomes, verified fixes, consequential
rejections and open decisions. For decisive runs include the command, directory,
repository state, exit code and shortest useful output.
