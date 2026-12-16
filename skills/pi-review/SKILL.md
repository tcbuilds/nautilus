---
name: pi-review
description: Review the entire task diff for bugs with four independent Pi-native reviewer models. Every model receives the same complete diff. Continue with completed reviews if others time out. Use after implementation, before completion or merge, or when the user asks for a code review.
compatibility: Requires Pi with pi-subagents 0.79.0 or newer and an executable reviewer agent.
---

# Pi Review

Give each listed model the **entire diff** and ask it to find bugs. That is the review.
Do not split files, topics, or findings among reviewers. Do not add separate fix
verifiers, advisors, councils, or additional reviewer stages. The parent checks each finding and decides what to fix.
**A classifier and an OpenRouter account are optional.**

## Required models

Launch one fresh-context reviewer for each exact model and effort:

| Model | Exact launch value |
| --- | --- |
| Terra 6.1 xhigh | `openai/gpt-6.1-terra:xhigh` |
| Sol 6.2 medium | `openai/gpt-6.2-sol:medium` |
| Luna 6 high | `openai/gpt-6-luna:high` |
| Astra 6.3 medium | `openai/gpt-6.3-astra:medium` |

Set the exact value in each child's `model` field. OpenAI models use the direct
`openai` provider. Do not change the parent model or writer model.

Set a **10-minute wall-clock timeout** on every reviewer, including retries:
`timeoutMs: 600000` in each workflow child item, or `options.timeoutMs: 600000`
for a direct `subagent` launch. This is a per-reviewer limit, not a shared workflow
limit. Report each timed-out reviewer as incomplete; never count it as a pass.

**Timeouts do not block progress.** If at least one reviewer completes, use all
completed whole-diff reviews, resolve their findings, and continue. Do not ask
for a timeout waiver, automatically retry, extend the deadline, or substitute
another model. State the actual review coverage. If no reviewer completes,
report that no independent review was obtained; do not claim the review passed.
This exception covers timeouts only, not other launch or runtime failures.

If a required model is unavailable, report it. Do not silently change providers,
models, effort levels, or execution methods. Deployment, merge, and publication
still require their existing authority and verification gates.

## Scope and stopping rules

Before the first review, put the requested outcome, acceptance checks, and
exclusions in the shared brief. Keep this scope across rounds. Only the user
can expand it. Review the whole diff, but do not turn every observation into
work. Apply these rules before selecting repairs:

- For each finding, name the requirement it breaks, a regression caused by
  the change, or a safety or release rule at risk. Show the trigger and impact.
  A severity label alone is not evidence. If none applies, record it as a
  follow-up (DON’T FIX in this task). Do not implement it or reopen review for it.
- Group examples by the rule that failed. Check the affected paths together
  and batch the smallest repairs that address the cause. Verify the failing
  cases and a case that must still work. Do not add a special case per report.
- If the same rule fails again after repair, even with a different example,
  stop the patch cycle. Record what failed and why the prior fix missed it.
  Resume only with a revised, in-scope approach and a check that would catch
  the whole failure pattern. If that requires broader authority or no bounded
  fix is clear, report the blocker. Do not rerun reviewers to find a design.

## Workflow

1. Identify the full task diff, including new files. Preserve unrelated user work.
   Use the requested baseline, or the task baseline when one is already known.
2. Check project data policy and authorization for each provider before sharing
   packets or evidence. If a reviewer route is prohibited, stop and report it.
   If classification is prohibited, send no evidence to a classifier. Use parent-led triage.
   Check that the reviewer agent and all configured model routes are available. Use
   `subagent({ action: "list", options: { capabilities: true } })`. Keep the
   reviewers within the applicable active-agent limit.
3. Include the approved requirements for this review scope, their acceptance
   checks, exclusions, and authorized deferrals in the brief. Use short, safe
   excerpts or references the reviewers can read. If required context is missing,
   identify the coverage gap rather than assuming success or inventing scope.
   Add a sanitized summary of expected versus observed results, check steps,
   revision, relevant conditions, failure cases, and remaining gaps. Share only
   permitted evidence; the parent checks anything that must stay private.
   Prepare one shared packet containing the complete diff, a short
   change brief, and relevant source files. A Git ref alone is not enough when
   the reviewer cannot run Git. Do not include secrets, account records, logs,
   unrelated changes, earlier reviews, or another reviewer's findings.
4. Launch all configured reviewers in one background Pi-native workflow. Use fresh
   contexts, the same packet, and the same prompt below. Each reviewer must
   examine the **whole diff**, not an assigned portion. They may inspect the
   supplied surrounding code to understand a suspected bug. Check the tools and restrictions of the active reviewer profile.
   The parent runs checks the reviewer cannot perform. MCP server tools
   (such as CodeGraph) and MCP resource-listing tools may not be exposed in child
   sessions. Their absence is not a blocker; read source with file tools or the shell.
5. Read every completed review and record any timeouts or other failures.
   Continue with the completed reviews when others time out; do not restart
   completed work or ask the user to approve missing timed-out reviews.
   Check each claimed bug against the code, combine duplicates, and report
   the real findings in severity order. A completed child run alone is not
   proof that its findings are correct.
6. Run **Severity and repair triage** below on each deduplicated finding before
   deciding its repair. The parent applies the same policy with or without a classifier.
   If there are no findings, skip triage.

## Severity and repair triage

### Parent-led triage

If codemode, OpenRouter access, or both classifier routes are unavailable,
skip classifier calls. Do the same if project policy prohibits classification.
No installation, credentials, or waiver are needed for this step.

1. Check the original trigger against the source or run a focused check.
2. Record severity, evidence, and reachability using the labels below. Apply
   [the fixed policy](#apply-the-fixed-policy) and explain each decision.
   Keep unresolved findings at **CHECK**. Missing classifier access alone
   does not block a decision or count as evidence that a finding is safe.
3. Report `Classifier: unavailable — parent triage used` (or `prohibited` if
   policy blocked it). Omit classifier columns and mark classifier metrics
   as not measured. Record the mandatory scorecard as usual.

### Optional classifier advice

When configured and permitted, use `codemode` and `models.getModelOfType` to resolve the classifier models
under `openrouter`. Use `liquid/d1.2-ultra` first. If the route is unavailable,
the call fails, or the response has missing or invalid labels, try
`perplexity/pplx-decider-v1.3:free` once with the same state and questions.
Do not use the fallback to seek a different answer after a valid response.

Make at most one `models.classify` call per model per finding. Record which
model answered, why any fallback ran, and the elapsed time, reported cost,
and usage of each attempt. Ask for the advisory action below, not a binding
FIX vote or investigation priority. Do not use confidence scores as a substitute
for evidence. The classifier's labels and action are advisory, not proof or
authorization.

### Supply neutral evidence

Classify the original defect, not the repaired state. Supply these fields as
`state`:

- A concise finding and exact trigger.
- The current execution path and affected user behavior.
- Possible impact, separate from any confirmed production outcome.
- Relevant source evidence that the parent checked.
- Checks actually run on the original behavior, their results, and who ran them.
- The smallest proposed repair, its file/behavior scope, and known trade-offs.

Do not include the parent's intended decision, an earlier classifier verdict,
or wording such as "already fixed." A successful check after repair does not
prove that the original defect was reproduced. A suggested check is not an
executed check. Mark reviewer-reported results as such until verified.
Never send secrets, credentials, account records, logs, unrelated source, or the
full conversation.

### Ask four choice questions

Use the exact labels below as choice keys. Tell the classifier to judge the original
finding from supplied evidence only. Unknown production frequency does not
make an otherwise reachable code path unreachable.

| Question | Labels and criteria |
| --- | --- |
| `severity` | `P0`: established catastrophic loss or critical active compromise requiring emergency action. `P1`: materially wrong or missing financial, security, or risk information, or another major behavior failure, on a plausible current path. `P2`: meaningful degradation of optional information, reliability, or notification noise. `P3`: minor wording, cosmetic, or low-impact UI concern. `UNKNOWN`: evidence is insufficient to assign severity. |
| `evidence` | `reproduced`: the original behavior was exercised and the relevant result was verified. `source_confirmed`: checked source establishes the path without verified runtime reproduction. `hypothetical`: the claim relies on a path absent from current code. `insufficient`: the evidence does not establish the behavior. |
| `reachability` | `current`: reachable now with ordinary valid input. `conditional`: reachable now under a specific lifecycle, external failure, or malformed input. `unreachable`: current code prevents the alleged path; it needs a future or wrong caller. `unknown`: reachability is not established. |
| `action` | `FIX`: A reachable material defect is supported by source or reproduction and a narrow repair has no specifically identified unresolved material tradeoff. `DEFER`: Evidence is insufficient, or a specifically identified unresolved material safety, policy, semantic, architectural, shared-behavior or scope tradeoff affects repair selection. `IGNORE_NIT`: Checked code prevents the alleged path, or a minor wording/cosmetic issue has no established material impact. |

Use this exact instruction for `action`:

> Suggest an advisory action for the original finding, not authorization. Apply in order: (1) If checked code prevents the alleged path, choose IGNORE_NIT. (2) For documentation wording alone, choose IGNORE_NIT only when no material operational, security, or data impact is established. (3) Choose DEFER when evidence is insufficient, or when the supplied evidence identifies a specific unresolved material policy, safety, semantic, architecture, latency, or scope tradeoff that affects selecting the proposed repair. Do not invent tradeoffs. A repair is not automatically deferred merely because it changes privacy, security, reliability, or shared code, nor because a source-confirmed issue lacks runtime reproduction. A specific unresolved preservation requirement or shared latency/overload tradeoff in supplied evidence warrants DEFER. (4) Otherwise choose FIX for a source-confirmed or reproduced reachable material defect with a narrow proposed repair. If the evidence cannot support a decision, choose DEFER.

Check `stopReason`, each answer's `type`, and every label against its choice keys.
If neither route returns a valid response, report the failures and mark the
finding `CHECK` for parent triage, not a pass or DON’T FIX. If valid labels
contradict each other or the evidence, mark the finding `CHECK` without calling
the fallback. Do not retry either model or launch another reviewer to fill the gap.

### Apply the fixed policy

The parent must verify the facts used by these rules. In particular, decide
whether a P2 impact is meaningful and its repair is narrow; do not infer either
from a classifier's severity label alone. Apply the following rules in order:

| Condition | Action |
| --- | --- |
| Failed classifier attempts pending parent verification, contradictory evidence, or a disputed financial, security, or data-loss claim | **CHECK** |
| Parent verifies that current code prevents the alleged path | **DON’T FIX** |
| Severity or reachability is unknown, or evidence is insufficient or only hypothetical without proof that the path is prevented | **CHECK** |
| Verified follow-up outside scope that does not block a required gate | **DON’T FIX** in this task; report separately |
| Source-confirmed or reproduced in-scope P0/P1 with a current or conditional path | **FIX** |
| Source-confirmed or reproduced in-scope P2 with meaningful user impact and a narrow repair, without an unresolved policy or architecture trade-off | **FIX** |
| P3 that the parent verifies is minor, cosmetic, harmless, or duplicate, with no unresolved material impact | **DON’T FIX** |
| Any other case, including a P2 policy or latency trade-off | **CHECK** |

A narrow repair addresses one defect with existing design and dependencies. It
must not require a new feature, adjacent refactor, or a change to trading,
security policy, schema, or deployment authority. A one-line change is not
necessarily low risk.

**CHECK goes to the parent first, not automatically to the user.** Resolve it
with the nearest source read or a bounded relevant check. Do not create an
automatic classifier/review loop. After gathering evidence, apply the same
policy and record the reason. Ask the user only when a real product, authority,
risk, or scope decision remains. If evidence remains unclear, keep CHECK and
report it; never turn uncertainty into DON’T FIX.

Classifier labels and the suggested action are advisory, not proof, a review
gate, or authority to repair. Keep them separate from the parent's final action
and reason. A suggestion of `DEFER` does not itself schedule a repair; it
identifies a question for the parent to resolve. If the suggested action
conflicts with the fixed policy or the parent's checked evidence, mark it CHECK
and investigate before deciding. Contradictory labels or failure also produce
CHECK until resolved. Never claim a finding is safe or reproduced based on
classification alone. A verified material defect must not be suppressed because
a classifier called it P3 or `IGNORE_NIT`. Record and explain corrections.

### Report classifier measurements

For every finding, record the model that supplied the labels and any fallback
reason. Report call count, failures, individual and summed call times, summed
reported cost, and missing-usage count for each model, including failed attempts.
Missing cost is not zero. Summed concurrent call times are not elapsed review
time; report actual triage wall time separately if measured.

Compare each label against the parent's independently evidence-verified
conclusion. Report matches and eligible counts for severity, evidence, and
reachability separately and overall. Record the suggested action separately from
the policy outcome; compare it only against an independently verified reference
action, and do not count it as the policy decision. Exclude and disclose unresolved reference
labels. For model-level agreement, count a failed or invalid response as a miss when
the reference label is known. Do not credit a fallback answer to the primary model. Show percentages only when the denominator is nonzero. These numbers are
agreement with the parent's checked labels, not independent ground-truth accuracy.
Never infer accuracy from consensus, confidence, or post-repair checks. If there
are no findings, report cost, latency, and accuracy as not measured.

FIX selects a worthwhile repair; it does not grant permission to perform it.
Existing user authority and release gates still apply. DON’T FIX skips the
repair, not the audit record. Keep the evidence and reason for each disposition.

Reviewers are read-only: do not edit or write files, commit, push, merge, deploy,
publish, delegate, trade, or change live state. Only if the profile permits read-only shell commands, use `git diff`, `git log`, `git show`, `git status`, or `rg`, and run
existing test, lint, or type checks when they do not write files or change live state.
Do not use an external agent CLI as a fallback for Pi-native review.

## Shared reviewer prompt

Use the same prompt for all configured models, with the packet path filled in:

> Read <packet-path> completely. Review the entire diff for bugs. Use the brief’s
> acceptance checks and exclusions. Compare the approved scope with the result
> in both directions: incorrect behavior, missing required behavior, and changes
> outside the approved scope. Check existing behavior before claiming an omission;
> absence from the diff alone is not proof. For missing work, cite the requirement
> and the affected path or integration point. Do not flag authorized deferrals.
> Challenge the evidence: does it show the requested result on this revision,
> including relevant failure paths? Flag stale results, missing comparisons,
> and checks that would pass even with the defect. For formal claims check
> assumptions, bounds, and the link to the code. For Meta Code Proof or other
> proofs, check that real inputs satisfy the preconditions, that the statement
> rules out plausible wrong results, and that independent checker evidence
> matches the exact source, model, and claim. Flag placeholders in the solution
> or its proof dependencies, not prescribed placeholders in an owner challenge.
> Check comparator evidence for pinned claims. Flag hidden assumptions or a
> model counterexample presented as a real bug without safe native replay.
> Do not require optional proofs or start proof jobs during review. A missing
> required proof is an evidence gap, not proof of a defect. Separate an unverified outcome
> from an observed defect. Never infer success from a green build or consensus.
> For each bug, identify the broken requirement,
> regression, or safety risk. Group examples of the same failure and report the
> common cause when known. Do not propose new requirements. List unrelated
> issues separately as follow-ups, not release blockers.
> Use permitted read-only tools. Report checks the parent must run. Missing MCP
> tools alone do not block source review.
> Use the supplied surrounding code when needed to check a suspected bug. Do not divide the review
> by file or topic. Return actionable bugs with severity, file and line, the input
> or execution path that triggers them, and their impact. Explain briefly why the
> code is wrong. Separate confirmed code evidence from assumptions. Skip style-only
> preferences and speculative problems without a plausible execution path. If you
> find no bugs, say so. Do not edit files or claim checks you did not run.

## Result

Keep the parent report simple:

- Baseline and full diff reviewed.
- Which reviewers completed, and any failed or missing reviewers.
- Deduplicated bugs: severity, file and line, trigger, impact, and brief repair
  direction. Distinguish new bugs from pre-existing issues.
- Checks actually run, unrun checks, and material uncertainty. For each required
  outcome, report expected versus observed results and evidence or the gap.
  The parent resolves reviewer gaps against current evidence. A review receipt
  does not verify behavior. Do not pass a required outcome that failed, was
  blocked, or was not verified.
- A triage table with the parent's severity, evidence, reachability, final
  **FIX / DON’T FIX / CHECK**, and short reason. If a classifier answered,
  include its model, labels, and suggested **FIX / DEFER / IGNORE_NIT**. Keep skipped
  and unresolved findings visible; distinguish a selected repair from a completed,
  verified repair.
- If classification was attempted, report calls, failures, fallback use, total reported cost and missing-usage count,
  individual and summed call times, and matches and eligible counts per label
  and overall. Disclose unresolved references and that agreement with
  parent-checked labels is not independent ground-truth accuracy. With no
  findings, report these measurements as not measured.

Completion requires the scorecard gate below and at least one completed
whole-diff review. All other missing reviews must have timed out. Report how many completed and which timed
out; never imply that the full roster completed. Other failures remain subject to the
existing failure rules. Do not invent findings to fill a quota or treat matching
opinions as runtime proof.

## Mandatory scorecard gate (parent only)

Before the final report, record each finished review workflow with the local
script below. This step applies across projects. Never ask children to write.
Run `python3 ~/.agents/skills/pi-review-scorecard/scripts/history.py show WORKFLOW_UUID`
for the roster. Follow **Global history** in
`~/.agents/skills/pi-review-scorecard/SKILL.md` to record the full pass,
including a clean pass or timeouts. Use the original child reports and your
checked decisions, not classifier votes.

Run the scorecard script's `record` command before claiming completion. Require
exit code 0 and `SCORECARD SAVED` with the matching workflow UUID and finding
count. Include its compact per-review table and receipt in every review report,
even for a clean pass. Check that the roster and counts match the review.
A receipt proves recording only. It does not override other review gates.

On failure, report **Review incomplete — scorecard not verified**, the error,
and the findings already checked. Do not claim a pass or proceed through a
required review gate. Correct the recording problem and retry only the save.
Never rerun reviewers for metrics or overwrite a conflicting record blindly.
If nobody completed, save attempts with `metrics` and report each status as
unscored. Neither `metrics` nor `show` satisfies the gate.

## Fixes and later reviews

Review does not itself authorize implementation. Apply fixes only within the
user's implementation authority, then run the relevant checks.
One full review is the default. The parent verifies the repairs. End the review
when the required checks and review gates are met and no confirmed in-scope
blocker or major remains. Report unresolved evidence and follow-ups separately.
Do not seek a finding-free report. Do not claim a pass if a required gate fails.

Before another round, state which user request or mandatory gate requires it,
or which material risk a changed repair introduced that focused checks cannot
resolve. Without one of these reasons, do not launch another round. A new
example, an optional improvement, or a reviewer’s severity label is not a reason.
For any required follow-up review, give all configured models the
**entire updated diff** again. Do not create fingerprint-only, file-only, or
partial-diff verification tasks. Do not start an automatic review/fix loop or add
an oracle stage. Resolve CHECK items with focused parent investigation first.
Report unresolved bugs and ask the user only when a real decision is needed.
