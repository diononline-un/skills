# Skill ideas

Workflows that keep coming up in past sessions, ranked by frequency × cost when done ad hoc. The counts are the number of sessions in which the workflow was seen: about 40 Claude Code sessions, 30 OpenCode and 34 DeepSeek-Harness samples, plus frequency counts over 150 DeepSeek-Harness main sessions.

| # | Skill (working name) | Seen | Why a skill | Sketch |
|---|---|---|---|---|
| 0 | **do-issue-package** | 30 (dsh) | The same 1,300+ character start prompt ("read AGENTS.md, the architecture doc and package X …") was pasted 30 times. | Capsule: worktree, test DB, scope guard (only the named files), tests, commit, push, report. The prompt becomes `/do-issue-package D0-b`. |
| 1 | **do-design** | 6+ | Already exists in a separate repo. It was referenced in sessions where it wasn't installed, so Claude improvised. | Move it here so `install.sh` puts it everywhere. Design audit with screenshots, scores and a swap test. |
| 2 | **do-handover** | 7 + 19 (dsh) | Start prompts for a builder agent (dsh, Kimi, …) and handover docs for a parallel or next session get rewritten every time. Missing "you must start X" steps stalled whole pipelines. | Fixed template: goal, done criterion, issues, branch, how to verify, and **who starts what**. Output is a versioned prompt file in the repo. |
| 3 | **do-wrap-up** | 4 | Session close (docs, merge side branches to main, delete branches) is done by hand every time, and failed on remote branch deletion each time. | Checklist plus branch audit plus handover note. Knows the platform's push limits upfront. |
| 4 | **do-lead-sites** | 3 long sessions | The most expensive workflow: a missing goal led to a wrong build, and a missing quality bar led to hundreds of generic concepts plus a one-day idle loop. | Lead → concept → builder → audit → publish with QR. Built-in **pilot gate**, quality checklist (via do-design) and an idle-exit rule for loops. |
| 5 | **do-prd** | 3 | "Grill me → PRD → dev plan → GitHub issues" was requested 3×, with no grill skill installed. | Grill in rounds, write the PRD with an explicit v1 cut and out-of-scope list, then issues with acceptance criteria. |
| 6 | **do-orchestrate** | 4 | Controller/builder/reviewer setup across models (Claude plans and reviews, a cheap model builds) is reinvented per project. | Roles, integration branch, review gates and cost guardrails. Pairs with do-handover. |
| 7 | **do-release** | 3 + 9 (dsh) | Review → fix → merge → deploy → changelog arrives in bites. | One flow with explicit approval gates for merge and prod, and a changelog or announcement post. |
| 8 | **do-audit** | 3 | Repo, security and GDPR audits across all own repos (secret scan, quality, "am I good at vibecoding?"). Great reports, but follow-up actions were never commissioned. | Fixed phases. Findings table split into "fix now" vs. "needs decision", **with the follow-up built in** (rotate keys, purge history). |
| 9 | **do-preflight** | 2–3 | Browser or desktop tasks stalled for 50+ minutes because an extension wasn't connected, or a cloud session couldn't reach local apps. | Before tool-heavy tasks: check reach (extension, connector, local vs. cloud) and say what's missing in one line. Could also fold into do-whetstone's "can't reach it" blocker. |
| 10 | **do-ui-iterate** | 2 long sessions (~25 rounds each) | UI tweaks via screenshots drift through 15–25 rounds when the target is "sexier", and elements are misnamed. | Name the elements first (labelled screenshot), agree on a reference, then batch the changes and verify with screenshots. |
| 11 | **do-status** | 4 + many read-only status checks (dsh) | "Is this local, pushed or live? What was the IP again?" asked from memory. | One command: git state, open PRs, deploy state, key infra facts from a project notes file. |
| 12 | **do-buy-vs-build** | 2 | Licence and build-vs-buy checks for open-source parts (AGPL limits, commercial use), plus a hosted scheduler that ended up replacing ~470 lines of custom code. | Compare existing services and OSS against building, licence check, recommendation. |

| 13 | **do-deploy** | 5 (dsh) + 2 | Demo deploys failed three ways (registry permissions, sudo, missing compose file), and sessions were restarted instead of the prompt being fixed. The user's best deploy prompt already exists as a template. | Preflight (write test, path, compose), Docker deploy, external check, "stop after two failed attempts", rollback. Also covers the dev server over Tailscale (8 dsh sessions): `0.0.0.0`, `allowedHosts`, detach, health check. |
| 14 | **do-rice** | 8/30 (OpenCode) | Linux desktop changes (compositor, theme, shell) always need the same safety net, and direction changes pile up. | Snapshot → apply → visual check → rollback, plus a one-line decision log so later wishes don't undo earlier ones. |
| 15 | **do-install** | 6/30 (OpenCode) + 3 | AUR, AppImage, Flatpak and GitHub installs all need the same follow-up work. | Install, autostart, desktop entry, verify. |

| 16 | **do-review** | 1 (work) + several | An independent second-agent code review was requested by an unresolvable tool name, and the review turned up 12 findings. | Fixed review prompt with severities, run by a fresh subagent. No tool name to remember. |
| 17 | **do-skill-release** | 2 (work) | Shipping a skill: an English README with reasoning, a PR after a reference PR, a team page with graphics, a pitch message in German. | Templates for the README, PR text, team page and pitch. Pairs with docs/skill-anatomy.md. |

Smaller, one-off candidates:
- Docker single-command deploy to a VPS (port, password, registry limits).
- Browser extension: wire up a new shop or agent site (DOM capture, per-site config), plus store submission (seen 3×).
- Linux tool installs and desktop troubleshooting (Arch/CachyOS, seen 3–5×).
- Google Business Profile copy rules.

**Recommended next:** do-issue-package (it replaces a prompt you paste 30 times, and is almost written already), do-design (move it in), then do-handover with do-status. do-deploy is next, built from your own best deploy prompt.
