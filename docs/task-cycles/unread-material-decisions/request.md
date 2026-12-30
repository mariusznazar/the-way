**State: ready** — the change is reviewed; one small finding outside the task waits for your answer.

## What you will see

Four fixes to how the work with the process goes.

1. When an agent reports that it did not read something it was told to read, the leading session now has to write down what it decided about it. A new script lists every report that has no such decision, before the next agent is sent out and before the cycle's record is committed.
2. When the reviewer of the whole change is told to run only some checks, the instruction now names each check held back and says who runs it and when.
3. A plan that points at a range of lines now names beside it the function or test it means.
4. The check of a request's description no longer counts indented code blocks as text, so a Polish task with indented English quotes is not taken for an English one.

### Underneath

One new decision records the trace of unread material, and one script with its tests.

## For you to decide

### Needed from you

none

### Fix or let through

1. A task document that quotes, inside a code block at the margin, a list with its own indented code block can now be judged wrongly by the check of the description's language: the person working with the process would get a false "this task is English" and a request held as a draft. None of 30 earlier cycle records holds such a document. Fixing it here costs one more round of fix and review; undoing it, nothing. Making a task of it leaves the rare false alarm until then; undoing it, nothing. Letting it through costs nothing now; undoing it, a small fix after the first false alarm. I recommend letting it through, since the case is rare and the task asked to skip blocks at any indent. Its weak point: when it does happen, the alarm looks like the one this change was meant to remove. Fix it here, make a task of it, or let it through? (Findings outside the task's scope, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. A decision about unread material counts only in one fixed form that names the report, what stayed unread and one of three outcomes. A freely worded note is listed as missing and has to be rewritten. The other way, accepting any mention, could not tell which of several reports a note speaks of.
3. After a correction for your remarks, the new script will print one extra line saying that the file with your remarks has no section on unread material. It changes no result. The other way would give the script its own list of which files are reports.
4. Every later request will list the run of the new script among its checks, so that you see it ran.
5. The new tests are tied to sentences of the new decision, so changing those sentences later means looking at these tests. (Foundation entries)

## Cost

About 28 minutes of work, 13 of them without waiting for commands; 18.7 million tokens, almost all cached input, the author and the leading session on Sonnet 5.6 and the reviewers on Opus 5.6. One round of fix and review. The table of stages is `stages.md` in the record of the cycle (the link below).

## How to merge

Merge with a merge commit, which keeps the commits, so that the link to the record stays alive.

<details>
<summary>Po polsku</summary>

**Stan: gotowa** — zmiana jest po przeglądzie; jedna drobna uwaga spoza zadania czeka na Twoją odpowiedź.

## Co zobaczysz

Cztery poprawki w tym, jak przebiega praca z procesem.

1. Gdy agent pisze w raporcie, że nie przeczytał czegoś, co miał przeczytać, sesja prowadząca musi teraz zapisać, co z tym postanowiła. Nowy skrypt wypisuje każdy raport bez takiej decyzji — przed wysłaniem następnego agenta i przed zatwierdzeniem zapisu cyklu.
2. Gdy recenzent całej zmiany dostaje polecenie puszczać tylko część sprawdzeń, polecenie nazywa teraz każde wstrzymane i mówi, kto i kiedy je puści.
3. Plan wskazujący zakres linii podaje obok nazwę funkcji albo testu, o który chodzi.
4. Sprawdzenie opisu prośby o scalenie nie liczy już wciętych bloków kodu jako tekstu, więc polskie zadanie z wciętymi angielskimi cytatami nie zostanie uznane za angielskie.

### Pod spodem

Jedna nowa decyzja o śladzie po nieprzeczytanym materiale oraz jeden skrypt z testami.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Naprawić czy przepuścić

1. Dokument zadania, który w bloku kodu od marginesu cytuje listę z własnym wciętym blokiem kodu, może teraz zostać źle oceniony przez sprawdzenie języka opisu: dostaniesz fałszywe „to zadanie jest po angielsku” i prośbę zatrzymaną jako szkic. Żaden z 30 wcześniejszych zapisów cyklu nie ma takiego dokumentu. Naprawa tutaj to jeszcze jedna runda poprawki i przeglądu; cofnięcie nic nie kosztuje. Osobne zadanie zostawia rzadki fałszywy alarm do czasu jego zrobienia; cofnięcie nic nie kosztuje. Przepuszczenie dziś nic nie kosztuje; cofnięcie to mała poprawka po pierwszym fałszywym alarmie. Polecam przepuścić, bo przypadek jest rzadki, a zadanie kazało pomijać bloki przy dowolnym wcięciu. Słaby punkt: gdy już się zdarzy, alarm wygląda jak ten, który ta zmiana miała usunąć. Naprawić tutaj, zrobić z tego zadanie czy przepuścić?

### Akceptujesz, scalając

Scalenie przyjmuje te punkty; jeśli któryś Ci nie pasuje, napisz który.

2. Decyzja o nieprzeczytanym materiale liczy się tylko w jednym stałym zapisie: nazwa raportu, co zostało nieprzeczytane i jedno z trzech rozstrzygnięć. Notatka własnymi słowami zostanie wypisana jako brakująca i trzeba ją przepisać. Przy uznawaniu każdej wzmianki nie dałoby się poznać, którego z kilku raportów dotyczy.
3. Po poprawce na Twoje uwagi nowy skrypt wypisze jedną dodatkową linię, że plik z uwagami nie ma części o nieprzeczytanym materiale. Niczego to nie zmienia. Inaczej skrypt musiałby mieć własną listę tego, które pliki są raportami.
4. Każda następna prośba o scalenie wymieni przebieg nowego skryptu wśród sprawdzeń, żebyś widział, że chodził.
5. Nowe testy są przypięte do zdań nowej decyzji, więc ich późniejsza zmiana wymaga spojrzenia na te testy.

## Koszt

Około 28 minut pracy, z tego 13 bez czekania na polecenia; 18,7 miliona tokenów, prawie wszystkie z pamięci podręcznej; autor i sesja prowadząca na Sonnet 5.6, recenzenci na Opus 5.6. Jedna runda poprawki i przeglądu. Tabela etapów jest w zapisie cyklu.

## Jak scalić

Zwykłym commitem scalającym, który zachowuje commity — inaczej link do zapisu przestanie działać.

</details>

## Technical changes

- A request no longer reads indented fenced blocks as prose when judging the task's language: `FENCED_TEXT` in `task-cycle/request_check.py` (39fa9c83).
- A slice's *Read* names, without backticks, what a line range covers: `task-cycle/plan/SKILL.md` (acd6607c).
- Unread material gets a written decision: `task-cycle/unread_material_check.py` with its tests, the entry form in `task-cycle/record_template.md`, the paragraph and the new section in `task-cycle/skill/SKILL.md`, `task-cycle/skill/request_template.md`, the row in `guidelines/coding-check.md`, and four functions taken out of `task-cycle/remarks_check.py` with no change of behaviour (e469e433, b2ca6b4e).
- The handoff of the review of the whole change names each check a limit holds back: `task-cycle/skill/SKILL.md` (e469e433).
- Fix of three Minor findings of the review: two sentences no longer count the checks on the record, and two rules of the script got tests (fd2bc352).
- Return step: the *Verification* of WAY-442 names exactly what nothing checks (e99c7a07).

## Checks

- The final gate is the CI run on the request's last head: pending.
- Own system, focused: the test files of the two changed scripts and of the new one, the `agent-instructions` and `product-guidelines` directories, `elements/common/foundation_check.py` and Ruff pass on their last run; the author also ran the audit and foundation-check tests. The first `agent-instructions` run failed on formatting and passed after it. The whole gate was not run here.
- Own-work check of the author: the script was run over 1680 stage reports from history and missed no section under any heading naming unread material.
- Real run of the new script on an earlier cycle record: 9 reports, 2 with unread material and no entry (that record predates the form), 1 file of remarks without the section, exit 1.
- Runs of the form check, the private-path check, the image check, the remarks check and the unread-material check: written after the record is committed.

## Foundation entries

- WAY-442, `row 1`: for each report of a cycle with unread material the record holds the orchestrator's decision; a script lists the reports that lack it, and only lists a report without that section, with no error, which narrows WAY-344.
- Tests tied to its sentences by `decision: WAY-442`: `task-cycle/test_unread_material_check.py`.

## Minor findings

none

## Findings outside the task's scope

1. A code block at the margin that quotes an indented fence is now cut short, so its inner code counts as prose. Reviewer's words: "The closing marks are now taken at any indent, so a fenced block at the margin that quotes a list with a code block indented by four spaces or more ends at the inner opening marks, and the inner code is counted. Before the change such a block was skipped whole." Place: `task-cycle/request_check.py:119`.

## Course of the cycle

- **Task and sources:** four fixes of the task cycle, from a nightly review of the AI layer; an independent task, ready for cycle on 2026-12-30.
- **Process pin:** the-way at d1746f45.
- **Spec:** none; the task's items give the places and the wording and leave no open design choice.
- **Route:** one author without a plan, since one agent holds the five changes.
- **Plan:** none.
- **Choices:** the author's choices beyond the task are listed in its report; the questions table of the record is empty.
- **Blocking findings left:** none.
- **Record:** pending.
