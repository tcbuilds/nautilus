---
name: pi-implement
description: Execute one implementation slice or an implementation_plan.md task, phase, or full plan through Pi-native subagent workflows. Uses parent-owned design, one writer per worktree, managed isolation for safe parallel lanes, independent verification, and a pi-review gate. Use only when running Pi with pi-subagents.
compatibility: Requires Pi with pi-subagents 0.79.0 or newer and executable worker and reviewer agents.
---

# Pi Implement

Pi orchestrates, workers implement, and independent reviewers gate the integrated change. Do not shell out to Codex, Claude Code, or another agent CLI. Use Pi's `subagent` tool with `workflowScript` for every child launch.

## Usage

```text
/skill:pi-implement "<single task>"
/skill:pi-implement <brief-path>
/skill:pi-implement                 # next unchecked plan task
/skill:pi-implement phase           # current phase
/skill:pi-implement all             # remaining phases in order
```

For a standalone task, treat it as a one-slice phase. For plan work, read [plan orchestration](references/plan-orchestration.md) before launching writers. If neither a plan nor a task exists, ask what to implement.

## Runtime contract

Before execution:

1. Require `pi-subagents >=0.79.0`; if the installed version cannot be verified, report the unverified preflight rather than assuming retained-resume behavior.
2. Run `subagent({ action: "list" })` and use only executable, non-disabled agents. Verify requested models and effort in the active registry. Do not switch providers without approval.
3. Read repository instructions, the plan or brief, matching path-scoped rules, target source, and relevant tests. The parent personally verifies the load-bearing seams.
4. Resolve user-owned product, scope, risk, release, merge, and architecture decisions before implementation. Ask rather than delegating an unresolved decision.
5. Define a validation contract: expected behavior, focused checks, user-visible exercise where relevant, and evidence required from the writer.
6. Record the baseline ref, dirty paths, staged paths, and intended file ownership. Preserve unrelated work. If pre-existing staged paths exist, do not request whole-checkout `no-staged-files` evidence; isolate the writer or explicitly verify that it staged no additional paths.

The parent owns slicing, decisions, integration, validation, findings disposition, plan updates, and Git publication. Children do not launch subagents unless an explicitly configured fanout role is assigned that narrow job.

## Reconcile before each phase or resume

Read the current approved scope, plan, applicable rules, and existing progress
notes. Compare the recorded baseline, ownership, changes, checks, and any
publication claims with current Git state and evidence. Recheck stale results.
Do not assume a checked box, memory, or a worker report proves completion.
Preserve unexpected changes and resolve conflicts before dependent edits.

Within the requested task or phase range, select the next incomplete item with
verified prerequisites. Never skip a dependency or expand a single-task request.
Pass its requirement reference, observable outcome, exclusions, and verification
step to fresh workers. Carry forward failed approaches and the evidence needed
to try a different repair. If nothing is ready, report the unmet prerequisite.

## Slice by ownership and risk

Optimize wall-clock time by dispatching genuinely independent slices in parallel managed worktrees. Use one writer per worktree. Use one writer in the active worktree when slices overlap, the ownership graph is uncertain, or isolation cannot be established safely.

- Give each design-bearing or cross-cutting item its own slice.
- Batch small mechanical changes that share one seam.
- Any shared source, test, fixture, migration, manifest, lockfile, or generated output creates a dependency edge. Serialize dependent work.
- Keep a closed editable path set per slice. Required work outside it means `BLOCKED`, not silent scope expansion.
- Size parallel work to the ready, independent slices and the parent's ability to verify and integrate them. Stay within the shared limit of ten active children, or any lower runtime or project limit.
- Never run multiple writers in the same checkout.

## Brief contract

Give every worker a compact, self-contained contract:

1. Goal and decided behavior.
2. Repository, cwd, baseline, and exact implementation seam.
3. Mandatory instruction and rule files, using verified absolute paths when the child runs outside the parent cwd.
4. Closed editable paths and explicit do-not-touch paths.
5. Acceptance criteria mapped to named tests or checks.
6. Exact focused commands and required behavioral evidence.
7. Mutation proof for new regression tests when practical: name the smallest mutation that must make each test fail.
8. Authority boundary: edit allowed paths; do not commit, push, merge, publish, release, or broaden scope.
9. Stop rules for ambiguity, missing credentials, conflicting instructions, or an unapproved decision.
10. Handoff: changed files, implementation summary, commands with results, evidence, residual risks, and decisions still needed.

Prefer outcome and evidence over a long procedural script. `must` and `never` are for real invariants, not stylistic micromanagement.

## Launch patterns

### One writer

```javascript
subagent({
  workflowScript: `return runs.run("implementation", {
    agent: "worker",
    task: "<resolved worker contract>",
    acceptance: {
      level: "checked",
      evidence: ["changed-files", "tests-added", "commands-run", "residual-risks"]
    }
  })`,
  async: true
})
```

Use the worker's default context unless a fresh child is intentional. Do not set tight turn, tool, or usage budgets on mutation-capable children; use narrow scope and a reasonable elapsed deadline instead.

### Independent parallel lanes

```javascript
subagent({
  workflowScript: `return runs.all([
    { key: "slice-api", agent: "worker", task: "<API slice contract>", worktree: true },
    { key: "slice-cli", agent: "worker", task: "<CLI slice contract>", worktree: true }
  ])`,
  worktree: true,
  context: "fresh",
  async: true
})
```

Every key, task, output, and file set must be lane-specific. Consume each child's durable handoff manifest and patch; do not infer changes from prose or scrape combined output. Verify results as they arrive. Integrate in dependency order, using slice ID only to break ties among ready slices. A conflict proves the ownership graph was wrong: repair the graph and rerun the affected slice from the integrated head.

## Verify each slice

Before integration:

1. Derive the actual diff and changed paths from Git and the handoff artifact.
2. Reject changes outside the closed file set.
3. Independently run focused slice checks. Child reports are not parent verification. Defer the full suite and cross-slice checks to the integrated worktree.
4. Re-run claimed mutation proofs and confirm the named test fails under the mutation, then restore the implementation.
5. Read every hunk against repository rules and local idiom. Check comments, error handling, hardcoded values, debug leftovers, duplicate abstractions, and vacuous tests.
6. Integrate only verified paths. Never let one lane's green suite stand in for another's.

## Outcome verification contract

Use existing acceptance notes or the handoff, not a new report per task.
For each material outcome, record:

- Requirement, expected result, and baseline when comparing behavior.
- Revision or working diff, relevant environment, inputs, and repeatable steps.
- Actual observation, relevant failure or recovery cases, safe evidence reference,
  what was only inferred, and what remains uncertain.
- Status: **VERIFIED** (observations meet the criterion), **FAILED** (observed
  mismatch), **BLOCKED** (missing prerequisite or permission), or **NOT VERIFIED**
  (not run, stale, inconclusive, or insufficient evidence).

Scale evidence to risk. Inspect rendered text for a copy change, capture the
interaction and resulting state for UI behavior, compare sanitized requests and
responses for an API, or measure performance under comparable conditions.
A build or screenshot alone cannot establish unobserved behavior. Keep sensitive
material out of records and reviewer packets. Do not deploy, trade, mutate live
data, or raise privileges to collect evidence without specific authorization.

The parent independently checks the evidence against the integrated change,
repeating safe checks as needed. Never repeat a side effect just to verify it.
Invalidate affected results after a repair or input change. Only VERIFIED
satisfies a required outcome. Report the other statuses and the next safe check.

For an approved formal check, record the exact property, model or code version,
assumptions, tool and command, bounds, result, and any counterexample. A bounded
search establishes only what was checked within those bounds. A proof applies
only under its assumptions. Document the link to the implementation and verify
required behavior separately. If a required proof is missing, keep it open.

### Optional Meta Code Proof

Most work needs only the outcome checks above. Use the separately installed
`code-proof` skill only for an authorized property and lane within an agreed
budget. The parent owns approvals. Follow its preflight and mandatory stops,
including human decisions about semantics, assumptions, and pinned properties.
Use an approved Python 3.11+ environment for preflight and follow-up commands.
Keep untrusted code isolated: building proofs and replaying inputs can execute
code. Do not install dependencies, extend shared tools, publish artifacts,
or contact third parties without separate permission.

Record the lane, exact source and proof revisions, proof artifact, assumptions,
excluded cases, and independent checker or replay result. Reject placeholders in the checked
solution or its proof dependencies, unapproved assumptions, or a weakened claim.
A prescribed placeholder in the owner's pinned challenge is not a solution;
require the comparator to check the separate solution against that challenge. Distinguish the proof result from
the four outcome statuses:

- **PROVED**: the checker accepted the stated property and required audits passed.
  Breeze covers its encoding; Flight covers its tested language model; Cert
  covers the extracted C program under CompCert Csem. Name the limits.
- **REFUTED**: a checked counterexample violates the property. Replay it safely
  on the actual code before calling it a software defect. If replay is unsafe,
  unavailable, or inconclusive, report a suspected defect with the software
  claim unverified. Only identify a model gap when evidence shows the mismatch.
- **INCONCLUSIVE**: the attempt timed out, failed, or lacks sufficient evidence.
  A failed proof search is not a bug. Do not retry indefinitely.
- **NOT ATTEMPTED**: no proof ran. State why if one was planned.

Explain what was checked, what it means for the user, and what remains unknown
in plain language. Never count a proof as runtime evidence. A required proof
needs PROVED for the approved claim on the current inputs, plus the required
behavior checks. Optional proof work does not block delivery by itself, but
investigate any credible defect before accepting the outcome.

## Gate the integrated phase

After all required slices are integrated:

1. Verify outcomes and run checks needed for review on the integrated state. Include the exact proposed plan edits, if any, in the review packet before freezing the full phase diff, including uncommitted and new files. Include sanitized evidence and gaps in the shared review brief.
2. Invoke `/skill:pi-review` on that complete diff. Run remaining independent validation in parallel when safe. Collect both results before repair.
3. Synthesize findings; do not forward raw reviewer output directly to a writer.
4. Assign one file per repair writer. Parallelize only independent fixes in disjoint managed worktrees. Serialize shared behavior and dependencies.
5. The parent verifies repairs and reruns affected checks, including invalidated outcome checks. Reuse passing results only if inputs are unchanged and policy permits. Include the verified scorecard receipt in the report.
6. Apply proposed completion marks only after the outcome, review, scorecard, and validation gates pass. Verify the resulting diff matches the reviewed proposal plus verified repairs. Recheck affected inputs before claiming completion.
7. Follow `/skill:pi-review` for stopping rules. Do not resume reviewers for partial checks. If another review is required, send the entire updated diff to all four reviewers.

## Completion gate

Complete a slice or plan item only when:

- each required outcome is VERIFIED on the final state, and required checks pass;
- the Pi Review gate and scorecard receipt are verified, with no unresolved blocker or major defect;
- every P0–P3 finding has a recorded disposition, required FIX repairs are verified, and no CHECK is treated as a pass;
- parent verification covers actual changed paths;
- plan, handoff, and risk records are updated where applicable.

Commit only at the authorized task or phase boundary. Stage exact paths, use repository commit conventions, and never push, merge, publish, deploy, or release without explicit authority.

## Failure handling

Before retrying, reassigning, or stopping after a failed attempt, record the
approach, evidence of failure, remaining changes, and next check in the existing
plan, handoff, or progress notes. If a worker left no usable evidence, mark the
attempt unknown and inspect the affected state before retrying. Do not guess.
If no record is writable, include these facts in the handoff response.

- Missing or disabled agent: stop and report the failed preflight.
- Dirty tree blocks managed worktrees: preserve it; use one writer or ask how to isolate the work.
- Child fails or times out: inspect lifecycle artifacts and Git before deciding whether edits landed. A missing result is not success.
- `needs_attention`: inspect or steer only when genuinely blocked; do not poll or interrupt normal long-running work.
- Unapproved decision: escalate to the user.
- Non-converging review: stop, preserve evidence, and replan.

Remove temporary outputs and run-owned worktrees only through Pi's managed cleanup evidence. Report every retained path and failed safety check.
