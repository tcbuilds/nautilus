# Phase 7 — Maintain the playbook

Use project experience to improve Nautilus. A reusable change can be a clearer instruction, a project template, a skill, or an agent role.

## Decide what belongs in Nautilus

For a new skill or role, look for consistent results on at least two projects. For an existing entry, identify the failure or change in behavior that makes an update necessary. Keep project-specific decisions with the project.

Exclude material that depends on confidential data, private conversations, or access to a personal service. Do not publish private content just because a filter removed names.

## Prepare the change

1. Identify the approved source and revision. Compare it with the current Nautilus files. Preserve unrelated edits in both locations.
2. Separate shared instructions from tool-specific steps. Label any required platform, model, permissions, or external tools. Do not make a local preference a rule for every project.
3. Use the repository layout below. Include only the files needed to use the entry. Exclude backups, local history, and generated output.
4. Remove credentials, private paths, personal details, and internal project names. Inspect the complete change, including examples, scripts, and assets. A scan does not replace manual review.

| Entry | Nautilus location | Reference |
| --- | --- | --- |
| Phase guide | `workflow/` | [README](../README.md#the-software-development-life-cycle) |
| Template | `templates/` | [Template directory](../templates/) |
| Skill | `skills/<name>/SKILL.md` and required supporting files | [Skills index](../skills-index.md) |
| Agent role | `agents/<name>.md` | [Agents index](../agents-index.md) |

The [Nautilus Sync skill](../skills/nautilus-sync/SKILL.md) is optional. It reads a local Claude Code layout. If your source uses a different layout, compare and transfer the approved files directly. Check that the source and destination formats match before you overwrite anything.

## Verify and publish

Update affected links and index entries. Check the examples and instructions from a new reader’s point of view. For an installable entry, verify the files in a separate location before replacing a working copy.

Review the complete change. Commit and push only with permission. Verify the published revision and compare any local copies you update with that revision. If publication fails, keep the local changes and report the difference.

## Exit criteria

The entry works for its stated purpose, lists its requirements, and contains no private project data. Record what you verified and whether the change is local or published.
