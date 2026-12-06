# do-skills

Agent skills by Dion Otto. Each skill is a folder with a `SKILL.md` in the open Agent Skills format, so the same folder runs in Claude Code, OpenCode, DeepSeek-Harness and any harness that reads skill folders.

| Skill | What it does |
|---|---|
| [do-design](docs/do-design.md) | UI and visual design against a binding `DESIGN.md`, with stdlib Python scripts for drift, source/copy tells, contrast, render audits and market research. Five commands: `do-design-review`, `do-audit`, `do-design-new`, `do-design-renew`, `do-crazy`. |
| [do-whetstone](docs/do-whetstone.md) | Prompt coach. Before the agent starts, it asks up to three sharp questions about what your prompt is missing, and never rewrites the prompt. Personalised by a PII-free profile, with snark levels 1–5. |

Planned and candidate skills: [SKILL-IDEAS.md](SKILL-IDEAS.md). House standard for new skills: [docs/skill-anatomy.md](docs/skill-anatomy.md).

## Install

**All agents, via symlinks** (recommended while iterating, because `git pull` updates everything):

```bash
git clone https://github.com/diononline-un/skills ~/code/do-skills
```

```bash
~/code/do-skills/scripts/install.sh
```

This links every skill into `~/.claude/skills/` and `~/.agents/skills/`:
- **Claude Code** reads `~/.claude/skills/`.
- **OpenCode** reads both folders, as well as `~/.config/opencode/skills/`.
- **DeepSeek-Harness** and other harnesses: point them at either folder, or pass a target: `scripts/install.sh ~/.config/<harness>/skills`.

**Claude Code plugin:**

```text
/plugin marketplace add diononline-un/skills
/plugin install do-skills@do-skills
```

**Per project:** copy or link `skills/do-<name>` into `<repo>/.claude/skills/` (Claude Code and OpenCode) or `<repo>/.opencode/skills/`.

## Repo layout

```
skills/do-<name>/      SKILL.md + references/ (+ scripts/)
docs/do-<name>.md      human page per skill
evals/do-<name>/       trigger and behaviour cases
scripts/validate.py    structural checks (run in CI)
scripts/install.sh     symlink installer
scripts/run-evals.py   trigger + behaviour evals via headless claude -p
```

## Validate and eval

```bash
python3 scripts/validate.py
```

```bash
python3 scripts/run-evals.py do-whetstone --jobs 6
```

The eval run needs a logged-in `claude` CLI and costs tokens. It writes `evals/<skill>/last-run.md`.

## License

MIT, see [LICENSE](LICENSE).
