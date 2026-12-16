# Phase 1 — Refine the spec

Turn the project brief into a specification (spec) that a developer can use to plan the work. Edit the existing draft instead of creating a second source of requirements.

## Check the draft

1. Read the brief, existing project rules, and any decisions that limit the design.
2. For each important requirement, identify the starting conditions, user action, and expected result.
3. Describe what must happen at a limit or when an operation fails. Include recovery when it matters.
4. Define how to measure success. For a comparison, state the starting value or how to measure it under the same conditions.
5. Identify conflicts, missing decisions, and work that the owner excluded.

For a rule that must always hold, state its assumptions and give an example that would break it. Do not invent a limit or require a mathematical proof without an approved reason.

## Resolve open questions

Check the available evidence first. Ask the decision owner about gaps that affect scope, cost, safety, or acceptance. For a mature draft, ask up to five focused questions, one at a time. For a new idea, work through related topics in several rounds.

Record each answer in the section it affects. Mark unanswered questions and state which work depends on them. The [refine-spec skill](../skills/refine-spec/SKILL.md) can guide this process if your tool supports it.

## Example: Save a draft

| Condition | Action | Required result |
| --- | --- | --- |
| The writer has entered text. | Save, reload, and reopen the draft. | The editor displays the original text. |
| The save operation fails. | Return to the editor. | The editor still contains the unsaved text. |

## Exit criteria

The owner and developer agree on the scope and expected results. No unresolved decision prevents planning the selected work. Continue to [Phase 2: Set up the project](02-init.md).
