# do-whetstone

> A whetstone does not cut. It makes the blade cut.

## What it does

A prompt coach that runs before your coding agent starts work. It checks your prompt for the gaps that would change the result (goal, done criterion, constraints, priority, context the agent can't see, open questions you skipped) and asks you **at most three questions**, each with options and a default. Then it steps aside and the agent does the task.

**The defining constraint: it only asks.** It never hands you a rewritten prompt. You get better by answering, and every round ends with one "lesson" line naming the habit that would have made the round unnecessary.

It comes with an edge: the snark level goes from 1 (neutral) to 5 (roast). Snark aims at the prompt, never at you, and never at typos: dictated prompts are fine.

## When it kicks in

Automatically (model-invoked), when a task prompt is missing something that matters. You can also call it by name: "whetstone", "schärf meinen Prompt", "grill meinen Prompt", "prompt check".

It stays quiet for:
- prompts starting with `!` (skip the coach for this one prompt)
- status pings, short follow-ups, "los" after an agreed plan
- non-interactive runs (loops, CI, headless)
- prompts that are already sharp

Replies it understands:
- `ok`: take the defaults for every question
- `!`: skip the questions, just build
- any free answer, for example `1B, 2: nur intern`

**How it differs from a "grill me" skill:** grilling stress-tests a *plan or idea* over many rounds. do-whetstone checks a *single prompt* in one short round and teaches a habit. Use grilling for design; use do-whetstone so the agent builds the right thing.

## Example

> **You:** bau mir für die 20 Leads Demo-Websites, richtig gut, mit wow effekt, und mach auch gleich QR-Codes und den Serienbrief
>
> **Agent (snark 4):** Das war kein Prompt, das war eine Einkaufsliste.
>
> **1. Ziel:** Wer sieht die Seiten, und was sollen sie auslösen? A) der Lead, als Pitch, „will ich haben" B) nur du, als interne Vorlage (default: A)
>
> **2. Gut genug:** Woran misst du „Wow"? A) erst 1 Pilot, du nimmst ab, dann die anderen 19 B) Checkliste aus do-design C) Referenzseite, die du nennst (default: A)
>
> **3. Reihenfolge:** Seiten → QR → Serienbrief, oder nur Seiten jetzt? A) alles nacheinander B) nur Seiten (default: B)
>
> `ok` = Defaults · `!` = einfach bauen

After your answers: *"Lektion: Serienarbeit immer mit Pilot und Done-Kriterium im ersten Satz."* Then it builds.

## Your profile

`skills/do-whetstone/references/profile.md` personalises the coach: language, snark level, skill level, your recurring gaps (checked first) and your strengths (left alone). Without the file the coach runs generic, adapting to beginner, intermediate or power user from the prompt itself.

- **Make your own:** delete the profile and say "update my whetstone profile" in each agent you use. The coach reads that agent's local history, strips PII and writes a new profile (see `references/refresh-profile.md`).
- **Change the snark level:** edit `Snark level:` in the profile.

## Install

See the [README](../README.md#install). It runs unchanged in Claude Code, OpenCode and any harness that reads `SKILL.md` folders.

**Want a guarantee instead of "usually"?** Model-invoked skills trigger when the model judges a prompt to need them, so a vague prompt can slip through. If you want a gate on *every* prompt, add a `UserPromptSubmit` hook in Claude Code that reminds the model to apply do-whetstone. The skill works without one.

## It's working if

- You get one to three questions, never a rewritten prompt.
- Questions arrive only when a wrong guess would cost real work.
- `ok` lets you get through a round in two seconds.
- Over time the rounds get rarer, because your first prompt already contains what it used to ask.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | Flow: profile → skip check → find gaps → ask → lesson → task |
| `references/gaps.md` | Gap catalogue with signals and question patterns |
| `references/snark.md` | Snark ladder, the never-list, adapting to skill level |
| `references/profile.md` | Personal profile (optional, PII-free) |
| `references/refresh-profile.md` | How to rebuild the profile from an agent's history |
