# Web Design Review

A skill for AI coding agents that support SKILL.md. It covers visual UX audits, responsive mockups, interactive prototypes, and design verification in the browser.

A catalog matches its desktop mockup. On mobile, opening an item and going back clears the filters. On tablet, the design calls for two columns but provides no reference image. The skill separates these checks so you can see what a screenshot proves, what needs a live interaction, and what you can verify against a layout rule.

## Install

On macOS or Linux, clone the repository and link the skill folder into the skills directory of your agent. The examples below are for Codex and Claude Code; other agents that read SKILL.md work the same way. These commands assume you have no existing skill with the same name.

```sh
git clone https://github.com/luzanovdm/web-design-review.git
cd web-design-review

# Codex
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
ln -s "$PWD/skills/web-design-review" "${CODEX_HOME:-$HOME/.codex}/skills/web-design-review"

# Claude Code
mkdir -p "$HOME/.claude/skills"
ln -s "$PWD/skills/web-design-review" "$HOME/.claude/skills/web-design-review"
```

Start a new session in your web project. Call the skill by name, for example `$web-design-review` in Codex or `/web-design-review` in Claude Code. To update the skill, run `git pull --ff-only` in this repository.

## Example prompts

**Audit**

> $web-design-review Audit the site in a browser. Walk through the main flows on mobile and desktop, check intermediate widths, and try keyboard navigation. Give me up to 10 product-wide recommendations and up to 20 specific fixes, ranked by impact. Leave the code unchanged.

**Design plan**

> $web-design-review Turn the audit into responsive mockups. Show current and proposed pages side by side. Prototype the primary flow, then review every design again as an art director before implementation.

**Implementation**

> $web-design-review Implement the approved mockups. Check how the layout adapts between reference sizes, fix discrepancies, and show the final comparisons.

**Verification only**

> $web-design-review Compare the catalog with its mockups at 390 and 1440 CSS px. Check the two-column rule at 768 px. Verify that filters survive a trip to an item and back. Leave the code unchanged.

## How verification works

The [skill](skills/web-design-review/SKILL.md) connects the [audit](skills/web-design-review/references/audit.md), [design plan](skills/web-design-review/references/design.md), and [implementation review](skills/web-design-review/references/transfer.md). A live walkthrough requires a browser and access to the relevant version of the site. With screenshots alone, the agent can review the visible interface.

The [local gallery generator](skills/web-design-review/scripts/review.py) uses Python 3.9+ and the standard library. It groups comparisons by viewport, accounts for PNG scale, overlays screenshots on mockups, and flags missing checks. The reviewer judges visual fidelity. See [the evidence register](skills/web-design-review/references/registry.md) for sample inputs and the command to run.

Keep screenshots, test profiles, and reports outside this public skill repository.
