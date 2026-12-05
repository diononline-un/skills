# Skill anatomy: the house standard for do-* skills

Distilled from three reference packs: Matt Pocock's skills (minimal, sharp), gstack (gates, evals, anti-sycophancy) and Addy Osmani's agent-skills (spec-strict, anti-rationalization, verification). Every new skill in this repo meets this list before it lands on `main`. `scripts/validate.py` checks the mechanical parts.

## Layout

```
skills/do-<name>/
  SKILL.md              # the procedure, < 500 lines (aim for < 150)
  references/*.md       # detail loaded on demand, one level deep
  scripts/              # deterministic helpers (optional)
docs/do-<name>.md       # human page
evals/do-<name>/cases.json
```

## Checklist

1. **Name:** `do-<name>`, kebab-case, the same as the folder, at most 64 characters.
2. **Frontmatter:** spec fields only (`name`, `description`, optional `license`, `compatibility`, `metadata`, `allowed-tools`, `disable-model-invocation`). Vendor extras go under `metadata`.
3. **Description**, at most 1024 characters:
   - *what* it does, in the third person, then "Use when …" with literal user phrases (in German and English)
   - "Do not use when …" for near-misses
   - no process steps, or the model follows the summary instead of the skill
4. **Invocation is a decision:** model-invoked (a rich description) or user-invoked (`disable-model-invocation: true`, a one-line description).
5. **Progressive disclosure:** the core flow lives in SKILL.md. Catalogues, examples and templates go in `references/`, each with an explicit "read X when Y".
6. **Gates:** clear stop points ("end your turn", "done when …"). Never act on an assumption the skill exists to remove.
7. **Red flags table:** the temptations the model will feel, each with the reality.
8. **Done when:** a checkbox list a reviewer can verify from the transcript.
9. **Facts vs. decisions:** the agent looks up facts itself and asks the user only for decisions.
10. **Model-neutral:** describe capabilities, not tool names, so the skill runs in Claude Code, OpenCode and other harnesses.
11. **No PII:** no client, person or place names in a public repo. Personal data lives in a PII-free profile, or not at all.
12. **Evals:** positive and negative trigger prompts, plus at least one behaviour case with `expectations[]`.
13. **Human doc page:**
    - What it does (its defining constraint)
    - When it kicks in
    - Example
    - Install
    - It's working if
    - Files
14. **Earn its place:** if a skill doesn't measurably change outcomes, cut it.
