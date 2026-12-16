<p align="center">
  <img src="nautilus.jpg" alt="Nautilus shell" width="220">
</p>

# Nautilus

**Ask your coding agent to show what changed for the user.**

Nautilus is a collection of skills, agent roles, and project templates for Pi, Claude Code, and Codex. Use one skill to tighten a spec or run a whole project in small, reviewable phases. The skills are instructions your agent follows, not a service with access to your repository.

[Quickstart](#quickstart) · [Pi workflow](#the-pi-workflow) · [What counts as done?](#what-counts-as-done) · [Optional code proofs](#optional-code-proofs) · [Skills](skills-index.md) · [Agents](agents-index.md)

## What counts as done?

Say you ask for a **Save draft** button. A green build tells you the app compiles. A screenshot tells you the button exists. Neither tells you whether your work survives a refresh.

A useful acceptance check is: **save a draft, reload the page, reopen it, and compare the text.** Then check what happens if saving fails. Does the app keep the text and tell the user it wasn't saved?

For each important result, the agent records what it expected, what it observed, how to repeat the check, and where to find the evidence. A short note can be enough. Keep credentials and private data out of reports.

| Status | Meaning |
| --- | --- |
| **VERIFIED** | The observed result meets the requirement. |
| **FAILED** | The result contradicts the requirement. |
| **BLOCKED** | A permission, tool, or other prerequisite is missing. |
| **NOT VERIFIED** | The check didn't run, or the evidence is stale or inconclusive. |

Only **VERIFIED** counts toward completion of a required outcome. If a repair changes the behavior under review, check it again.

## Quickstart

Choose the tools you use. Run the examples below from a Nautilus checkout. Review the installer scripts first. They download files from GitHub, default to `main`, and support `--ref` to select a revision.

```sh
git clone https://github.com/tcbuilds/nautilus.git
cd nautilus
```

### Pi

```sh
sh install-tools.sh --dest "$HOME/.agents" --agents none --no-overwrite \
  --skills refine-spec,roadmap,pi-implement,pi-review,pi-review-scorecard,production-goal
```

Run `/reload` in an existing Pi session. For implementation and review, check the [Pi prerequisites](SECURE_DELIVERY_PACK.md#prerequisites) and [four reviewer models](skills/pi-review/SKILL.md#required-models) first. Use Pi Goal only if you want automatic continuation. **Neither OpenRouter nor Lean is required for ordinary reviews.**

### Claude Code and Codex

```sh
# Claude Code (includes the Codex review gate)
sh install-tools.sh --dest "$HOME/.claude" --no-overwrite --agents none --codex-profiles \
  --skills refine-spec,roadmap,claude-build,codex-review

# Native Codex (shares the user skill directory with Pi)
sh install-tools.sh --dest "$HOME/.agents" --no-overwrite --agents none --codex-profiles \
  --skills refine-spec,roadmap,codex-implement,codex-review
```

Choose the command for your agent. If you already installed the Pi set, omit `refine-spec,roadmap` from the Codex list. The Claude build workflow uses the Codex review gate, so configure the Codex CLI before building. The Codex profile option also installs profiles under `CODEX_HOME` or `~/.codex`. See the [Secure Delivery Pack](SECURE_DELIVERY_PACK.md) for runtime requirements and agent roles. Check `sh install-tools.sh --help` for filters. Without `--no-overwrite`, the installer replaces selected skill directories. Back up local edits first.

### Project standards

```sh
sh install.sh --dest /path/to/your/project --lang rust,python,typescript
```

Replace the path and choose the languages you need. This adds [project rules](templates/claude-rules/) under `.claude/rules/`. See `sh install.sh --help` for options. For manual installation, copy only the [skill directories](skills/), [agent files](agents/), or [templates](templates/) you need from your checkout.

## The Pi workflow

Start where your project is. If you already have a plan, go straight to the audit.

| Step | Run in Pi | What happens |
| --- | --- | --- |
| 1. Define success | `/skill:refine-spec idea.md` | Clear up important decisions, failure cases, and limits. |
| 2. Make a plan | `/skill:roadmap` | Turn the spec into `implementation_plan.md` with useful milestones and checks. |
| 3. Audit the plan | `/skill:roadmap analyze` | Find missing requirements, extra work, and gaps in verification without editing files. |
| 4. Build a phase | `/skill:pi-implement phase` | Implement the next phase, verify the results, and run independent review. |
| 5. Compare reviewers | `/skill:pi-review-scorecard` | Inspect local history, including confirmed findings, completion rates, time, and estimated costs. |

Resolve material gaps before building. Use `/skill:pi-implement` for one task or `/skill:pi-implement all` for the remaining plan. For an existing diff, run `/skill:pi-review` directly. You don't need a second review just because implementation finished.

[Pi Review](skills/pi-review/SKILL.md) sends the same complete diff to four independent reviewers. The parent agent checks their claims against the evidence and records the [scorecard](skills/pi-review-scorecard/SKILL.md). An optional classifier can advise the parent. Keep `~/.local/state/pi-review/history.sqlite3` private.

### Let Pi continue between phases

After the plan audit, use `/skill:production-goal` **instead of** starting a manual build. It prepares a project-specific goal file. Read it, check the permissions and limits, then submit the command it prints, usually `/goal production-goal.md`.

[Production Goal](skills/production-goal/SKILL.md) tells the supervisor to check the repository on resume, finish outstanding verification, and keep enough evidence for another session to continue. Creating the file does not start work. Publication and live changes need separate authority.

## Optional code proofs

A normal check asks, “Did this work for the inputs we tried?” A mathematical proof asks, “Does this rule hold for **every** input covered by these assumptions?”

Suppose you want to sort a list without losing any items. Returning an empty list would satisfy “the output is sorted.” The rule also needs to say **keep every input item, including duplicates**. That’s why reviewers check the rule itself as well as the proof.

Nautilus can use [Meta Code Proof](https://github.com/facebookresearch/code-proof) for selected high-risk rules. Install it separately using [Meta's instructions](https://github.com/facebookresearch/code-proof#install). It is not bundled with Nautilus. Use a Python 3.11+ environment and the Lean version pinned by the skill. If your default Python is older and you use `uv`, you can check Breeze setup without changing the system Python:

```sh
(cd "$HOME/.agents/skills/code-proof" && \
  uv run --no-project --python 3.12 bash scripts/preflight.sh --lane breeze)
```

Preflight can download tools and build libraries. It does **not** prove anything about your application. Only run trusted code or use an isolated environment.

| Mode | When it helps | What a successful proof covers |
| --- | --- | --- |
| Breeze | A small calculation or function | A simplified model of the function. |
| Flight | A rule spanning several functions | A translation using a tested but incomplete language model. |
| Cert | A supported C program on Linux x86-64 | Extracted C under CompCert's formal rules and stated assumptions. |

Try asking: *“Identify one important rule in this calculation. Explain what Breeze could check, what it would miss, and the expected cost before starting.”*

Agree on the rule, mode, and budget first. The agent reports **PROVED**, **REFUTED**, **INCONCLUSIVE**, or **NOT ATTEMPTED** separately from observed behavior. A model can be wrong. Check counterexamples against real code when safe, and never replace a required runtime check with a proof.

## Explore the playbook

- **Plan:** [Discovery](workflow/00-discovery.md) · [Spec refinement](workflow/01-spec-refinement.md) · [Project setup](workflow/02-init.md) · [Roadmap](workflow/03-roadmap.md)
- **Deliver:** [Build](workflow/04-build.md) · [Incident response](workflow/05-incident-response.md) · [Retrospective](workflow/06-retrospective.md) · [Maintain the playbook](workflow/07-maintaining-the-playbook.md)
- **Reference:** [Skills](skills-index.md) · [Agents](agents-index.md) · [Token economy](token-economy.md) · [LGTM](https://github.com/tcbuilds/lgtm)
- **Contribute:** [Contribution guide](CONTRIBUTING.md) · [Security policy](SECURITY.md) · [MIT license](LICENSE)
