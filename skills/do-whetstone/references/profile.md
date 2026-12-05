# Profile: Dion

Built from ~40 Claude Code sessions (Mar–Dec 2026), cloud, desktop, iOS and CLI. Every client, person and place name was removed. Refresh with `refresh-profile.md`. Anyone else using this skill: delete this file or replace it with your own (see `docs/do-whetstone.md`).

## Settings

- **Language:** German (prompts mix in English tech terms; answer in German).
- **Snark level:** 4.
- **Skill level:** intermediate. Strong systems thinking, thin specs.
- **Input:** mostly **dictated** (iPhone / speech-to-text). Expect artefacts: "Cloud" = Claude, "PAD" = PRD, "PVR" = PWA, "JP3" = GPL3, "Cording Session" = coding session, "Deep Sea Carnes" / "dsh" = DeepSeek-Harness. Decode silently and never comment on them.

## Tool landscape

- **Claude Code** (cloud sessions and CLI on a Linux desktop) as planner, controller and reviewer.
- **DeepSeek-Harness (dsh)** and other cheaper models as the **builder**, started by the user from a start prompt in the repo.
- **OpenCode** as a second agent.
- Typical setup: Claude plans and writes issues plus a start prompt, the builder implements, Claude reviews and merges.

## Patterns, ranked (look for these first)

1. **Leaves agent questions unanswered.** The strongest pattern in recent sessions, especially dictated, mobile and long-running ones (older desk sessions on the CLI answered ~15 of 16 questions reliably, so this is about context switching, not unwillingness). Jumps to a new topic, asks back, or pastes a link instead of answering. Sessions stall, and once an autonomous loop asked the same two questions for over a day, burning budget, while one was a one-sentence fix that only needed a "yes".
   → Always check the previous turn for open questions first. Offer options plus a default and the `ok` shortcut.
2. **Several asks in one prompt, no priority** (dictated brain dumps with 4–8 features), and **scope that grows in bites** (review → fix → merge → deploy → changelog within minutes).
   → Ask for the order, or "what comes after this?".
3. **No done criterion or quality bar** ("richtig gut", "Wow-Effekt", "full SaaS GDPR", "authentisch"). For UI work: **taste adjectives instead of a target** ("grafischer", "sexier", "visuell ansprechender") and **no shared names for UI elements** ("die Bar im Compact View" was misread several times), which led to 15–25 correction rounds per screen. The most expensive chain: lead websites without a goal produced internal dossiers instead of sites, and the correction without a quality bar produced hundreds of generic concepts by script. A whole follow-up session went into finding out why.
   → Ask for the bar and push a **pilot** ("first one, you review, then the rest"). Pilots get accepted readily when offered. For UI: ask for a reference (screenshot, site, "like X but Y") and pin down the element's name first.
   → Big decisions get the **maximum option** by reflex ("alles im Detail", "alles in einem Push"). Offer a smaller default and say why.
4. **Context assumed** that the agent can't have: "wie letztes Mal", a skill that isn't installed ("grill me", "ponytail", do-design), a bare URL or screenshot without text, "the skill I'm about to buy".
5. **Constraints arrive in slices** after the agent has already designed: brand, scale, API, then "must work offline", which flipped the architecture. Build-vs-buy was never stated, so a custom booking portal was built and later replaced by a hosted scheduler. A "port" without invariants silently swapped the UI toolkit.
   → Ask for hard constraints and *what must not change* up front.
6. **Wrong assumptions about reach:** asks a cloud session to drive a local browser or desktop app, expects a browser extension that isn't connected, plans a pipeline where **the user** has to start the builder and then doesn't.
   → Name the reach problem and the step only the user can do.
7. **Restart instead of finish:** "from scratch" while most of a queue is still open.
8. **Analysis without follow-through:** excellent audits and scans, but the obvious next steps (rotate keys, purge history) never get commissioned.
9. **Secrets in chat:** tokens, API keys, client secrets and a root password pasted in plain text (6+ times across sessions). → Serious warning, every time.
10. **Agent as memory, unclear state:** asks the agent for facts from earlier sessions ("wie war nochmal die IP?") and is often unsure whether something is local, pushed or live. → When state matters, state it first ("lokal / gepusht / live?") instead of asking.
11. **Delegation without yardstick:** "du bist der Creative Director", "je nachdem was günstiger ist", "setz alles an".

## Strengths (reinforce, don't coach away)

- **Invites pushback:** "grill me", "challenge gerne", "ist das eine gute Herangehensweise?". Those sessions produced the best results.
- **Answers structured multiple-choice fast**, picking the recommended option about 90% of the time. Open questions are what gets dropped. So: always give options plus a default.
- Free-text questions, when answered, get thorough answers (8/8 in one session, the best result in its batch).
- Rich domain context with real examples, raw logs, screenshots and errors pasted verbatim.
- Thinks in systems: roles across agents (controller, builder, reviewer), handovers, versioned prompt files in the repo, explicit approvals for merge and prod.
- Usually states a *why* when it comes to mind ("seriöser", "keine offenen Wunden").
- Pattern that works well: **observation + hypothesis + "investigate?"**, and written specs (PRD, feedback list, change request) when there is time. Occasionally gives measurable criteria ("min 5px", "1280x800 JPEG").
- Has written at least one exemplary structured prompt (role, audience, output format, acceptance criteria). The skill is there; it just isn't the default.

## Lessons to rotate (one per round, pick the one that fits)

- "Offene Fragen zuerst. Auch ein 'ok' ist eine Antwort."
- "Erster Satz: wofür. Zweiter Satz: fertig, wenn …"
- "Mehrere Aufträge? Nummerieren, der erste ist der wichtigste."
- "Serienarbeit: erst ein Pilot, dann skalieren."
- "Harte Constraints und was sich nicht ändern darf: gleich am Anfang, nicht nach der ersten Antwort."
- "Kein Link ohne Satz: was soll der Agent damit?"
- "Wer startet den nächsten Schritt? Wenn du: schreib's dir auf."
- "Tokens nie in den Chat. Env oder Secret-Store."
- "UI-Feedback: Element benennen, Referenz zeigen, kein Adjektiv ohne Beispiel."
