#!/usr/bin/env python3
"""Structural checks for every skill in skills/.

Checks the portable Agent Skills rules that Claude Code, OpenCode and
`npx skills` all accept: folder name == `name`, kebab-case, DO prefix,
description <= 1024 chars, only spec fields at the top level, SKILL.md
under 500 lines, relative links resolve, and a doc page exists.

Usage: python3 scripts/validate.py   (exit 1 on any error)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC_FIELDS = {"name", "description", "license", "compatibility", "metadata",
               "allowed-tools", "disable-model-invocation"}
NAME_RE = re.compile(r"^do-[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"`(references/[^`]+\.md)`")


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fields = {}
    for line in m.group(1).splitlines():
        if line and not line.startswith((" ", "\t", "#")):
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


def check(skill_dir):
    errors = []
    md = skill_dir / "SKILL.md"
    if not md.exists():
        return [f"{skill_dir.name}: SKILL.md missing"]
    text = md.read_text(encoding="utf-8")
    fm = frontmatter(text)
    if fm is None:
        return [f"{skill_dir.name}: no frontmatter"]
    name = fm.get("name", "")
    desc = fm.get("description", "")
    if name != skill_dir.name:
        errors.append(f"{skill_dir.name}: name '{name}' != folder name")
    if not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{skill_dir.name}: name must be kebab-case, start with 'do-', <= 64 chars")
    if not 1 <= len(desc) <= 1024:
        errors.append(f"{skill_dir.name}: description length {len(desc)} not in 1..1024")
    extra = set(fm) - SPEC_FIELDS
    if extra:
        errors.append(f"{skill_dir.name}: non-spec top-level fields {sorted(extra)}")
    lines = text.count("\n")
    if lines > 500:
        errors.append(f"{skill_dir.name}: SKILL.md has {lines} lines (max 500)")
    for ref in set(LINK_RE.findall(text)):
        if not (skill_dir / ref).exists() and "profile.md" not in ref:
            errors.append(f"{skill_dir.name}: referenced file {ref} missing")
    if not (ROOT / "docs" / f"{name}.md").exists():
        errors.append(f"{skill_dir.name}: docs/{name}.md missing")
    return errors


def main():
    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    errors = [e for s in skills for e in check(s)]
    for e in errors:
        print(f"ERROR {e}", file=sys.stderr)
    print(f"{len(skills)} skill(s) checked, {len(errors)} error(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
