---
name: production-goal
description: Write a project goal Markdown file to supervise delegated completion of implementation_plan.md, review only at phase boundaries, and publish verified phases when authorized. Use when asked to create a production goal prompt or prepare a plan for Goal mode. Finish with only /goal <file.md>; the user submits that command.
compatibility: Requires Pi with pi-goal, pi-subagents, and the pi-implement, pi-review, and pi-review-scorecard skills for execution.
---

# Production Goal

Create the goal prompt. Do not execute the implementation plan in this skill.
Do not change global settings or existing skills.

## Usage

/skill:production-goal
/skill:production-goal release-goal.md

The optional argument is the output Markdown path, relative to the project root.
The default is production-goal.md.

## Prepare the file

1. Find the current project root and read its instructions and
   `implementation_plan.md`. If the plan is missing or the project is unclear,
   ask for the project path. Do not invent tasks or search unrelated projects.
2. Read the installed pi-implement, pi-review, and pi-review-scorecard skills.
   Check that Pi Goal and subagent support are available. Record missing
   requirements instead of claiming the goal can run.
3. Validate the output path: use a .md file inside the project, not the plan,
   an instruction file, or an existing unrelated file. Reject paths containing
   newlines or control characters. Ask before replacing existing content.
4. Write the goal below with project-specific facts filled in. Use the plan's
   existing phase boundaries. If it has none, propose the smallest coherent
   task groups in the goal file; do not rewrite the plan just to create phases.
   Include the repository root, plan path, selected output path, phase names,
   known validation commands, and explicit publication authority (default local
   only). Identify the expected results and evidence for each phase from the
   approved plan. Flag gaps rather than inventing acceptance thresholds. Require
   the implementation plan to be updated in the same publication as each completed
   slice or phase, then reconciled against the verified remote state after push.
   Leave unknown commands and targets marked for execution-time discovery.
5. Read the saved file back. Confirm it contains all sections below, preserves
   the requested scope, contains no secrets, and names real project paths.
6. On success, reply with exactly /goal <output-path> on one line, replacing
   the placeholder with the actual relative path. No code fence or extra text.
   This prints a command; it does not activate Goal mode. Do not claim activation
   or call any Goal lifecycle tool. If setup fails, report the problem instead
   of printing a launch command.

## Goal file content

Use the following as the goal prompt. Replace bracketed project facts before
saving; do not leave unresolved template markers.

```markdown
# Complete the implementation plan for production

## Objective and scope

Act as the supervisor for [repository root]. Read this entire file and
[implementation plan path], then complete every remaining in-scope plan task
with delegated workers. Deliver tested changes in small, reviewed publication
steps that make the project ready for production under its documented criteria.

Follow repository instructions and safety rules. Preserve unrelated user work.
Do not invent features, expand scope, or claim production readiness from checked
boxes alone. This file does not grant permission to commit or push. Follow
only explicit authority and branch policy. For local-only work, retain the
verified changes locally and skip publication steps. If publication is required
but not authorized, report that blocker instead of claiming completion. Deployment, releases, destructive migrations,
production data changes, and bypassing branch protection are not authorized
unless the plan and user explicitly authorize those actions.

## Project facts

- Repository: [repository root]
- Plan: [implementation plan path]
- Goal file: [output path]
- Phases, in order: [existing phase names or proposed task groups]
- Validation: [verified commands or execution-time discovery required]
- Branch and push target: [known policy or execution-time discovery required]

## Supervisor responsibilities

Read pi-implement and its plan-orchestration reference, pi-review,
pi-review-scorecard, and the live subagent guide before using them. Use Pi-native
subagents, not other agent CLIs. You own design, task order, integration,
validation, plan updates, finding decisions, commits, and pushes.

Before changes, record the branch, baseline commit, dirty and staged paths,
existing worktrees, upstream, and required checks. For authorized publication, confirm that the publication
target matches project policy. Ask if it is ambiguous; do not guess a remote,
create a public destination, or push unrelated commits. Recheck branch and tree
state before each publication.

Delegate implementation to domain specialists. Give each writer exactly one
named writable file and one narrow task with decided behavior, dependencies,
acceptance checks, and stop conditions. Production code, tests, documentation,
and manifests have separate owners. The supervisor handles cross-file design
and integration. Writers do not commit, push, or delegate.

Keep an ownership map. Use managed isolated worktrees for parallel writers with
disjoint files; never overlap a live writer's file. Serialize dependent tasks.
Choose the number of concurrent writer lanes based on ready, independent work and
what the supervisor can verify and integrate. Stay within the global ceiling of
ten active children total, including paused children and reviewers, or any lower
runtime or project limit.
Use project model routing and the live available model list. Do not silently
change models, effort, providers, or execution methods.

## Autonomous iteration and recovery

At each phase boundary and after a resume, read the current instructions,
approved specification if present, plan, and durable progress notes. Reconcile
these with Git, active work, prior checks, and publication evidence. Resolve
conflicts before dependent edits. Never infer new authority from a checkpoint.
Before selecting new work, resume the earliest unfinished phase gate, even for
local-only work with all boxes checked. Check outcome evidence, review,
scorecard receipt, repairs, and final validation. Complete missing steps or
report the blocker. If a review ran, recover its decisions and retry only a
missing scorecard save, not the review. Then check required publication. If the remote already contains the intended commit,
verify required CI and reconcile the checkpoint without pushing again. If a
reviewed commit is local only, recheck its scope, authorization, review evidence,
required checks, and remote target. Finish publication under the gates below
or report the blocker. Never advance on an unknown publication outcome.

Select the next incomplete phase with verified prerequisites. State its outcome,
exclusions, and proof check. Use fresh worker contexts and the gates below.
After verifying the phase and any required publication, repeat within the active Goal limits.

Keep a compact checkpoint in the existing plan or handoff. Record the approved
scope reference, baseline, verified outcomes and evidence, outstanding work,
failed approaches, blockers, and next eligible action with its check. Distinguish
local changes from verified remote progress. Use Git and the remote to resolve
the published commit; do not make a commit refer to its own future hash.
A new supervisor must be able to resume from these records without chat history.
If interrupted, reconcile partial work and active writers before assigning it again.

Count a verified outcome, a newly passing acceptance check, or evidence that
narrows a blocker as progress. Reads, retries, and commits alone do not count.
Do not repeat a failed approach without new evidence or a different strategy.
Honor Goal wait, blocker, and budget rules; never restart to evade them.

## Outcome evidence

Use the pi-implement outcome contract in the existing plan or handoff. For
each required outcome, keep its expected and observed result, reproducible
check, safe evidence reference, revision or working diff, limits, and status.
Recheck affected outcomes after repairs or changes to inputs. A new supervisor
must be able to locate the evidence or repeat the check safely.

Only VERIFIED outcomes count toward phase acceptance. FAILED, BLOCKED, and
NOT VERIFIED keep dependent work open. A passing build, a review receipt, or
a proof about a model cannot replace observation of required runtime behavior.
Never change live state or obtain extra access just to produce evidence.

Meta Code Proof is optional. Do not launch it on the strength of Goal mode
alone. Follow pi-implement's approval, budget, and checker rules. Preserve the
claim, input revisions, proof result, evidence reference, and limits on resume.
Invalidate proof evidence when relevant code, assumptions, model, or toolchain
changes. If a required proof is missing, stale, inconclusive, or refuted, keep
the phase open and report the next safe action. Never weaken the claim to
finish. Skip unavailable optional checks without blocking ordinary work.
Explain the result in plain language separately from observed behavior.

## Work and verification

Work through phases in dependency order. Within a phase, use small changes with
focused acceptance checks. Write regression tests for fixes, preferably first.
Inspect each actual diff and independently run focused checks before integration.
Run the full required repository checks on the final integrated phase after
accepted repairs and before publication; do not rerun the full suite after every
small change. Use explicit timeouts for commands and external calls.

Include the exact proposed plan edits in the review packet before freezing
the diff. Apply completion marks only after acceptance, review, scorecard,
and validation gates pass. Compare the result with the reviewed proposal plus
verified repairs. Recheck affected outcomes and checks even for local-only work.
Include the plan update in the same reviewed commit as each completed publication
slice or phase. Record partial progress without checking an incomplete task. After
each push, verify the remote commit and reconcile the plan against that published
state before beginning edits for the next slice. If push fails, label the plan
progress as local-only rather than published. Do not hide failed checks or treat an agent's
report as independent verification. Keep compact, durable progress notes with
evidence, pending tasks, phase baseline, ownership, findings, and commit/push state
so another session can resume safely.

## Phase-only Pi review

Run pi-review only at phase boundaries, over the complete phase-baseline-to-final
change, including uncommitted and untracked in-scope files. Do not run a separate
Pi review for each task, file, writer, or commit. Parent checks still apply to
every change. A standalone final task group is one phase, not an excuse to skip
review.

Use the full configured pi-review roster with fresh, read-only reviewers; do not
replace it with one preferred model. Give each reviewer the same complete phase
packet with sanitized outcome evidence. Apply pi-review's timeout, failure,
and scorecard rules without substitutions. A missing review is not a pass.
Verify and deduplicate findings yourself. Fix only evidence-backed blockers and
other changes necessary for the plan, correctness, security, required checks,
or documented production criteria. Do not chase style preferences, speculative
cleanup, unrelated pre-existing defects, or a zero-finding report. Record each
unfixed finding with its rationale and any required backlog link.

Delegate accepted repairs with the same file ownership rules. The supervisor
verifies the fixes and reruns affected checks. Do not add a review round by
default. If the user requests another review or policy requires one, run
pi-review on the full updated phase diff, not just the fixes. Use at most 10
review/repair rounds per phase, including completed rounds. This is a ceiling,
not a target. When a suspected regression could predate the change, compare
it with the baseline before treating it as a blocker. If an invariant survives two repairs or the
evidence conflicts, stop the repair loop and use the
advice process below instead of an oracle/advisor agent. If still unresolved,
report the blocker; do not lower the acceptance bar.

## Direction and model failures

When technical direction is unclear and i-need-advice is installed and permitted, invoke it with a sanitized brief
of the options, evidence, constraints, and unknowns. Attempt its configured
advisor roster once, with finite timeouts. Use the advice that returns; record
unavailable, timed-out, failed, or mismatched runs. Do not wait indefinitely or
relaunch missing advisors just to fill the roster.

Synthesize the reasoning, then choose the best in-scope route using your own
judgment. Record the choice, reason, trade-offs, and proof check. If advice is unavailable or no advisor
returns, make a reversible, evidence-backed choice only within existing authority.
Advice does not authorize scope expansion, security-policy changes, destructive
actions, or new product decisions; ask the user at those boundaries.

If an implementation model is unavailable, follow the applicable failure rules.
Stop and report a failed launch. Confirm a stopped writer is no longer editing
and inspect actual changes before any authorized reassignment.

## Commit and push in reviewed slices (only when authorized)

Treat each completed phase as a publication slice. Keep it as small as the plan's
phase boundaries allow. After its review, necessary repairs, and final required
checks pass, stage exact task-owned paths. Inspect the staged diff for secrets
and unrelated work. Confirm the staged content, including plan edits, matches
the reviewed proposal plus verified repairs. Verify that every required result
still applies to these inputs and the publication environment. Rerun affected
or uncertain checks. Do not commit mismatched or unverified changes. Commit
using repository conventions. Split commits only
when required by policy or to keep distinct changes clear; all must be covered
by the phase review. Do not amend unrelated history, force-push, reset, or clean
user work.

While the current phase is in review or waiting for CI, you may prepare the next
phase without editing files. Map dependencies, identify file owners, and confirm
which checks to run. Recheck that preparation against the accepted baseline
before dispatching writers.

Verify the push of each accepted phase to the confirmed branch/remote before
beginning edits for the next phase. Use a bounded push command, inspect its
result, and verify that the remote branch contains the expected commit. On rejection or network failure, preserve
the local commit, inspect remote state, and report the failed publication. Never
claim that local commit success proves push success. Observe required CI or
protected-branch rules before calling the phase accepted. Do not merge or deploy
without separate authority.

## Completion evidence

Compare the final result with the approved scope, not just plan checkboxes.
Confirm the outcome record for every required result is VERIFIED, including
any required formal check with its assumptions and bounds. Separate what was
observed from what was inferred or proved.
For each requirement, cite current verification evidence or an explicit approved
deferral. An omission, unresolved blocker, or unauthorized addition is not completion.
Complete only when every in-scope plan task passes its acceptance criteria,
every phase has a review disposition with missing models disclosed, all required
checks pass on the final integrated changes, and every required publication
has verified commit and remote evidence. For local-only work identify the
verified working diff and explicitly report that it was not published. Include required run instructions,
configuration/migration notes, and rollback steps for production-facing changes.
Report unresolved risks and distinguish ready for production from deployed.

Use Goal lifecycle tools only when the current session has an explicit active
Goal contract and matching goal ID. Call goal_complete only after verifying
all requirements, with task/check evidence, phase review outcomes, and commit
and push evidence where applicable. Otherwise preserve progress and report the exact remaining
work or external action; follow Goal's actual blocker/wait rules rather than
claiming completion.
```
