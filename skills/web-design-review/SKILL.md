---
name: web-design-review
description: "Review the visual design and UX of websites, landing pages, and web apps in a browser. Use for a 10+20 audit, art direction, responsive mockups, interactive prototypes, faithful implementation, or visual verification across viewports. Routine frontend edits, SEO work, and isolated performance checks do not need this full workflow."
---

# Web Design Review

Judge how easily people reach their goals, what they see and feel along the way, and how the interface adapts to different conditions, in that order: a defect in function, data, or trust outranks a visual one. Preserve brand identity. Spend originality on one signature surface that grows from the product's main action, and use familiar web patterns and shared components everywhere else. If a local usability fix makes the page feel heavier or less distinctive, find a stronger solution. Write in English unless the user requests another language.

## Choose the stage

- **Full audit** by default. Read [audit.md](references/audit.md). Explore the live experience and deliver evidence, up to 10 product-wide recommendations, and up to 20 specific fixes. Leave product code unchanged. For a narrow request such as a single screenshot comparison, answer directly without a quota, full walkthrough, or new environment.
- **Design plan and mockups**. For requests to develop the findings, refine details, or act as an art director, read [design.md](references/design.md). Produce and critique responsive mockups and demonstrate interactions. Leave product code unchanged.
- **Implementation**. When asked to implement changes, read [transfer.md](references/transfer.md). Carry over the full approved scope, inspect the result in a browser, fix discrepancies, and capture it again.
- **Visual verification**. For a comparison alone, follow [transfer.md](references/transfer.md) in review-only mode. For a request to compare and fix, repeat the comparison after corrections.
- **Full cycle**. When explicitly asked, complete the stages through the requested boundary. Continue between authorized steps. If asked for a prompt or handoff only, deliver just that.

When resuming, recover the original task, latest owner feedback, accepted decisions, and actual permissions. Reuse existing work. Include previously implemented screens when asked for all screens. Recent discussion of one section does not narrow the original scope.

## Before the walkthrough

1. Read applicable AGENTS.md files and project rules. Find the brand guidelines, components and tokens, current mockups, previous reviews, role definitions, and data contracts. Verify the site version. Record a sanitized URL or route, environment, branch, and revision including local edits. Account for caching, service workers, flags, and experiments.
2. Open the site in an available browser, use the interface, and inspect the screenshots. Prefer an existing preview. If you need a local instance, use an authorized project workflow. CSS, DOM inspection, and lint reports alone cannot establish visual quality. With static materials only, give a useful critique and identify what remains unverified.
3. Before interacting with test data, check the environment, API, profile, and telemetry. For writes, use isolated local demo data, fixtures, or a test account. Keep test events out of production using supported controls. Preserve release analytics. Avoid real submissions, purchases, messages, and changes to other people's data on public sites. Keep secrets, tokens, personal data, and internal mockups private. Review fully synthetic restricted states as thoroughly as public ones.
4. Respect project limits on launches, branch ownership, and machine load. Where agent-slot applies, run finite heavy jobs through `agent-slot platform <seconds> -- <command>`. Preserve caches. Permission for a focused browser walkthrough does not authorize restricted builds, Storybook, full UI or end-to-end suites, or release gates. Publishing and production changes require a corresponding request.
5. Keep artifacts separate from product code according to project rules, for example in design-audit/, design-plan/, and design-review/. Preserve versions, relative links, a clear index, and original captures. Protect other contributors' work.

## Maintain one inventory throughout

Track coverage at two levels. First, count **flows and states**. Then count **each state at a specific viewport and input mode**. A desktop screenshot covers only the desktop case. Verify individual design decisions within each frame.

- Reconcile the site map, routes, nested surfaces, dialogs, editors, widgets, components, roles, data branches, previous mockups, and feedback. Give each entry a stable ID, user goal, the one primary action, entry point, steps, data, permissions, capabilities to preserve, original, target, and check. Include direct entry and return navigation.
- Define the matrix **before comparing**. Start with actual mockup dimensions and common audience devices. If unknown, use 390×844, 768×1024, and 1440×900 CSS px as initial probes. Exercise each distinct layout, short laptop windows, narrow widths down to 320 px, and wide screens where relevant. Find actual viewport and container breakpoints for important components. Inspect just below, at, and above each threshold and resize continuously between them. These probes do not prescribe CSS breakpoints.
- Distinguish viewport size, container width, page zoom, pixel density, touch, and mouse input. Prioritize supported engines by risk and availability. Label emulation separately from real-device testing. Skip irrelevant combinations while covering every explicitly requested variant.
- Keep missing states in the inventory with reasons and reproduction steps. Count identified, observed, designed, implemented, and verified states separately. Preserve the denominator when captures are missing. Apply equal scrutiny to later additions.
- When handing off, include the original brief, corrections, decisions, target list, rejected versions, environment, permissions, coverage, and open questions. Keep one writer per branch.

Show the strongest comparisons, verified counts out of totals, untested conditions, and remaining pre-release checks. Distinguish user evidence, observations, code findings, and hypotheses. Scores and recommendations are expert judgment: tie each hypothesis to the metric it should move and the test that would confirm it.
