# Phase 6 — Review the project

A retrospective is a short review of how the work went. Run one after each implementation phase and before the project moves to maintenance. After an incident, reuse the [postmortem](05-incident-response.md) instead of writing the same account twice.

## Compare the plan with the results

Read the approved requirements, outcome records, review findings, and release history. Separate observed results from assumptions. If a requirement changed, record who approved the change and why.

Use these questions for a team discussion or written notes:

1. What worked? Cite a change, decision, or check that helped.
2. What failed or took longer than expected? Identify the cause if you know it.
3. What surprised you? Which assumption did the evidence challenge?
4. What will you try next? State how you will know if it helped.
5. Who owns each action, and when is it due?

## Track delivery trends

For projects that deploy software, use these four measures to compare similar periods. Record the period, data source, and definitions. Use the same definitions each time.

| Measure | How to calculate it |
| --- | --- |
| Deployment frequency | Count production deployments per week. |
| Lead time for changes | Find the median time from a commit to its release in production. |
| Change failure rate | Divide deployments that required a rollback or urgent fix by total deployments. |
| Recovery time | Measure the time from incident detection until the impact was under control. |

Mark missing data as unknown. If there were no deployments, the change failure rate does not apply. Do not report zero failures as proof that no incidents occurred.

## Record the next action

Save the notes with the project. Add each action to the existing work tracker with an owner and due date. Review unfinished actions from the previous period.

## Exit criteria

The record explains what to keep, change, or investigate. Send lessons that apply to other projects to [Phase 7: Maintain the playbook](07-maintaining-the-playbook.md).
