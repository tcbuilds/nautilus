# Phase 5 — Respond to an incident

Use this guide when a service fails or users report a production problem. Follow the project’s incident policy. One person can cover several roles on a small project.

## Prepare before an incident

Name the people who can approve recovery actions, communicate with users, and record events. Define thresholds for affected users, outage duration, and financial impact before an alert occurs.

Use the project’s severity levels. If none exist, use these examples to define them:

| Level | Example | Response |
| --- | --- | --- |
| SEV1 | Data loss, a security breach, a total outage, or losses above the agreed limit | Respond immediately. |
| SEV2 | A major feature fails for a significant share of users. | Respond within hours. |
| SEV3 | A small group sees a delay or a temporary increase in errors. | Respond within the working day. |

Link each urgent alert to a runbook. A [runbook](../templates/runbook-template.md) describes the checks, approved recovery steps, and escalation contacts.

## Restore service

1. Acknowledge the report. Record the time, current service state, user impact, and what is still unknown.
2. Confirm the symptom with a safe check. Preserve relevant evidence without exposing private data.
3. Follow the runbook. Get the required approval before changing a live system. If you lack permission, contact the person who can act.
4. Reduce the impact before starting a detailed investigation. Record each action, its time, and its result.
5. Repeat the check that showed the failure. Confirm that users can complete the affected task and that service measures have recovered.
6. Report the result and any remaining risk. If recovery is incomplete, keep the incident open and state the next action.

## Learn from the incident

Within one week, write a [postmortem](../templates/postmortem-template.md). Describe the conditions that allowed the failure, not who to blame. Include the timeline, impact, recovery evidence, and gaps in detection or instructions.

Assign each corrective action to an owner with a due date. Update the runbook and review open actions at the [retrospective](06-retrospective.md).

## Exit criteria

Record service recovery when the checks confirm it. Complete the follow-up when the postmortem, action list, and runbook are current.
