# Phase 2 — Set up the project

Make the project rules easy to find and follow. A new contributor must be able to start work without the previous conversation.

## Check what exists

Read the project instructions, contribution guide, security policy, and build configuration. Check which commands the project uses for local checks and continuous integration (CI). Reuse existing rules and tools. Do not replace project files with generated defaults.

## Record the working rules

Use the project’s existing guide. If there is none, choose a location that contributors can find. Include:

- The purpose of the project and the location of the approved spec.
- The commands to build, test, and check a change. List any required tools or permissions.
- The coding standards and any extra rules for specific files or directories.
- Who can edit, review, approve, publish, and deploy changes. Record any limits on delegation and data sharing.
- How to report a failed check and how to recover from a failed release.

Keep one authoritative copy of each rule. Link to it instead of copying it into several instruction files.

## Make the rules available

A person can read the guide directly. If you use an agent, check which files it actually reads. For example, some tools read `AGENTS.md` and Claude Code reads `CLAUDE.md`. If the tool does not load a rule, provide it with the task. Do not assume that a link alone loads the rule.

Use a setup command or a tool-specific template only if it matches project policy. Check the result for unsupported commands, fixed model names, and delegation rules before you adopt it.

## Record design decisions

For decisions that are costly to reverse, use an architecture decision record (ADR). Follow the existing convention or start with the [ADR template](../templates/adr-template.md) in `doc/adr/`. Record the alternatives, the decision, and its effects. If a decision changes, link the new record to the old one. Preserve the original reasons.

## Exit criteria

A contributor can find the spec, identify the applicable rules, and run the permitted checks. Record any setup limits before [Phase 3: Plan the work](03-roadmap.md).
