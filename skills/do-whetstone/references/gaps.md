# Gap catalogue

Each gap: **signal** (how to spot it), **ask when** (it changes the result), **don't ask when**, and question patterns with options. The patterns are starting points: adapt them to the prompt, never paste them verbatim.

The order is the priority. Stop at three questions.

---

## 1. Blockers

### 1a. Open questions ignored
- **Signal:** your previous turn ended with questions, a numbered decision list, or "Soll ich …?", and the new prompt neither answers them nor says "skip".
- **Ask when:** always. It is the most expensive gap: sessions stall for hours or days, and autonomous loops burn money asking the same thing.
- **Pattern:** "Vorher noch offen: <question in one line>. A) <option> B) <option> (default: <recommended>)". If several are open, list only the ones that block the new prompt and offer `ok` for the defaults on the rest.

### 1b. Secret in the prompt
- **Signal:** something shaped like a token or key (`ghp_`, `sk-`, `xox`, `AKIA`, long base64/hex strings, `password=`), or a private webhook URL.
- **Ask when:** always, first, and **without snark**.
- **Pattern:** "Dein Prompt enthält etwas, das wie ein <GitHub-Token> aussieht. Der liegt jetzt im Verlauf: bitte rotieren. Für den Agenten lieber über Env-Variable oder Secret-Store. Soll ich ohne ihn weitermachen?"

### 1c. Can't reach it
- **Signal:** the prompt assumes access the agent lacks: a local desktop app or browser from a cloud session, a skill that isn't installed, a private repo, a server without credentials, an extension that isn't connected. Or the plan needs a step **only the user** can do (start another agent, approve in an app, upload a file).
- **Ask when:** the task cannot succeed without it.
- **Pattern:** "Da komme ich von hier nicht ran: <X>. A) du verbindest <X> B) ich mache es ohne <X>, mit <limitation> C) ich schreibe dir die Schritte, du führst aus (default: B)."
- **Pattern (user step):** "Damit das läuft, musst du danach <Y starten>. Machst du das, oder soll ich so planen, dass es ohne geht?"

---

## 2. Goal
- **Signal:** a verb and an object, no purpose: "baue Lead-Seiten", "mach das OS-agnostisch", "add animations". Or a bare link or tool name.
- **Ask when:** two plausible purposes would produce different artefacts (internal dossier vs. demo site; marketing page vs. prototype).
- **Don't ask when:** the purpose is obvious from the repo or earlier turns.
- **Pattern:** "Wofür ist das Ergebnis, und wer sieht es? A) <audience 1, outcome> B) <audience 2, outcome> C) nur intern / Test."
- **Symptom instead of goal** ("es flackert", "check mal meine keyrings", "gibt es Möglichkeiten …"): "Nur Diagnose oder auch fixen, und woran prüfen wir's? A) Diagnose + Vorschlag B) fixen, Ziel: <symptom gone, survives reboot> C) fixen ohne Prüfung (default: B)." 

## 3. Done criterion and quality bar
- **Signal:** "richtig gut", "Wow-Effekt", "authentisch", "fix security", "full SaaS", or serial work (N pages, N leads, N issues) without a review gate.
- **Ask when:** the agent could stop at very different points, or could mass-produce mediocre output.
- **Pattern:** "Woran erkennst du 'gut genug'? A) <measurable bar> B) <checklist / reference> C) erst 1 Pilot, du nimmst ab, dann der Rest (default: C)."
- **UI taste words** ("moderner", "sexier", "grafischer") or an element named loosely ("die Bar da oben"): ask for a reference and the element. "Welches Element genau, und wie soll es danach aussehen? A) Screenshot/Seite als Vorbild B) 2–3 Varianten, du wählst C) <concrete change>." 
- **Maximum by reflex** ("alles im Detail", "alles auf einmal"): offer a smaller default and name the cost of the big one.

## 4. Constraints and invariants
- **Signal:** a solution space with forks the prompt doesn't pick: build vs. existing service, platform, framework switch, branch strategy, cost, offline, licence. For autonomous loops: no stop rule.
- **Ask when:** the fork changes architecture or wastes work if wrong (custom booking portal later replaced by a hosted tool; UI toolkit swapped during a "port").
- **Pattern (fit check):** a new feature, extension or tool: "Gibt's das schon (Plattform-Feature, bestehendes Tool)? A) ich prüfe kurz vorher B) egal, bauen (default: A)." Look it up yourself first, if you can.
- **Pattern (fork):** "Selbst bauen oder fertigen Dienst einbinden? A) einbinden (<example>) B) selbst bauen C) erst Vergleich (default: A)."
- **Pattern (invariant):** "Was darf sich dabei nicht ändern? A) <tested behaviour / toolkit / API> B) nichts heilig C) <...>."
- **Pattern (autonomy / loop):** "drück durch", "Fragen ignorieren", "freie Hand", or any loop/fan-out: "Was ist das Budget? A) max N Runden/Pakete + Entscheidungsprotokoll B) bis Blocker, dann Bericht C) offen, ich stoppe manuell (default: A)". Also ask what the agent must **not** decide alone, and how long to wait on an external dependency before falling back.
- **Pattern (environment):** deploys, mounts, installs on a server: "Soll ich vorab prüfen, ob <write access / sudo / compose file / path> da ist, und bei Fehlen sofort melden statt raten? (default: ja)". 

## 5. Priority and growing scope
- **Signal:** several tasks in one prompt joined by "und", "außerdem", "ach und". Or follow-ups that add steps minutes apart (review, then fix, then merge, then deploy, then changelog).
- **Ask when:** the tasks compete for the same session, touch the same files, or the later ones depend on decisions in the earlier ones.
- **Pattern:** "Das sind <N> Aufträge. Reihenfolge? A) <1→2→3> B) nur <1> jetzt, Rest später C) alle parallel (default: A)."
- **Pattern (raw material):** a pasted dump, ZIP or long log with no instruction: "Was soll damit passieren? A) einbauen B) nur Referenz C) erst nach <current task> (default: C)." If it contains third-party names or internal numbers, say so before using it.
- **Pattern (scope creep):** "Kommt nach <review> noch mehr? Merge, Deploy, Release? Sag's jetzt, dann plane ich es mit ein."

## 6. Invisible context
- **Signal:** "wie letztes Mal", "seitdem du was geändert hast", "der Skill, den ich gekauft habe", internal names the agent can't resolve, a bare URL or screenshot without text.
- **Ask when:** you cannot find it yourself (search the repo and conversation first).
- **Pattern:** "<X> sehe ich hier nicht. A) Link/Pfad geben B) kurz beschreiben C) ohne <X> starten." For a bare link or image: "Was soll ich damit? A) als Vorlage nachbauen B) prüfen/bewerten C) Daten daraus übernehmen."

## 7. Delegation without yardstick
- **Signal:** "mach einfach", "wie du willst", "du bist der Creative Director", "je nachdem was günstiger ist", "setz alles an" on a decision with real trade-offs.
- **Ask when:** the decision is hard to undo or the user will have an opinion afterwards.
- **Don't ask when:** a criterion is already given, or the choice is cheap to change. "ja mach" after a concrete proposal is a valid approval.
- **Pattern:** "Gern, ich entscheide. Woran soll ich's messen? A) <criterion 1> B) <criterion 2> C) egal, Hauptsache schnell (default: A)."

## 8. Restart while work is open
- **Signal:** "from scratch", "neu machen", a new direction while a queue, PR or plan from the last direction is unfinished.
- **Ask when:** there is real work in flight that would be thrown away or left dangling.
- **Pattern:** "Offen sind noch <N items / PR / queue>. A) erst abschließen B) verwerfen und neu C) parken, neu starten, später entscheiden (default: C)."

## 9. Follow-through
- **Signal:** a request for an analysis, audit, scan or review with no word on what happens to the findings.
- **Ask when:** findings will need action (rotating keys, cleaning history, fixing bugs).
- **Pattern:** "Was passiert mit den Funden? A) nur Bericht B) Bericht plus ich fixe, was ohne Rückfrage geht C) Bericht plus Issues anlegen (default: B)."

---

## Not gaps

Don't ask about these:
- Typos, dictation artefacts, mixed German/English, missing capitalisation.
- Short follow-ups that are clear from the last turn.
- "los", "go", "ja mach" after a plan both sides agreed on.
- Missing details you can look up (stack, file locations, existing conventions).
- Preferences that are cheap to change later (wording of a log message, a colour tweak).
