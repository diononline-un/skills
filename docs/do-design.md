# do-design

> The paper decides; the skill provides the method.

## What it does

Design work with a **guardrail**: five commands, a lazy-loaded rulebook, a seven-field scoring system, and stdlib Python scripts for everything measurable, so the agent spends its context on judgment instead of reading CSS, calculating contrast ratios, or guessing what customers search for.

**The defining constraint: evidence and a binding `DESIGN.md` beat defaults.** A project's `DESIGN.md` (the paper) outranks the skill, every rule carries its reason, and measurable checks run outside the model's context via deterministic scripts.

## When it kicks in

Automatically (model-invoked) or by command name when designing, building, restyling, reviewing, auditing, or renewing a UI:
- `do-design-review` — "Does this match the paper?" (scoped to the diff, cheapest, run most)
- `do-audit` — "How good is this?" (seven-field score, P0–P3 findings, three-field work list)
- `do-design-new` — "Build X" (conventional, competent, on-paper; researches first on thin briefs)
- `do-design-renew` — "Redo this look" (new visual world while keeping product truth)
- `do-crazy` — "Something nobody in this sector would do" (off-distribution, after real research)

```text
do-design-new    conventional. direction -> confirm -> build                low risk
do-design-renew  replaces a world. audit -> research -> direction -> build  medium
do-crazy         research first, three worlds, client picks, full commit    high, by design
```

It stays out of pure backend logic, non-UI refactors, data-only scripts, and copy edits that leave layout and styling untouched.

## Example

```bash
python3 scripts/check-design.py
```

```text
design drift: 2 files scanned against DESIGN.md
P0 (1)  src/bad.css:5  gradient-text  background-clip: text
P1 (4)  src/bad.css:4  hex-outside-palette  #2563EB
        src/bad.tsx:3  tailwind-palette  bg-blue-500
```

In a `do-audit` report:

```text
Mode: Persuade · rendered at 1280/768/390
1 Hierarchy    3 - headline leads; the three CTAs below it compete
2 Legibility   4 - render: no contrast or size findings, 68ch measure
3 System       2 - scan inventory: radii 6/8/14, three scales in use
4 Craft        3 - render: row_misaligned on the pricing cards at 768
5 Content      2 - copy: W2 x4 ("seamless"), three unsourced figures
6 Usability    4 - task completes, errors recoverable
7 Distinction  1 - swap test fails: the copy fits any agency
63/100 Weak: a real pass first.
```

## Scripts

Requirements: Python 3.8+ (stdlib only). Chrome, Chromium, Edge or Brave for `render-audit.py`, `research.py profile`, and raster logos; everything else runs without a browser.

| Script | What it does instead of the model |
|---|---|
| `check-design.py` | drift from the paper's token block: hex/rgb/hsl/oklch colours, Tailwind palette classes, radii, spacing (incl. arbitrary values and JSX styles), fonts, gradient text, emoji icons, ungated animation. `--init` drafts a token block from code; `legacy:` tolerates retrofit leftovers; `skip:` excludes archives |
| `audit.py scan` | ~40 source tells (purple gradients, stock effect components, worn icon sets, placeholder avatars, layout-property transitions, third-party font CDNs incl. Fontshare API, missing focus styles, missing alt, disabled zoom, untouched browser surfaces, second-order palette defaults in OKLCH) plus a value inventory |
| `audit.py copy` | ~23 prose and microcopy tells (EN/DE hype words, AI-vocabulary density, negative parallelism, vague attribution, chatbot leftovers, open gap markers, generic CTAs, greetings, Title Case, sentence-rhythm variation) |
| `audit.py contrast` / `score` | WCAG ratios per mode from the paper; the weighted score, band and work list |
| `render-audit.py` | painted page at 1280/768/390 over DevTools protocol: sideways scroll with offending element, text overlap, squeezed/clipped text, composited contrast, tiny text, tap targets, misaligned card rows, heading order, alt, lang, and invisible keyboard focus. `--inject-css` tests a CSS fix live before deploying |
| `research.py` | `suggest`: real search phrasing from autocomplete · `profile`: competitor page facts · `logo`: logo colours by share with contrast and role hints · `arena`: are.na channels for a subject |
| `install-guardrails.sh` | installs `DESIGN.md` from template, the ~170-token agent block in `AGENTS.md`/`CLAUDE.md`, and copies `check-design.py` into the project |

Every script prints compact text and takes `--json`. Run the script suite:

```bash
python3 skills/do-design/tests/test_scripts.py
```

## Install

See the [README](../README.md#install). It runs unchanged in Claude Code, OpenCode, Cursor, Codex and any harness that reads `SKILL.md` folders.

To install the project-level guardrail in a repo (so any coding agent obeys `DESIGN.md` even without this skill loaded):

```bash
bash ~/.claude/skills/do-design/scripts/install-guardrails.sh /path/to/project
```

## It's working if

- Every command opens with one mode line (`Persuade`, `Operate`, `Read`, or `Experience`).
- Measurable facts (contrast, drift, tells, rendered overflow) come from script output, never estimates.
- `do-design-new` stops after the five-line direction before writing UI code; `do-crazy` shows three distinct worlds tied to research before building.
- Unchecked render fields are marked `u` (`unverified`, score 0) rather than guessed.
- Missing client facts stay as `[number needed]` / `[source needed]` / `[photo needed]` gap markers instead of invented specifics.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | Router: model, modes, command table, scripts, shared definitions, scoring, non-negotiables |
| `commands/do-*.md` | Step-by-step procedures for the five commands |
| `layers/00-craft-floor.md` | Non-negotiable craft floor loaded for every mode (contrast, layered depth, forms, browser surfaces, refuse defaults) |
| `layers/01-color.md` | 3-role + 1-accent system, OKLCH ramps, dark mode & pre-paint theme resolution |
| `layers/02-typography.md` | Type pairing, self-hosting (incl. Fontshare), left-aligned body, 13-point CSS pass |
| `layers/03-space-layout.md` | Scale, density, hero rules, padding proportions, CLS/sticky-header/touch-target safeguards |
| `layers/04-motion-states.md` | Purposeful motion, origin-aware `scale(0.95)` entries, touch-gated hover, 7 states, form validation timing, accessible toasts |
| `layers/05-voice.md` | Tone, microcopy, sentence rhythm, restore list, relative-to-absolute timestamps |
| `layers/06-research.md` | 10-step evidence protocol (autocomplete, competitor profiles, customer quotes, visual & motion references, anti-default gate) |
| `references/critique-rubric.md` | Cognitive load checks, Nielsen heuristics, personas, edge probes |
| `references/slop-catalog.md` | Judgment-only tells, density rule, false-positive guards |
| `references/interview.md` | Batched decision interview, red flags, retrofit workflow |
| `templates/DESIGN.md` | Binding design constitution template with machine-readable `TOKENS` block |
| `examples/01-two-papers.md` | Two contrasting filled `DESIGN.md` examples |
| `scripts/` | Deterministic stdlib Python measurement & guardrail scripts |
| `tests/` | Automated smoke tests and fixtures for the scripts |

## Why it is built this way

- **A guardrail, not a style guide.** Design docs fail when they are unread, vague, or self-contradictory. `DESIGN.md` is small, versioned, single-source, and mechanically checked.
- **Layered and scripted, because context is finite.** `SKILL.md` is a compact router; layers load only when named; measurement runs in scripts outside the prompt.
- **Evidence before defaults.** Thin briefs trigger research (search phrasing, competitor profiles, real reviews, material nouns) instead of falling back on templates.
- **Narrow checks.** Scripts report only what is mechanically unambiguous; judgment stays with the model and the seven-field score.
- **Left out on purpose:** a component library (every project has one), framework-specific advice (ages badly), an LLM-based slop detector (deterministic beats probabilistic), and Playwright/npm dependencies (scripts speak Chrome DevTools Protocol directly).

## Sources and credits

Skill files carry no inline citations so they stay lean; attribution lives here.

| Source | Licence | Contributed |
|---|---|---|
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache 2.0 | mode taxonomy (Persuade/Operate/Read/Experience), craft floor structure, lazy-load architecture, guardrail-as-hook pattern, critique rubric and personas |
| [SalvatoreCampagnese/unslop-skill](https://github.com/SalvatoreCampagnese/unslop-skill) | MIT | tell catalog, "density not presence", brand config over checklist, second-order defaults |
| [heydamir/unslop](https://github.com/heydamir/unslop) | CC BY 4.0 | ordered build passes, real token values, five-line direction, "quiet chrome, rich content" |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | MIT | `scale(0.95)` entries, origin-aware popovers, transitions over keyframes, touch-gated hover, `:active` press feedback, `flex-shrink: 0` on avatars, relative-to-absolute timestamps, toast tab-visibility pause |
| Dan Liu (*10 practical tips for text layout / choosing colors*, 2022) | public threads | baseline alignment for mixed text sizes, horizontal-over-vertical button/toast padding, left-aligned body copy, right-aligned table numbers |
| Josh Comeau (*Designing Shadows in CSS*) | article | layered contact + ambient shadows |
| Wikipedia, *Signs of AI writing* (WikiProject AI Cleanup) | CC BY-SA 4.0 | prose tells, "restore these" list and do-not-flag list behind `audit.py copy` |
| Refactoring UI (Wathan, Schoger) | book | hierarchy from weight and colour, spacing scale discipline, empty space |
| The Design of Everyday Things (Norman) | book | affordances, signifiers, feedback, error recovery |
| Don't Make Me Think (Krug) | book | scannability, self-evidence, ancestor of the swap test |
| Laws of UX (Yablonski) | book/site | Fitts, Hick, Jakob, Doherty (~400 ms threshold) |
| Nielsen's 10 usability heuristics (NN/g) & Baymard Institute | method / research | heuristic scoring, error prevention (separating destructive actions), "reward early, punish late" form validation, persistent form labels |
| Cowan (2001), revising Miller (1956) | paper | working memory of about four items |
| WCAG 2.2 | standard | contrast (1.4.3), target size (2.5.8 / 2.5.5), focus not obscured / `scroll-margin-top` (2.4.11), timing adjustable / pausable toasts (2.2.1), keyboard forms (2.1.1) |
| Björn Ottosson, OKLab | published formulas | OKLCH conversion used in the scripts |
| 20 principles of UX and animation | article | anticipation, follow-through, timing, stagger |
| Fontshare (ITF), land-book.com, cosmos.so, are.na, savee.com, mobbin.com, 60fps.design | services | self-hostable font source and visual/motion reference sources in `layers/02` and `layers/06` |
| Google Autocomplete | service | real search phrasing in `research.py suggest` |
