#!/usr/bin/env python3
"""Run the trigger and behaviour evals for skills against headless Claude Code.

For every evals/<skill>/cases.json:
  - triggers.positive / triggers.negative: run `claude -p <prompt>` in a fresh
    temp project with only that skill installed, and check whether the Skill
    tool was invoked for it.
  - behavior[]: run the prompt (with `setup` given as prior-conversation
    context), then let a second `claude -p` call judge each expectation.

Usage: python3 scripts/run-evals.py [skill ...] [--jobs N] [--only triggers|behavior]
Writes evals/<skill>/last-run.md and exits 1 if anything fails.
Needs the `claude` CLI logged in. Costs real tokens.
"""
import argparse
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TIMEOUT = 300


def run_claude(skill, prompt, tools="Skill,Read,Glob,Grep"):
    with tempfile.TemporaryDirectory(prefix="eval-") as tmp:
        skills_dir = Path(tmp) / ".claude" / "skills"
        skills_dir.mkdir(parents=True)
        (skills_dir / skill).symlink_to(ROOT / "skills" / skill)
        subprocess.run(["git", "init", "-q"], cwd=tmp, check=False)
        try:
            out = subprocess.run(
                ["claude", "-p", prompt, "--allowedTools", tools,
                 "--output-format", "stream-json", "--verbose"],
                cwd=tmp, capture_output=True, text=True, timeout=TIMEOUT).stdout
        except subprocess.TimeoutExpired:
            return False, "<timeout>"
    invoked, result = False, ""
    for line in out.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "assistant":
            for block in event.get("message", {}).get("content", []):
                if (block.get("type") == "tool_use" and block.get("name") == "Skill"
                        and skill in json.dumps(block.get("input", {}))):
                    invoked = True
        if event.get("type") == "result":
            result = event.get("result") or ""
    if "hit your" in result and "limit" in result:
        raise RuntimeError(f"usage limit reached: {result.strip()}")
    return invoked, result


def judge(prompt, response, expectations):
    numbered = "\n".join(f"{i + 1}. {e}" for i, e in enumerate(expectations))
    ask = (
        "You are grading an AI assistant's reply against expectations. Be strict.\n\n"
        f"USER PROMPT:\n{prompt}\n\nASSISTANT REPLY:\n{response}\n\n"
        f"EXPECTATIONS:\n{numbered}\n\n"
        'Answer with JSON only: {"results": [{"n": 1, "pass": true, "why": "..."}, ...]}')
    out = subprocess.run(["claude", "-p", ask], capture_output=True, text=True,
                         timeout=TIMEOUT).stdout
    if "hit your" in out and "limit" in out:
        raise RuntimeError(f"usage limit reached: {out.strip()}")
    start, end = out.find("{"), out.rfind("}")
    try:
        return json.loads(out[start:end + 1])["results"]
    except (ValueError, KeyError):
        return [{"n": i + 1, "pass": False, "why": "judge output unparseable"}
                for i in range(len(expectations))]


def run_skill(skill, jobs, only):
    cases = json.loads((ROOT / "evals" / skill / "cases.json").read_text())
    lines, failures = [f"# Eval run: {skill}\n"], 0

    if only in (None, "triggers"):
        trig = [(p, True) for p in cases["triggers"]["positive"]] + \
               [(p, False) for p in cases["triggers"]["negative"]]
        with ThreadPoolExecutor(jobs) as pool:
            results = list(pool.map(lambda c: run_claude(skill, c[0])[0], trig))
        lines.append("## Triggers\n\n| ok | expected | invoked | prompt |\n|---|---|---|---|")
        for (prompt, expected), invoked in zip(trig, results):
            ok = invoked == expected
            failures += not ok
            lines.append(f"| {'✅' if ok else '❌'} | {expected} | {invoked} | `{prompt}` |")

    if only in (None, "behavior"):
        def one(case):
            prompt = case["prompt"]
            if case.get("setup"):
                prompt = f"[Context from earlier in this conversation: {case['setup']}]\n\n{prompt}"
            _, reply = run_claude(skill, prompt)
            return case, reply, judge(prompt, reply, case["expectations"])

        with ThreadPoolExecutor(jobs) as pool:
            results = list(pool.map(one, cases["behavior"]))
        lines.append("\n## Behaviour\n")
        for case, reply, verdicts in results:
            lines.append(f"### {case['id']}\n\n**Reply:**\n\n> " + reply.replace("\n", "\n> ") + "\n")
            for exp, v in zip(case["expectations"], verdicts):
                failures += not v.get("pass")
                lines.append(f"- {'✅' if v.get('pass') else '❌'} {exp} — {v.get('why', '')}")
            lines.append("")

    lines.insert(1, f"Failures: {failures}\n")
    (ROOT / "evals" / skill / "last-run.md").write_text("\n".join(lines) + "\n")
    print(f"{skill}: {failures} failure(s), report in evals/{skill}/last-run.md")
    return failures


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("skills", nargs="*")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--only", choices=["triggers", "behavior"])
    args = ap.parse_args()
    skills = args.skills or sorted(p.name for p in (ROOT / "evals").iterdir() if p.is_dir())
    try:
        failures = sum(run_skill(s, args.jobs, args.only) for s in skills)
    except RuntimeError as err:
        print(f"aborted, results not valid: {err}", file=sys.stderr)
        sys.exit(2)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
