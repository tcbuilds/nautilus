---
name: pi-review-scorecard
description: Rank Pi Review models by their useful findings, with elapsed time and reported cost. Use after a Pi Review or when asked for a reviewer scorecard, model performance comparison, review cost and speed, a usefulness ranking, or global reviewer history and acceptance rates.
---

# Pi Review scorecard

Create a concise, evidence-based comparison of the reviewers in one Pi Review
pass. This skill reports on a review; it does not launch reviewers, change the
review gate, edit project code, or authorize deployment.

## Global history

For global comparisons use the report below, not the single-pass ranking.
Keep the exact model and effort. Show sample sizes and missing evidence.
The local database is `~/.local/state/pi-review/history.sqlite3`. It is not
part of a project or a remote backup. Do not publish it.

```sh
h=~/.agents/skills/pi-review-scorecard/scripts/history.py
python3 "$h" report
python3 "$h" show WORKFLOW_UUID
```

If no reviewer finished or decisions are not ready, run
`python3 "$h" metrics WORKFLOW_UUID` to save attempts without scoring them.
For every Pi Review, after checking the pass, the parent must run `python3 "$h" record WORKFLOW_UUID`
with a JSON array on standard input. Replace WORKFLOW_UUID with the full
workflow ID. Each row has four items:

1. A distinct short defect key (lowercase letters, digits and hyphens only).
2. `confirmed` for a verified defect, even if repair is deferred; `disproved`
   for a claim that checked evidence rules out; otherwise `unknown`.
3. Parent-verified severity P0, P1, P2, P3 or `?` if not established.
4. A list of the first eight characters of every completed child run ID
   that independently reported the defect. Use strings, not model names.

Read all completed reports. Split separate defects and combine repeated
claims. Include unknowns. Use an empty array only for a checked clean pass.
Never store source, paths, prompts, account data or secrets in a key.
For historical decisions add `--source` with comma-separated parent message
IDs. Check the original parent decisions first. Never infer acceptance from
a reviewer verdict, a classifier, silence or a later clean run. Run `show`
to inspect stored decisions. After commit, `record` verifies the saved roster
and decisions, then prints a compact table and a `SCORECARD SAVED` receipt.
Include both in the review report. Require exit code 0 and a matching workflow
ID and finding count. Otherwise report the review as incomplete. A clean pass
shows zero claims. Incomplete reviewers have no scores. A repeat does not add
credit. Use `--replace` only
after checking the old record and the evidence for a correction.

For local backfill, `python3 "$h" recover` imports run metrics only. It looks
for finished three-, four-, or five-reviewer workflows with “entire diff” in every
first user task. This is a scope filter, not proof of skill invocation.
It skips incomplete receipts. It does not replace checked decisions.

- An incomplete run without a reply uses its requested route, marked `(requested)`
  in the pass table. Global completion counts that attempt against the requested
  route. This is not evidence that the model responded.
- Completion and median seconds use all recorded attempts and completed
  runs, respectively. All finding metrics use checked passes only.
- Acceptance and false-positive rates divide confirmed and disproved claims
  by their sum. Unknown claims do not count in either rate.
- Shared bugs count once per reporter. Solo means only one **completed**
  reviewer found the bug. Solo/pass divides by scored completed runs,
  including clean reviews. Timeouts reduce the comparison group.
- P0–1 excludes ungraded confirmations. Estimated USD per confirmation uses
  all attempts in checked passes, including failures. It is not a bill.
  A dash means missing data or a zero denominator. Do not rank small samples.

## Collect evidence

1. Identify the review pass, its scope, and every reviewer run ID. If more than
   one pass could match, ask which one the user means. Keep discovery, fix
   verification, and final review passes separate unless the user asks to
   compare them.
2. Read each reviewer's full output and the parent's validated findings and
   dispositions. If the parent has not checked the claims, label them
   **unverified**; do not present them as confirmed findings.
3. Use the retained run status or receipt to obtain each model, provider,
   effort, start time, end time, token usage, and reported cost when available.
   A child status may be at
   `/tmp/pi-subagents-uid-<uid>/async-subagent-runs/<run-id>/status.json`.
   Verify the run ID and field names against the actual artifact. For
   millisecond `startedAt` and `endedAt`, elapsed wall time is their difference.
   Elapsed time includes tool calls and waiting; it is not model-only speed.
4. Treat `totalCost.costUsd` as a **Pi-reported estimate**, not a bill. Do not
   infer actual charges for subscription providers. Report unavailable fields as
   `unknown`; do not infer zero cost or fabricate prices. Sum estimates only
   when every included run reports one, and label the sum as an estimate.
5. Read only the needed run metadata and review artifacts. Do not expose raw
   prompts, credentials, private source, or unrelated session content. Do not
   rerun a review, use a provider API, or invoke Jev to obtain a scorecard.

## Rank usefulness

Rank reviewers subjectively for this particular review. Judge the importance,
correctness, clarity, and evidence of each contribution. Credit independent
identification of the same finding to each reviewer; do not pretend the finding
is unique. Note a material false claim, missed issue, or severity exaggeration
when the available evidence supports it. Do not count a pre-existing issue as a
new regression or treat a hypothetical claim as verified. Do not assume a
reviewer missed an issue merely because a summary omitted it: check the full
output. A reviewer whose result failed or is missing is **unranked**.

Do not rank solely by finding count, claimed severity, speed, or cost. Do not
use the ranking to overrule the parent's review gate. Say that one review is too
small a sample for a general model ranking. If evidence is insufficient to rank,
show an unranked table and explain the gap.

## Output

Use a table ordered by usefulness with these columns:

| Rank | Reviewer (provider/model/effort) | Elapsed | Reported cost | Useful findings and limitations |
|---|---|---:|---:|---|

Use the exact model and effort recorded for the run. Include every requested
reviewer, including failed or incomplete runs. Mark estimates and missing values
clearly. Below the table, briefly explain the ranking, note shared findings and
material errors, and identify a complementary pair only if the evidence supports
one. State the parent gate separately if known. Link the review report or run
IDs when available.
