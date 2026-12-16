<p align="center">
  <img src="nautilus.jpg" alt="Nautilus shell" width="220">
</p>

# Nautilus

**A playbook for spec-driven software development with AI coding agents.**

Nautilus helps developers use Pi, Claude Code, and Codex throughout the software development life cycle. It includes project templates, instructions for coding agents, and specialist roles for implementation and review.

In spec-driven development, you describe the required behavior in a specification (spec) before you write code. The spec explains who needs the feature, how it should work, and which changes are outside the project scope.

Use the spec to plan each phase and decide how to check the results. When a requirement changes, update the spec and the affected tasks together. After release, use feedback from users and incident reports to improve the next version.

[Life cycle](#the-software-development-life-cycle) · [Quickstart](#quickstart) · [Pi workflow](#the-pi-workflow) · [Skills](skills-index.md) · [Agents](agents-index.md) · [Templates](templates/)

## The software development life cycle

Use the phase guides to connect requirements, implementation decisions, and release checks. For an existing project, start with the first phase that needs attention.

| Phase | What to do |
| --- | --- |
| [Explore the idea](workflow/00-discovery.md) | Identify the users, their problem, and the smallest useful change. Start with the [idea template](templates/idea-template.md). |
| [Write the spec](workflow/01-spec-refinement.md) | Define the expected behavior, limits, and failure cases. Give an example for each important requirement. |
| [Set up the project](workflow/02-init.md) | Record the coding rules, tools, and checks that apply to the project. |
| [Plan the work](workflow/03-roadmap.md) | Divide the work into small phases. Link each task to a requirement and a way to check it. |
| [Build and review](workflow/04-build.md) | Build one phase at a time. Review the changes and compare the results with the spec. |
| [Prepare for release](skills/release-readiness/SKILL.md) | Check the release risks, approvals, and rollback steps before you deploy. |
| [Respond to incidents](workflow/05-incident-response.md) | Assess the impact, restore service, and record what happened. |
| [Review the project](workflow/06-retrospective.md) | Identify what worked and what to change. Add reusable lessons to the [playbook](workflow/07-maintaining-the-playbook.md). |

### Example: Save a draft

A user wants to save a draft and finish it later. The specification defines two requirements:

- When the user reopens a saved draft, the editor must display the original text.
- If the save operation fails, the editor must keep the unsaved text.

The implementation plan must cover both requirements. If the plan describes only a successful save, add the missing failure case before development starts.

## Quickstart

Clone the Nautilus repository and review the installation scripts before you run them. The scripts download files from the `main` branch on GitHub unless you specify a different revision with `--ref`.

```sh
git clone https://github.com/tcbuilds/nautilus.git
cd nautilus
```

The `install-tools.sh` examples use `--no-overwrite` to protect existing skills. Without this option, `install-tools.sh` replaces the selected skill directories. Back up your local changes before you update them.

### Pi

```sh
sh install-tools.sh --dest "$HOME/.agents" --agents none --no-overwrite \
  --skills refine-spec,roadmap,pi-implement,pi-review,pi-review-scorecard,production-goal
```

If Pi is already open, run `/reload`. Before you build, check the [Pi requirements](SECURE_DELIVERY_PACK.md#prerequisites) and the [four reviewer models](skills/pi-review/SKILL.md#required-models). You do not need OpenRouter or Lean for an ordinary review.

### Claude Code and Codex

Choose one command. If you already installed the Pi skills, remove `refine-spec,roadmap` from the Codex list. Pi and Codex use the same skill directory.

```sh
# Claude Code (includes the Codex review gate)
sh install-tools.sh --dest "$HOME/.claude" --no-overwrite --agents none --codex-profiles \
  --skills refine-spec,roadmap,claude-build,codex-review

# Native Codex (shares the user skill directory with Pi)
sh install-tools.sh --dest "$HOME/.agents" --no-overwrite --agents none --codex-profiles \
  --skills refine-spec,roadmap,codex-implement,codex-review
```

The Claude Code build skill uses Codex for review. Configure the Codex CLI before you build. The `--codex-profiles` option installs profiles in `CODEX_HOME` or `~/.codex`. See the [Secure Delivery Pack](SECURE_DELIVERY_PACK.md) for tool requirements and agent roles.

For more options, run `sh install-tools.sh --help`. To install files manually, copy the [skill directories](skills/), [agent files](agents/), or [templates](templates/) you need.

### Project standards

Replace the example path with your project directory. Select the languages you use.

```sh
sh install.sh --dest /path/to/your/project --lang rust,python,typescript
```

This command adds [project rules](templates/claude-rules/) to `.claude/rules/`. The `install.sh` script keeps existing rules unless you use `--force`. Run `sh install.sh --help` for more options.

## The Pi workflow

Open your project in Pi and select the starting point that matches your current work. Start at step 1 with a draft specification or step 3 with an existing implementation plan.

| Step | Run in Pi | Result |
| --- | --- | --- |
| 1. Refine the spec | `/skill:refine-spec idea.md` | The agent asks about gaps and updates the draft. Replace `idea.md` with your file name. |
| 2. Make a plan | `/skill:roadmap` | The agent writes tasks and checks in `implementation_plan.md`. |
| 3. Check the plan | `/skill:roadmap analyze` | The agent reports missing requirements, extra work, and missing checks. It does not edit files. |
| 4. Build a phase | `/skill:pi-implement phase` | The agent builds the next phase, checks the results, and starts an independent review. |

Resolve gaps that affect the work before you build. Use `/skill:pi-implement` for one task or `/skill:pi-implement all` for the rest of the plan.

### Review a change

Pi Implement starts [Pi Review](skills/pi-review/SKILL.md) at the end of each phase. To review an existing change on its own, run `/skill:pi-review`.

Each of the four independent reviewers examines the complete set of changes against the approved requirements. The main agent checks each finding against the evidence and records the results. Run `/skill:pi-review-scorecard` to compare confirmed findings, review times, and estimated costs. Keep the [scorecard](skills/pi-review-scorecard/SKILL.md) database private: `~/.local/state/pi-review/history.sqlite3`.

### Let Pi continue between phases

If you use Pi Goal, you can replace step 4 with `/skill:production-goal`. This [skill](skills/production-goal/SKILL.md) writes a goal file. It does not start the work.

Read the file and check the permissions and limits. Then run the command the skill gives you, usually `/goal production-goal.md`. When work resumes, the agent checks the project files and completes any missing checks before it starts the next phase. Publishing changes or changing a live system requires separate permission.

## What counts as done?

Return to the draft example. A screenshot shows the **Save draft** button. It cannot tell you if the text survives a reload.

1. Save a draft. Reload the page and open the draft again. Compare the text with the original.
2. In a safe test environment, make the save fail. Check that the editor keeps the unsaved text.

For each requirement, record the expected result, the actual result, and the steps to repeat the check. Include a reference to the evidence so another developer can verify the result. Remove credentials and private data from reports.

| Status | Meaning |
| --- | --- |
| **VERIFIED** | The result meets the requirement. |
| **FAILED** | The result does not meet the requirement. |
| **BLOCKED** | A required tool, permission, or other resource is missing. |
| **NOT VERIFIED** | The check did not run, or the evidence is old or unclear. |

Each required result must be **VERIFIED**. If a repair changes the behavior, repeat the affected checks.

## Optional code proofs

Most projects need only the checks in the plan. For a critical rule, a mathematical proof can cover all inputs that meet a set of assumptions.

Suppose a function must sort a list and keep every item. An empty list is in order, even if the original list had ten items. A proof that checks only the order would miss the loss. Check both the order and the contents, including duplicates.

Nautilus does not include [Meta Code Proof](https://github.com/facebookresearch/code-proof). If you need it, follow [Meta's installation instructions](https://github.com/facebookresearch/code-proof#install). Use Python 3.11 or later and the Lean version that the skill specifies.

| Mode | Use it for | What the proof covers |
| --- | --- | --- |
| Breeze | A small calculation | A simplified model of the function. |
| Flight | A rule that spans several functions | A translation that models part of the programming language. |
| Cert | A supported C program on Linux x86-64 | The extracted C program under CompCert's rules and the stated assumptions. |

If you use `uv`, this command checks the Breeze setup without changing your system Python. The check can download tools and build libraries. Run it only with trusted code or in an isolated environment.

```sh
(cd "$HOME/.agents/skills/code-proof" && \
  uv run --no-project --python 3.12 bash scripts/preflight.sh --lane breeze)
```

Agree on the rule, mode, and budget before you start. The agent reports **PROVED**, **REFUTED**, **INCONCLUSIVE**, or **NOT ATTEMPTED**. A proof about a model does not replace a required check of the running software.

## More resources

- [Skill catalog](skills-index.md) · [Agent roles](agents-index.md) · [Project templates](templates/)
- [Token use](token-economy.md) · [LGTM](https://github.com/tcbuilds/lgtm) · [Secure Delivery Pack](SECURE_DELIVERY_PACK.md)
- [Contribution guide](CONTRIBUTING.md) · [Security policy](SECURITY.md) · [MIT license](LICENSE)
