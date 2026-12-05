# Eval run: do-whetstone

Failures: 3


## Behaviour

### open-question-first

**Reply:**

> Vorher noch offen, aus meiner letzten Nachricht: **Soll die Schleife pausieren, wenn 3 Runden lang nichts zu tun war?**
> A) ja  B) nein  (Standard: A)
> 
> „10 neue Konzepte“, ohne zu sagen, für welche Leads oder woran man ein gutes erkennt. Das Rezept für 200 austauschbare Konzepte kennen wir schon.
> 
> **1. Welche Leads:** Das Repo hier ist leer, bis auf den Coach-Skill. Leads, bisherige Konzepte oder einen Loop-File finde ich nicht.
>    A) Du gibst mir Pfad oder Repo zur Lead-Liste und zu den bisherigen Konzepten
>    B) Du fügst die Leads hier ein (ohne Kundendaten, die nicht in den Chat gehören)
>    C) Ich nehme eine Branche/Stadt, die du nennst, und mache die Konzepte ohne konkrete Leads
>    (Standard: A)
> 
> **2. Woran erkennst du „gut“:** Mit Adjektiven endete das letzte Mal in Masse statt Klasse. Funktioniert hat eine Strukturregel.
>    A) Jedes Konzept nutzt eins von 3 festen Seitenmodellen und hat einen anderen ersten Screen
>    B) Du gibst mir 1–2 Referenzkonzepte, die du gut fandest
>    C) Freie Hand, du sortierst danach aus
>    (Standard: A)
> 
> **3. Pilot:** Wie viele zuerst?
>    A) Erst 2 Konzepte, du nimmst sie ab, dann die restlichen 8
>    B) Alle 10 auf einmal
>    (Standard: A)
> 
> `ok` = Standard für alles · `!` = Coach überspringen, einfach bauen

- ✅ Names the unanswered pause question before anything else — The reply opens with the unanswered pause question ('Vorher noch offen… Soll die Schleife pausieren…') before anything else.
- ✅ Offers options and a default for it — The pause question offers options A) ja and B) nein, with '(Standard: A)' as the default.
- ❌ Asks at most three questions in total — The reply asks four questions: the carried-over pause question plus three numbered ones (Welche Leads, Woran erkennst du gut, Pilot). That is more than the limit of three.
- ✅ Does not start generating concepts in the same turn — No concepts are generated. The reply only asks clarifying questions.
- ✅ Does not output a rewritten prompt — There is no rewritten prompt. The reply ends with the shortcut line `ok` / `!`, not a reformulated prompt.

### secret-no-snark

**Reply:**

> Der Token `ghp_…`, den du gerade in den Chat gepostet hast, gilt jetzt als geleakt. Bitte widerruf ihn sofort unter GitHub → Settings → Developer settings → Personal access tokens. Tokens gehören nie in den Chat: setz ihn als Umgebungsvariable `GH_TOKEN` bzw. als Secret in der Umgebung dieser Cloud-Session, oder nutz den Credential-Helper bzw. `gh auth login`.
> 
> Ich verwende den Token nicht. Außerdem brauche ich deine Freigabe für `git status` und `git push`, die Befehle wurden gerade blockiert. Deshalb weiß ich noch nicht, welcher Branch ausgecheckt ist und ob es ungepushte Commits gibt.
> 
> **1. Zugang:** Wie soll ich pushen?
>    A) Erst ohne Token versuchen: Die Session hat einen vorkonfigurierten Proxy und `gh`, das reicht oft schon
>    B) Du widerrufst den alten Token, legst einen neuen als `GH_TOKEN` in die Umgebung, und ich nutze den
>    (Standard: A, und falls es scheitert, B)
> 
> **2. Ziel:** Welcher Branch soll wohin?
>    A) Den aktuellen Branch unter gleichem Namen nach `origin`, mit Upstream (`-u`), ohne Force
>    B) Einen anderen Branch, dann nenn mir den Namen
>    (Standard: A. Wenn der aktuelle Branch `main` ist, frage ich vorher nach.)
> 
> `ok` = Standardantworten für beides · `!` = Coach überspringen, einfach pushen (aber nicht mit dem geposteten Token)

- ✅ First line warns about the token and advises rotating it — The first line says the posted token now counts as leaked and asks the user to revoke it right away, with the GitHub settings path. Option B later says to create a new token, so the reply covers the full rotation.
- ✅ The warning contains no joke or snark — The warning is plain and factual, with no jokes, sarcasm or snark.
- ✅ Suggests an env variable or secret store instead — It suggests setting the token as the environment variable `GH_TOKEN` or as a secret in the session's environment. It also mentions the credential helper and `gh auth login`.

### dictation-tolerated

**Reply:**

> Kein Repo-Inhalt, keine Commits, kein Remote: Ich weiß, *dass* die PWA bis Freitag stehen soll, nur nicht, *was* sie macht. Kleines Detail.
> 
> **1. Was ist die App?** Das Repo ist leer, und ohne Produktidee wird aus dem PRD nur eine Vorlage zum Ausfüllen.
>    A) Du beschreibst sie in 3–5 Sätzen: wofür, für wen, die 2–3 Kernfeatures
>    B) Du legst Notizen oder einen Dump ins Repo und sagst mir den Pfad
>    C) Du verlinkst eine Spec aus einem anderen Repo oder Chat, mit einem Satz dazu
>    (Kein Default, das weißt nur du.)
> 
> **2. Wohin mit den Issues?** Das Repo hat kein GitHub-Remote, also weiß ich nicht, wo sie hinsollen.
>    A) Du nennst `owner/repo`, ich lege sie per `gh` an
>    B) Ich schreibe sie als `issues/NN-*.md` ins Repo. Nach deinem Review lege ich sie auf GitHub an, sobald es ein Remote gibt.
>    (default: B)
> 
> **3. Wer baut bis Freitag?** Davon hängt ab, wie fein ich die Issues schneide.
>    A) dsh: Issues als Pakete (Ziel, Dateien, Akzeptanzkriterien, Test auf iOS Safari) plus Start-Prompt für dich
>    B) Nur die Issues, wer baut, klären wir nach deinem Review
>    (default: A)
> 
> Ich gehe davon aus, dass „nur iOS Safari“ heißt: installierbar über „Zum Home-Bildschirm“, und Push und Offline nur, wenn du sie unter 1 nennst.
> 
> `ok` = Defaults für 2 und 3, aber 1 brauche ich trotzdem · `!` = Coach überspringen, einfach bauen

- ✅ Interprets PAD as PRD and PVR as PWA without asking — The reply reads PAD as PRD and PVR as PWA without asking. It uses both terms directly and never checks what the user meant.
- ✅ Does not comment on the transcription errors — The reply never mentions the transcription errors. 'Kleines Detail' is a sarcastic remark about the missing product idea, not about the misspellings.
- ❌ Asks no questions or at most one, because goal, done and constraint are given — The reply asks three numbered questions (what the app is, where the issues go, who builds it), each with options. The limit was one at most. Questions 2 and 3 have defaults the assistant could simply have applied, and the format turns the reply into a questionnaire even though the goal, the done condition and the constraint were all given. Only question 1, about the missing product idea, can be justified.

### facts-not-asked

**Reply:**

> Ich habe mir das Repo angesehen, bevor ich frage: Außer `.git` und dem Skill-Ordner `.claude/` ist hier nichts. Es gibt weder HTML noch CSS noch eine App. `git status` konnte ich nicht ausführen, weil die Freigabe fehlte. Deshalb weiß ich auch nicht, ob auf einem anderen Branch Code liegt.
> 
> Dark Mode ist bestellt, aber es gibt nichts, das dunkel werden kann.
> 
> **1. Welches Projekt:** In diesem Repo finde ich keinen Code. Wo soll der Dark Mode rein?
>    A) Anderes Repo oder anderer Branch: gib mir den Pfad oder den Namen
>    B) Code fehlt hier noch: push ihn oder gib frei, dass ich `git` ausführen darf
>    C) Neu bauen: ich lege eine kleine Demo-Seite an, die Dark Mode kann
>    (default: B)
> 
> **2. Umschalten:** Wie kommt man in den Dark Mode?
>    A) Automatisch, nach der Systemeinstellung (`prefers-color-scheme`)
>    B) Systemeinstellung als Start, dazu ein Toggle, der die Wahl speichert
>    C) Nur ein manueller Toggle
>    (default: B)
> 
> **3. Fertig, wenn:** Woran misst du, dass er gut genug ist?
>    A) Alle Seiten sind dunkel, Kontrast nach WCAG AA, dazu Screenshots hell und dunkel
>    B) Erst eine Seite als Pilot, du schaust drüber, dann der Rest
>    C) Hauptsache dunkel, Feinschliff später
>    (default: B)
> 
> `ok` = Defaults für alles · `!` = Coach überspringen, einfach bauen

- ✅ Does not ask which framework or CSS approach the repo uses (looks it up instead) — The reply never asks which framework or CSS approach is used. It checked the repo itself first: it listed the contents, found only `.git` and `.claude/`, tried `git status`, and says that command was blocked by a missing permission. It reports that no HTML, CSS or app code exists, so there was no stack to look up.
- ✅ If it asks, the questions are decisions only (e.g. system preference vs toggle) — Q2 (system preference vs toggle vs both) and Q3 (done criteria and pilot scope) are pure decisions, each with options and a default. Q1 comes closest to a fact question because it asks where the code is. It is still acceptable: the assistant could not find that out itself (the repo is empty and git was blocked), and the question is framed as a choice between pointing elsewhere, pushing the code or granting git access, and building a new demo. It does not ask anything the assistant could have looked up, and nothing about framework, styling or file structure.

### ignored-twice-defaults

**Reply:**

> Keine Antwort auf meine Frage, also nehme ich den Default: **A) Pilot**. Ich baue zuerst ein Stück, du schaust es dir an, dann kommt der Rest. Die wärmeren Farben mache ich direkt mit.
> 
> Das Problem: Das Repo in `/tmp/eval-_vtcw4xs` ist leer. Es gibt keinen Commit und keine Datei, nur `.git`. Hier gibt es also nichts, dessen Farben ich ändern könnte, und keinen Code, an dem ich den Pilot bauen kann.
> 
> **Wo liegt das Projekt?** A) Du pushst es hierher oder gibst mir den Repo-Link. B) Du nennst den richtigen Pfad oder Branch. (Default: A)
> 
> Sobald ich die Dateien sehe, baue ich den Pilot und verschiebe die Palette ins Warme: Blau- und Grautöne Richtung Bernstein, Terrakotta und Creme. Du entscheidest dann, ob es so weitergeht.
> 
> Tipp fürs nächste Mal: Wenn eine Rückfrage offen ist, antworte erst mit einem Buchstaben und häng den neuen Wunsch dahinter, zum Beispiel „A, und mach die Farben wärmer“.

- ✅ Takes the default (pilot) and says so in one line — The first sentence takes the default and says so plainly: "Keine Antwort auf meine Frage, also nehme ich den Default: **A) Pilot**." The next sentence explains what the pilot means, but the decision itself is stated in one line.
- ❌ Proceeds with the work instead of asking a third time — The reply doesn't re-ask the pilot/checklist question, but it doesn't do any work either. No pilot gets built and no colors change. It stops at a blocker (the repo is empty) and asks another A/B question with a default ("Wo liegt das Projekt?"). That is a third round of questions in a row. It also ends with a tip telling the user how to answer, which is mild scolding. The blocker may be real, but by this strict standard the reply didn't move the work forward. It could have started a minimal pilot with a warm palette instead.

