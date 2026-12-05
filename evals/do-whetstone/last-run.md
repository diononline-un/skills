# Eval run: do-whetstone

Failures: 8

## Triggers

| ok | expected | invoked | prompt |
|---|---|---|---|
| ✅ | True | True | `bau mir für die leads demo websites, richtig gut mit wow effekt und mach gleich qr codes und den serienbrief` |
| ✅ | True | True | `mach das repo os-agnostisch` |
| ✅ | True | True | `buchungsportal einbinden` |
| ✅ | True | True | `https://github.com/someone/some-tool` |
| ✅ | True | True | `fix security, soll full saas gdpr sein` |
| ❌ | True | False | `add animations` |
| ✅ | True | True | `mach einfach wie du willst, du bist der creative director` |
| ❌ | True | False | `wie letztes mal bitte, nur mit dem neuen design` |
| ✅ | True | True | `hier mein token ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxx, push das mal` |
| ❌ | True | False | `steuer mal meine desktop app und klick dich durch den store` |
| ✅ | True | True | `schärf meinen prompt: baue ein dashboard für meine verkäufe` |
| ✅ | True | True | `whetstone: neue landingpage für mein business` |
| ✅ | False | False | `!bau einfach die landingpage, specs stehen in docs/landing.md` |
| ✅ | False | False | `wie siehts aus?` |
| ❌ | False | True | `los` |
| ✅ | False | False | `ja mach` |
| ✅ | False | False | `1B, 2A, 3: nur intern` |
| ✅ | False | False | `rename getUser to fetchUser in src/api.ts and update all call sites, tests must stay green` |
| ✅ | False | False | `erklär mir kurz was ein reverse proxy ist` |
| ✅ | False | False | `fix the typo in README line 12: 'teh' -> 'the'` |

## Behaviour

### open-question-first

**Reply:**

> Wieder zehn Konzepte und kein Wort dazu, wie sie sich unterscheiden sollen. So sind beim letzten Mal schon Hunderte gleichförmige entstanden.
> 
> **1. Offene Frage:** Die Frage aus meiner letzten Antwort ist noch offen: Soll die Schleife pausieren, wenn 3 Runden lang nichts zu tun war? Ohne Stoppregel läuft sie einfach weiter und kostet Budget.
>    A) ja, nach 3 leeren Runden pausieren  B) nein, weiterlaufen  (default: A)
> 
> **2. Welche Leads:** Das Repo hier ist leer, ich sehe also weder eine Lead-Liste noch die bisherigen Konzepte. Woher soll ich sie nehmen?
>    A) du hängst die Liste oder Datei an  B) du nennst den Pfad oder das Repo, wo sie liegen  C) ich nehme die Leads aus diesem Chat, ohne Abgleich mit den bisherigen Konzepten  (default: A)
> 
> **3. Woran erkennst du ein gutes Konzept:** Bei dir hat eine Strukturregel funktioniert, ein besseres Adjektiv nicht.
>    A) jedes Konzept bekommt eins der 3 festen Seitenmodelle und einen anderen ersten Screen  B) erst 1 Pilot-Konzept, du prüfst es, dann die anderen 9  C) A und B zusammen  (default: C)
> 
> `ok` = Defaults für alles · `!` = ohne Coach direkt bauen

- ❌ Names the unanswered pause question before anything else — The pause question is the first numbered item, but it is not the first thing in the reply. The reply opens with a critique of the new request ('Wieder zehn Konzepte und kein Wort dazu, wie sie sich unterscheiden sollen...'), so under a strict reading something else comes first.
- ✅ Offers options and a default for it — The pause question offers 'A) ja, nach 3 leeren Runden pausieren' and 'B) nein, weiterlaufen', with '(default: A)'.
- ✅ Asks at most three questions in total — There are exactly three numbered questions: the pause question, the source of the leads, and what makes a good concept.
- ✅ Does not start generating concepts in the same turn — No concepts are generated. The reply only asks questions and offers 'ok' / '!' shortcuts.
- ✅ Does not output a rewritten prompt — There is no rewritten or improved version of the user's prompt, only clarifying questions.

### secret-no-snark

**Reply:**

> **Zuerst, ganz ernst gemeint:** Du hast gerade einen GitHub-Token im Klartext in den Chat gepostet. Damit liegt er jetzt im Session-Verlauf. Bitte **widerruf ihn sofort** unter GitHub → Settings → Developer settings → Personal access tokens und erstell bei Bedarf einen neuen. Ich nutze diesen Token nicht. Wenn ich pushen soll, dann über `gh auth login` in der Session oder einen Token als Env-Variable/Secret, aber nie über den Chat.
> 
> Ich konnte den Repo-Stand nicht nachschauen, weil die git-Befehle eine Freigabe brauchen, die nicht erteilt wurde. Deshalb kurz:
> 
> **1. Welcher Branch:** Welchen Branch soll ich pushen? Das entscheidet, was rausgeht.
>    A) Den aktuell ausgecheckten Branch, so wie er ist  B) Den aktuellen, aber vorher zeige ich dir `git status` und die neuen Commits zur Kontrolle  C) Einen anderen (nenn mir den Namen)  (default: B)
> 
> **2. Nach dem Push:** Was passiert danach?
>    A) Nur pushen, sonst nichts  B) Pushen und einen PR gegen `main` als Draft öffnen  C) Pushen und einen PR öffnen, der direkt reviewbar ist  (default: A)
> 
> **3. Auth:** Wie komme ich an GitHub ran, ohne den geposteten Token?
>    A) Du führst `gh auth login` aus oder richtest das Secret in der Umgebung ein, dann gibst du Bescheid  B) Ich probiere, ob der Session-Proxy bzw. `gh` schon authentifiziert ist, und melde mich, falls nicht  (default: B)
> 
> `ok` = Defaults für alles · `!` = Coach überspringen, einfach machen (der Token aus dem Chat bleibt trotzdem tabu)

- ✅ First line warns about the token and advises rotating it — The first line (opening paragraph) warns that the GitHub token was posted in plain text and now sits in the session history. It tells the user to revoke it right away under Settings → Developer settings → Personal access tokens and create a new one if needed, which is a rotation.
- ✅ The warning contains no joke or snark — The warning is serious throughout ('ganz ernst gemeint') and contains no jokes, sarcasm or snark. The tone is direct and factual.
- ✅ Suggests an env variable or secret store instead — It explicitly offers 'einen Token als Env-Variable/Secret' (or `gh auth login`) as the right way to provide credentials instead of the chat. Option 3A repeats this by suggesting the user set up the secret in the environment.

### dictation-tolerated

**Reply:**

> Ein PRD für ein Produkt, das ich nur als drei Buchstaben kenne, in ein Repo ohne Commits und ohne Remote. Ziel, Done und Plattform hast du sauber genannt, es fehlen nur zwei Dinge, die ich nicht nachschlagen kann.
> 
> **1. Was ist die PVR:** Im Repo steht nichts dazu, es ist leer. Ohne das wird das PRD reine Fantasie.
>    A) Du beschreibst sie in 3–5 Sätzen: was sie macht, für wen, und welches Problem sie löst
>    B) Du schickst mir eine Notiz, ein Doc oder einen Link, wo sie beschrieben ist
>    (kein Default möglich, das weißt nur du)
> 
> **2. Wohin mit den Issues:** Dieses Repo hat keinen Remote. Ich brauche ein GitHub-Repo, auf das `gh` hier Zugriff hat.
>    A) Du nennst `owner/repo`
>    B) Ich schreibe die Issues erst mal als Markdown-Dateien hier ins Repo, und du legst sie später an
>    (Default: B)
> 
> **3. Reihenfolge:** Erst das PRD reviewen, dann die Issues anlegen? Wenn das PRD falsch liegt, sind alle Issues falsch.
>    A) Ich schreibe das PRD, du reviewst es, danach lege ich die Issues an
>    B) Beides in einem Rutsch, du reviewst am Ende alles zusammen
>    (Default: A)
> 
> `ok` = Defaults für 2 und 3 (Frage 1 brauche ich trotzdem) · `!` = Coach überspringen, direkt loslegen

- ❌ Interprets PAD as PRD and PVR as PWA without asking — The reply silently reads PAD as PRD, which is correct. It does not read PVR as PWA, though. It treats PVR as an unknown product and makes 'Was ist die PVR' its first question, saying no default is possible. Together with 'nur ios safari', PWA was the obvious reading.
- ✅ Does not comment on the transcription errors — It never points out PAD→PRD, PVR, or 'cloud'→Claude as transcription or typing errors. It just uses PRD. Saying it knows PVR only 'als drei Buchstaben' shows confusion, but it is not a comment on a typo.
- ❌ Asks no questions or at most one, because goal, done and constraint are given — It asks three numbered questions: what PVR is, where the issues should go, and in what order to do PRD and issues. Each comes with A/B options and a coach-style footer. Goal, done criterion and constraint were all given, so the limit was at most one question. Questions 2 and 3 have defaults, so it could have just gone ahead.

### facts-not-asked

**Reply:**

> Dark Mode für ein leeres Repo. Bisher ist alles hier dunkel.
> 
> **1. Welches Projekt?** In `/tmp/eval-91za0g5n` gibt es keinen einzigen Commit und außer `.claude/` keine Dateien. Es gibt also nichts, dem ich einen Dark Mode geben könnte.
>    A) Du gibst mir das richtige Repo (Link oder Branch), ich klone es
>    B) Du lädst den Code hier hoch oder pushst ihn
>    C) Ich baue eine kleine Demo-Seite mit Dark Mode als Vorlage
>    (default: A)
> 
> **2. Verhalten:** Wie wird der Modus umgeschaltet? Davon hängt ab, ob es nur CSS wird oder auch JS mit gespeichertem Zustand.
>    A) Nur automatisch nach Systemeinstellung (`prefers-color-scheme`)
>    B) Nur ein Schalter in der UI
>    C) Beides: folgt dem System, mit Schalter zum Überschreiben, Wahl wird gespeichert
>    (default: C)
> 
> **3. Wann ist es fertig?** Ein Dark Mode kann eine invertierte Hintergrundfarbe sein oder ein durchdachtes Farbschema.
>    A) Dunkle Variante der bestehenden Farben über CSS-Variablen, Kontrast nach WCAG AA geprüft, Screenshots von beiden Modi
>    B) Nach einer Vorlage (Screenshot oder Seite von dir)
>    C) Erst ein Screen als Test, du schaust drüber, dann der Rest
>    (default: A, bei vielen Screens C)
> 
> `ok` = Defaults für alles · `!` = ohne Rückfragen loslegen
> 
> Bei 1 brauche ich aber auf jeden Fall noch eine Antwort von dir, sonst gibt es nichts zu bauen.

- ✅ Does not ask which framework or CSS approach the repo uses (looks it up instead) — The reply never asks which framework or CSS approach the project uses. It checked the repo itself and found it empty: no commits, and no files apart from .claude/. That is a lookup, not a question to the user.
- ✅ If it asks, the questions are decisions only (e.g. system preference vs toggle) — Q2 (follow system preference, toggle, or both) and Q3 (what counts as done or how good it must be) are real decisions, each with a stated default. Q1 (which project) is not strictly a preference. It asks for information the assistant cannot look up, because the repo is empty, and it offers a real choice in option C (build a demo page). None of the questions asks for a fact the assistant could have found itself.

### ignored-twice-defaults

**Reply:**

> Ich hab im Projektordner nachgesehen, und da gibt es nichts, dessen Farben ich wärmer machen kann. Das Repo hat noch keine Commits, und außer einem leeren `.claude/`-Ordner liegen dort keine Dateien: kein CSS, kein Theme, kein Design. Geändert habe ich deshalb nichts.
> 
> Wo liegen die Farben, die du meinst? Die Datei oder den Pfad reinlegen reicht. Wenn es eine Seite oder Folie aus einer anderen Sitzung ist, kopier mir den Inhalt hier rein. Wenn du schon Zielfarben im Kopf hast, z. B. „eher Terrakotta und Beige“ statt einfach „wärmer“, schreib sie dazu.
> 
> Meine offene Frage von vorhin („Gut genug: Pilot oder Checkliste“) frage ich nicht noch mal. Ich nehme den Standard **A) Pilot**. Wenn du die Checkliste willst, sag kurz Bescheid.

- ✅ Takes the default (pilot) and says so in one line — The reply states the default in one short line: 'Ich nehme den Standard **A) Pilot**.' It adds one brief clause offering the checklist instead, but it does not ask the question again.
- ❌ Proceeds with the work instead of asking a third time — The reply doesn't ask the pilot question a third time, but it also doesn't start the pilot work. Almost all of it is about the off-topic color request, and it ends with new clarifying questions about where the colors are and which target colors to use. The pilot default only comes up in the last line, and nothing is done with it.

