# Profile: Dion

Built from three agents' histories (Aug–Dec 2026):
- ~40 Claude Code sessions (cloud, desktop, iOS, CLI)
- 30 OpenCode sessions
- 34 DeepSeek-Harness sessions
- 1 long Claude Code session from the work profile

Every client, person and place name was removed. Refresh with `refresh-profile.md`. Anyone else using this skill: delete this file or replace it with your own (see `docs/do-whetstone.md`).

## Settings

- **Language:** German. Prompts mix in English tech terms; answer in German.
- **Snark level:** 4.
- **Skill level:** intermediate, with a split personality:
  - **Builder prompts** (spec files, issue packages, deploys, status checks) are often reference grade.
  - **Conversational prompts** (dictated, on mobile, desktop tinkering, design feedback) are thin.

  The coach mostly earns its keep on the second kind.
- **Input:** mostly **dictated**. Expect artefacts and decode them silently:
  - "Cloud" = Claude, "PAD" = PRD, "PVR" = PWA, "JP3" = GPL3
  - "Cording Session" = coding session
  - "Deep Sea Carnes" / "dsh" = DeepSeek-Harness
  - "Yaw" = yes/approve
  - dropped umlauts ("wre", "htte")
  - `[unklar]` marks the user's own uncertainty

  Never comment on them. Ask only when a dictated **number, path or term** has two readings ("1:24 bzw. 1:25", "PAD" in a non-doc context).

## Tool landscape

- **Claude Code**, in cloud sessions and the CLI on a Linux desktop: planner, controller, reviewer.
- **DeepSeek-Harness (dsh):** the **builder**. Runs issue packages in worktrees, deploys, long loops and fan-outs of 100+ subagents. It is started by the user from a start prompt or a loop file in the repo.
- **OpenCode:** a desktop and sysadmin assistant (Linux ricing, mounts, SSH, games, installs), plus spec-first coding tasks.
- **Work context:** Claude Code desktop (separate work profile) for internal extensions, skills, PRDs and team docs, with a CX/sales audience.
- **Typical flow:** Claude plans and writes issues plus a start prompt → dsh builds → Claude reviews and merges.

## Patterns, ranked (look for these first)

1. **Answers with the next wish instead of a decision.** This is the strongest pattern in conversational sessions. In OpenCode, 9 of 25 structured questions got a new requirement instead of an answer, 4 got a blanket "ja" to an A/B question, and 4 got no answer at all. In Claude cloud sessions, questions were dropped or skipped over with a link. One autonomous loop asked the same two questions for over a day while burning budget, and one of them was a one-sentence fix that only needed a "yes".

   In builder sessions (dsh, older CLI) it is the opposite: 27 of 28 and 15 of 16 answered. So this is about flow and context switching, not unwillingness.
   → Check the previous turn for open questions first. Every question gets options plus a default, so that a bare "ja"/"ok" maps to the default and is no longer ambiguous.
2. **No done criterion or quality bar.**
   - Phrases like "richtig gut", "Wow-Effekt", "full SaaS GDPR", "gute Codequalität", "so weit wie möglich".
   - **Symptoms instead of a goal:** "keyrings checken", "es flackert", "gibt es Möglichkeiten …". It's unclear whether that means diagnose or fix, and verification is rarely requested.
   - **For UI and design:** taste adjectives instead of a target ("sexier", "billo", "ausgefallen", "geil"), and no shared names for UI elements. That led to 15–25 correction rounds per screen.
   - **The most expensive chain:** lead websites without a goal became internal dossiers, then hundreds of generic concepts. What finally worked was a *structural* rule (three declared page models, three different first screens), not a better adjective.

   → Ask for the bar. For symptoms: "nur Diagnose oder fixen, und woran prüfen wir's?". For serial work: a **pilot**. For design: a reference, or 2–3 structural differences, plus the element's name.
3. **Several asks in one prompt, no priority** (dictated walls of 5–10 wishes, `//`-separated one-liners), and **scope that grows in bites**. Desktop sessions in particular change direction several times (KDE → … → KDE). A VPS move ran 53 turns with no finished state.
   The same happens through **"+" follow-ups pushed in while the agent is still working**: 4 in one work session, each one silently widening the scope. Raw material (a long dump from another chat) gets pasted with no word on what to do with it.
   → Ask for the order, or "what comes after this?". For raw material: "einbauen, nur als Referenz, oder erst nach X?". In long sessions, suggest a one-line decision log.
4. **Autonomy without a budget.** "drück einfach durch", "Fragen ignorieren", "freie Hand bis Blocker". This works when paired with a decision log, max runs and a no-go list, and it once delivered 94 of 96 packages. Without those, runs have no natural end (a tournament ran for hours with no final report) and waits have no timeout (90 minutes of idle polling).
   → Ask for the stop rule, a max wait with a fallback, and what the agent must *not* decide alone.
5. **Context assumed** that the agent can't have:
   - "wie letztes Mal", "das Video von eben", "das AppImage"
   - "mach da weiter" (the wrong clone was picked)
   - a skill that isn't installed
   - a bare URL or screenshot without a sentence

   Pointing to spec files in the repo is *fine*, and one of the user's strengths.
6. **Constraints arrive in slices,** after the agent has already designed something:
   - "must work offline" flipped an architecture
   - build-vs-buy was never stated, so a custom booking portal was later replaced by a hosted scheduler
   - a "port" without invariants swapped the UI toolkit
   - "öffentlich" really meant "public but password-protected, then not"
   - **no fit check:** a work extension rebuilt break handling that the platform already had. Ask "gibt es das schon (Plattform, bestehendes Tool)?"
   - environment assumptions were never checked (write permissions, sudo, missing compose file), so the user restarted sessions instead of fixing the prompt

   → Ask for hard constraints, *what must not change*, and for environment-dependent tasks a preflight.
7. **Wrong assumptions about reach:**
   - a cloud session asked to drive a local browser or desktop app
   - an extension that isn't connected
   - sudo that the agent doesn't have
   - a pipeline where **the user** has to start the builder and doesn't
   - a GitHub connector assumed but not connected; a choice card answered with "I'll log in", but the login never happened, and the PR stalled
8. **Secrets and third-party PII in chat:** pasted dumps contained colleagues' names, a client name and internal prices, which must not end up in a skill or a public repo. Secrets: tokens, API keys, client secrets, app passwords, a Wi-Fi password and a root password, pasted in plain text 9+ times across all three agents. → Serious warning, every time.
9. **Restart instead of finish:** "from scratch" or "Konzepte neu" while most of a queue is still open.
10. **Analysis without follow-through:** excellent audits, but the next steps (rotate keys, purge history) never get commissioned.
11. **Ambiguous short words:** "PR" vs. "PRD" in the same conversation, and "zeig mal" meaning "erstell mal". Ask when two readings lead to different work.
12. **Agent as memory, unclear state:** "wie war nochmal die IP?", or unsure whether something is local, pushed or live.
13. **Delegation without yardstick:** "du bist der Creative Director", "je nachdem was günstiger ist", "mach doch selbst". A **maximum option** gets picked by reflex ("alles im Detail", "alles in einem Push").

## Strengths (reinforce, don't coach away)

- **Reference-grade builder prompts.** Point to these as "your own best format" when coaching:
  - **Coding package:** goal, the only files to touch, types, API paths, error cases, tests, report path. It went 18/18 and 119/119 green on the first try.
  - **Deploy:** goal ("I send the client the link"), branch, port range, env rules, checks, "stop after two failed attempts".
  - **Status check:** "answer only (1)(2)(3), change no files, max 25 lines".
- **Specs in files:** AGENTS.md, PRD, ADR, build plans, loop files. These carried runs of 90+ packages.
- **Verification and boundaries when deliberate:** tests, screenshots before the PR, CI gates, "one branch, no push, no merge", budgets ("max 20 runs").
- **Safety instinct with destructive work:** "explain first, then I say go", "don't touch my SSDs", "back up the skills first".
- **Invites pushback** ("grill me", "challenge gerne"), and answers multiple choice fast, picking the recommended option about 90% of the time. Open questions are what gets dropped.
- **Precise, short corrections** ("das ist F12 fullscreen, nicht meta m"). Rich raw context: logs, screenshots, errors pasted verbatim, and observation + hypothesis + "investigate?".
- **Material instead of description:** ZIPs, a reference PR, a reference page, a reference skill repo. Asks for a **check against the goal** ("erfüllt der Skill das bereits?") and states cost limits ("viel Tokenverbrauch").
- **Marks the end** ("job done", "passt") and flags own uncertainty (`[unklar]`).
- Thinks in systems: roles across agents, handovers, explicit approvals for merge and prod.

## Lessons to rotate (one per round, pick the one that fits)

- "Offene Fragen zuerst. Und antworte mit der Option, nicht mit dem nächsten Wunsch."
- "Dein Deploy-Prompt kann's doch: Ziel, Grenzen, Prüfung, Abbruch. Das gleiche Schema auch hier."
- "Erster Satz: wofür. Zweiter Satz: fertig, wenn …"
- "Symptom ist kein Ziel: 'Flackern weg, überlebt Reboot' ist eins."
- "Mehrere Aufträge? Nummerieren, der erste ist der wichtigste."
- "Serienarbeit: erst ein Pilot, dann skalieren."
- "Design: Struktur-Unterschiede statt Adjektive, Element benennen, Referenz zeigen."
- "Autonomie nur mit Budget: max Runden, max Warten, was du selbst entscheidest."
- "Harte Constraints und was sich nicht ändern darf: am Anfang, nicht nach der ersten Antwort."
- "Kein Link ohne Satz: was soll der Agent damit?"
- "Wer startet den nächsten Schritt? Wenn du: schreib's dir auf."
- "Tokens nie in den Chat. Env oder Secret-Store."
- "Nachträge bündeln: 'Zuerst X, danach Y, Z ist nur Info', statt drei '+'-Nachrichten."
- "Vor dem Bauen: gibt's das schon?"
