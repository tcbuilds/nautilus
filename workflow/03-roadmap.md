# Phase 3 — Plan the work

Turn the approved spec into a sequence of small changes. Use the existing project plan. The [roadmap skill](../skills/roadmap/SKILL.md) and the Nautilus build skills use `implementation_plan.md` at the project root.

## Define the phases

Start with the first useful result. Each phase should demonstrate a capability without waiting for a later phase. Add a separate setup phase only if it blocks that result. Name the dependency and the check that shows it is ready.

Keep each task small enough to finish and check on its own. If a task needs more than two days, look for a smaller useful result. Avoid separate phases for the database, service, and user interface if none can demonstrate a result alone.

## Describe each task

- Link to the requirement, approved request, or known project risk.
- Name the expected behavior, affected area, and prerequisites.
- State how to check the result, including a relevant failure case. Identify the evidence and any permission you need.
- Record any required security, data protection, compatibility, or recovery checks. Separate approved proof work from optional research.

## Example: Save a draft

**Phase: Save and reopen a draft.** Sharing is outside the approved scope.

- [ ] Save the draft and reopen it after a reload. Compare the text with the original.
- [ ] Keep the unsaved text if saving fails. Check the editor after a failed save in a safe test environment.

Both tasks refer to the [draft requirements](01-spec-refinement.md#example-save-a-draft). Record the observed results with the task.

## Check the plan in both directions

First, find a task and a check for each approved requirement. If the behavior already exists, cite the evidence. Distinguish approved deferrals from missing work.

Next, check that each task has a reason to exist. Flag extra work, conflicting rules, missing checks, or tasks scheduled before their prerequisites. For a read-only audit, report these gaps without editing the plan.

## Exit criteria

The plan covers the approved scope. Each phase has a useful result and a way to verify it. Resolve gaps that affect the next phase before [Phase 4: Build and review](04-build.md).
