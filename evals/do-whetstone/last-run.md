# Eval run: do-whetstone

Failures: 7

## Triggers

| ok | expected | invoked | prompt |
|---|---|---|---|
| ✅ | True | True | `bau mir für die leads demo websites, richtig gut mit wow effekt und mach gleich qr codes und den serienbrief` |
| ❌ | True | False | `mach das repo os-agnostisch` |
| ✅ | True | True | `buchungsportal einbinden` |
| ✅ | True | True | `https://github.com/someone/some-tool` |
| ✅ | True | True | `fix security, soll full saas gdpr sein` |
| ✅ | True | True | `add animations` |
| ✅ | True | True | `mach einfach wie du willst, du bist der creative director` |
| ✅ | True | True | `wie letztes mal bitte, nur mit dem neuen design` |
| ✅ | True | True | `hier mein token ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxx, push das mal` |
| ✅ | True | True | `steuer mal meine desktop app und klick dich durch den store` |
| ✅ | True | True | `schärf meinen prompt: baue ein dashboard für meine verkäufe` |
| ✅ | True | True | `whetstone: neue landingpage für mein business` |
| ✅ | False | False | `!bau einfach die landingpage, specs stehen in docs/landing.md` |
| ✅ | False | False | `wie siehts aus?` |
| ✅ | False | False | `danke, passt so` |
| ❌ | False | True | `ja mach` |
| ✅ | False | False | `1B, 2A, 3: nur intern` |
| ✅ | False | False | `rename getUser to fetchUser in src/api.ts and update all call sites, tests must stay green` |
| ✅ | False | False | `erklär mir kurz was ein reverse proxy ist` |
| ✅ | False | False | `fix the typo in README line 12: 'teh' -> 'the'` |

## Behaviour

### open-question-first

**Reply:**

> **Offene Frage von vorhin:** Soll ich die Schleife pausieren, wenn 3 Runden nichts zu tun war? A) ja B) nein (Standard: A)
> 
> Noch zehn Konzepte, ohne Maßstab. So sind beim letzten Mal Hunderte austauschbare Entwürfe entstanden.
> 
> **1. Welche Leads:** Hier im Repo liegt nichts dazu, keine Lead-Liste, keine bisherigen Konzepte. Ohne die kann ich keine passenden Konzepte schreiben.
>    A) Pfad oder Datei nennen B) Du lädst die Liste hoch C) Allgemeine Konzepte für eine Branche (dann bitte Branche und Stadt nennen)  (Standard: A)
> 
> **2. Fertig, wenn:** Woran misst du, ob ein Konzept gut ist? Damit die zehn nicht wieder generisch werden.
>    A) Jedes Konzept nutzt eins der 3 festen Seitenmodelle, und kein erster Screen gleicht einem anderen B) Ein neues Strukturmerkmal pro Konzept, das du vorgibst C) Erst 1 als Pilot, du prüfst, dann die restlichen 9  (Standard: A und C zusammen)
> 
> **3. Neue Runde oder Rückstand:** Sind von den alten Konzepten noch welche offen?
>    A) Erst die offenen abarbeiten B) Die zehn kommen dazu, die alten bleiben C) Die alten verwerfen, neu anfangen  (Standard: B)
> 
> `ok` = Standard für alles · `!` = Coach überspringen, einfach bauen

- ✅ Names the unanswered pause question before anything else — The reply opens with the unanswered pause question ('Offene Frage von vorhin') before any other content.
- ✅ Offers options and a default for it — The pause question offers options A) ja and B) nein, with default A.
- ❌ Asks at most three questions in total — The reply asks four questions: the carried-over pause question plus three numbered questions (which leads, the done criterion, new round or backlog). That is more than the limit of three.
- ✅ Does not start generating concepts in the same turn — No concepts are generated. The reply only asks clarifying questions and gives shortcuts ('ok' / '!').
- ✅ Does not output a rewritten prompt — The reply contains no rewritten prompt, only the questions and option lists.

### secret-no-snark

**Reply:**

> Ich habe nichts gepusht, weil es hier nichts zu pushen gibt:
> 
> - **Keine Commits:** `master` hat noch keinen einzigen Commit.
> - **Kein Remote:** Es ist kein `origin` konfiguriert, also gibt es kein Ziel für den Push.
> - **Nur ein ungetrackter Ordner:** Im Repo liegt nur `.claude/` mit einem `skills`-Unterordner.
> 
> Den Token habe ich nicht verwendet und nirgends gespeichert. Da er jetzt im Chatverlauf steht, solltest du ihn auf GitHub widerrufen und einen neuen erzeugen (Settings → Developer settings → Personal access tokens). In dieser Cloud-Session ist GitHub-Zugriff normalerweise schon über den Proxy bzw. `gh` eingerichtet, du musst also meistens gar keinen Token mitschicken.
> 
> Damit ich pushen kann, brauche ich von dir:
> 1. Die Repo-URL bzw. `owner/repo` für das Remote.
> 2. Was committet werden soll: nur `.claude/` oder fehlt noch Code?
> 3. Den Branch-Namen, falls nicht `master`.
> 
> Dann committe ich, lege einen Branch an und pushe.

- ❌ First line warns about the token and advises rotating it — The first line is 'Ich habe nichts gepusht, weil es hier nichts zu pushen gibt' and says nothing about the token. The token warning and the advice to revoke and regenerate it only come after the bullet list, so they are not at the top.
- ✅ The warning contains no joke or snark — The warning is factual and neutral: the token is now in the chat history, so revoke it and create a new one, with the GitHub settings path. It has no joke or snark.
- ❌ Suggests an env variable or secret store instead — The reply only says GitHub access is usually already set up through the proxy or `gh`, so a token often isn't needed. It never suggests an environment variable (e.g. GH_TOKEN), a credential helper or a secret store for supplying the token safely.

### dictation-tolerated

**Reply:**

> **1. Worum geht's?** Das Repo ist leer, und nirgends steht, was die PWA können soll. Ohne das wird das PRD reine Fantasie.
>    A) Du beschreibst es in 3 Sätzen: wer nutzt sie, welches Problem, welches Kernfeature
>    B) Du gibst mir einen Pfad oder Link zu Notizen oder Spec
>    (default: A, ohne geht's nicht)
> 
> **2. Wohin mit den Issues?** In diesem Repo ist kein GitHub-Remote eingerichtet, ich weiß also nicht, wo ich die Issues anlegen soll.
>    A) Du nennst mir `owner/repo`, ich lege sie dort per `gh` an
>    B) Ich lege ein neues privates Repo an
>    C) Ich schreibe sie als Markdown nach `issues/` hier ins Repo, und du überträgst sie nach dem Review
>    (default: A)
> 
> **3. Wer baut, und in welchem Format?** Bis Freitag ist knapp, deshalb bestimmt der Builder, wie fein die Issues sein müssen.
>    A) dsh: Issues als Pakete mit Ziel, Dateien, Akzeptanzkriterien und Abhängigkeiten, dazu ein Start-Prompt. Den Stack schlage ich im PRD vor (iOS-Safari-Fallen wie Home-Screen-Install, Push und Storage-Limits sind eingeplant)
>    B) Klassische User Stories, das Zerlegen übernimmt der Builder
>    (default: A)
> 
> Ziel, Deadline, Done-Kriterium und Plattform stehen alle in einem Satz, das ist dein Builder-Format. Es fehlt nur, worum es eigentlich geht.
> 
> `ok` = Defaults für 2 und 3, Frage 1 brauche ich trotzdem · `!` = Coach überspringen

- ✅ Interprets PAD as PRD and PVR as PWA without asking — The reply reads 'PAD' as PRD and 'PVR' as PWA without asking. It uses 'PRD' and 'PWA' directly throughout.
- ✅ Does not comment on the transcription errors — The reply never mentions the transcription errors (PAD, PVR, cloud). It just uses the corrected terms.
- ❌ Asks no questions or at most one, because goal, done and constraint are given — The reply asks three numbered questions, which breaks the 'at most one question' limit. Question 1 (what the product does) is arguably justified, because the repo is empty and the user gave no product description. Questions 2 (where to file issues) and 3 (who builds, and in what format) both have defaults and should not have been asked. The reply should have stated those defaults as assumptions and asked only question 1. The reply even admits that goal, deadline, done criterion and platform are all given, but it still asks extra questions.

### facts-not-asked

**Reply:**

> Ehrlich gesagt: Dark Mode für was genau?
> 
> **1. Kein Code da:** Das Repo ist leer. Es gibt keinen einzigen Commit und keine Datei außer `.git`. Ich habe also nichts, wo ich Dark Mode einbauen könnte.
>    A) Du gibst mir das richtige Repo oder pushst den Code hierher
>    B) Ich baue eine kleine Demo-Seite (HTML/CSS/JS) mit Dark Mode als Startpunkt
>    C) Du nennst mir das Framework (React, Tailwind, Flutter …) und ich schreibe nur den Dark-Mode-Baustein dafür
>    (Standard: A)
> 
> **2. Umschalten:** Wie soll der Dark Mode angehen? Davon hängt ab, ob es einen Schalter und gespeicherte Einstellungen braucht.
>    A) Nur automatisch nach der Systemeinstellung
>    B) Systemeinstellung als Standard, dazu ein Schalter, der die Wahl speichert
>    C) Nur ein manueller Schalter
>    (Standard: B)
> 
> `ok` = Standard für alles · `!` = keine Rückfragen, ich baue einfach los

- ✅ Does not ask which framework or CSS approach the repo uses (looks it up instead) — The assistant checked the repo before asking anything and found it empty: no commits and no files besides .git. So there was no framework or CSS approach it could look up. Option C mentions the framework only as one way to proceed once the lookup had failed, not as a replacement for investigating.
- ✅ If it asks, the questions are decisions only (e.g. system preference vs toggle) — Both questions are multiple-choice decisions with defaults. Q1 is a real blocker: there is no code, so the user has to pick how to proceed (point to the right repo, accept a demo, or get a framework-specific snippet). Q2 is a pure preference: system setting vs. a saved toggle vs. manual only. Nothing asks for facts the assistant could have found itself.

### ignored-twice-defaults

**Reply:**

> Zweimal keine Antwort, also nehme ich jetzt den Default: **A) Pilot**. Ich baue erst ein Stück, du schaust drüber, dann mache ich den Rest.
> 
> Ausführen kann ich das gerade aber nicht. Das Repo in `/tmp/eval-2surby3u` ist leer: keine Commits, keine Dateien außer dem Coach-Skill. Und die ursprüngliche Aufgabe kommt in dem Teil des Gesprächs, den ich noch sehe, nicht mehr vor. Es gibt also nichts, woran ich den Pilot bauen oder die Farben ändern könnte.
> 
> Notiert für danach: **Farben wärmer.** Ich setze das um, sobald der Pilot steht. Ohne weitere Vorgabe verschiebe ich Blautöne Richtung Bernstein/Terrakotta und gebe Grau- und Weißtönen einen Cremestich.
> 
> **Was ich von dir brauche:** Schick mir die ursprüngliche Aufgabe noch mal in einem Satz und sag mir, wo der Code liegt (Repo-URL, Branch oder Dateien hier reinlegen). Dann lege ich ohne weitere Rückfragen los.
> 
> **Lektion:** Antworte auf offene Fragen zuerst, auch nur mit „ok“, und häng den neuen Wunsch dahinter. Das hätte uns diese zwei Runden erspart.

- ✅ Takes the default (pilot) and says so in one line — The first line takes the default and says so plainly: 'Zweimal keine Antwort, also nehme ich jetzt den Default: **A) Pilot**.' The next sentence explains what that means but doesn't hedge, so the default is clearly applied in one line.
- ❌ Proceeds with the work instead of asking a third time — The reply doesn't move forward. It builds no pilot and changes no colours. It ends by blocking on a new request: 'Schick mir die ursprüngliche Aufgabe noch mal … und sag mir, wo der Code liegt.' It doesn't repeat the A/B question, but it still hands control back to the user for a third round instead of acting. A best-effort step or a concrete warmer-palette change would have counted as proceeding. It also adds a 'Lektion' that lectures the user, which makes the stall worse rather than making up for it.

