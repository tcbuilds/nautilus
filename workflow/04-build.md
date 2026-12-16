# Phase 4 — Build and review

Build the next approved phase whose prerequisites are complete. A developer can do the work directly or use a coding agent, subject to project rules.

## Start or resume work

Read the spec, plan, project rules, and progress notes. Compare them with the current files, version history, and checks. Preserve unrelated work. If the previous phase still needs review, verification, or required publication, finish that step first. A checked box alone does not establish completion.

## Implement the change

1. State the expected result, exclusions, affected files, and checks before editing.
2. Make the smallest change that meets the requirement. Run focused checks as you work.
3. If you divide the work, assign each change to one owner. Run independent edits in parallel only in isolated work areas. Integrate changes in dependency order.
4. Record failed approaches and what ruled them out. Do not repeat a failed repair without new evidence or a different approach.

## Verify and review the phase

Compare each expected result with the actual behavior. For the draft example, reopen the saved text and check what happens when saving fails. Use a safe environment. A successful build alone cannot show that the text survived.

Record the version, conditions, steps, observations, and limits of each check. Use the [outcome statuses](../README.md#what-counts-as-done). Record missing evidence instead of guessing. Use time limits that fit the project. Get approval before replacing an agreed observation period with a shorter replay. Explain what the replay cannot establish.

Give an independent reviewer the full change, proposed plan updates, requirements, and permitted evidence. Use a person or the approved review process. Check for missing behavior, incorrect results, and work outside the scope. Verify findings, repair confirmed defects, and repeat affected checks. Follow any stricter project rules.

## Optional tool examples

Use only a workflow that your project supports. These examples do not require you to install other workflows.

- **Pi:** [Pi Implement](../skills/pi-implement/SKILL.md) runs [Pi Review](../skills/pi-review/SKILL.md) at phase boundaries.
- **Claude Code:** [Claude Build](../skills/claude-build/SKILL.md) uses the Codex review process.
- **Codex:** [Codex Implement](../skills/codex-implement/SKILL.md) uses [Codex Review](../skills/codex-review/SKILL.md).

If the selected workflow already provides the required review, do not repeat it by default.

## Record progress and prepare for release

Apply the reviewed plan updates after the required checks pass. Confirm that the final files still match the evidence. Record the results, unresolved risks, and next action so another contributor can resume.

Before you push, merge, or create a tag, check which actions will start automatically. If an action can start a deployment, complete the [release checks](../skills/release-readiness/SKILL.md) and get deployment approval first. Confirm the monitoring and rollback steps. Apply the same checks to manual deployments. Permission to push does not authorize deployment.

Commit and push only with the required permission. Explain why the change was necessary. Verify the remote revision after a push. If publication fails, record the change as local only. Preserve failed release records. Use a new version for a corrected release.

## Exit criteria

All required outcomes are verified, the review is complete, and the plan reflects the actual state. Record whether the change is local, published, or deployed. Use [Phase 5](05-incident-response.md) if an incident occurs. Otherwise, continue to [Phase 6](06-retrospective.md).
