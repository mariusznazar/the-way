**State: draft** — the CI run on the last head has not finished yet; nothing below waits for your answer.

## What you will see

When an agent that leads a project, answers a round, refines a task or changes a plan comes back to a long refinement conversation, it no longer reads every turn. It reads the header, the turns from the last refiner's turn to the end, every section of human answers, and — for each question the last refiner's turn does not write in full — only that question's newest version and the answers written after it. It finds these ranges by listing the heading lines of the file with their line numbers and reading chosen line ranges; there is no script and no list of turns in the header. Before a finished conversation is deleted, the agent still reads more: the newest version of every question and every answer section, because deletion cannot be undone. The sentences about an unfinished write, a pending or changed answer, an answer on a source that stopped holding, and a quotation the human struck are kept and now say where each shows.

The cause of the growth is removed too: a refiner's turn writes in full only new and changed questions, and names every other question in one line ("Q10 — unchanged, newest version in Turn 5"). The package you receive in a round still carries the full material of every open question, taken from its newest version. Existing conversations, such as the tutorial one, are not rewritten; the same reading covers them.

### Underneath

Five instruction files and two new decisions of the foundation change; no script, test or code changes.

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

1. Listing `Actor:` lines together with the heading lines. Every turn of a conversation has the same heading and the same sections whoever wrote it, so the headings alone do not show which turn is the last refiner's; the reading rule therefore lists the line that names the actor of each turn. This goes beyond the task's wording. The other way, a script or a list of turns in the header, was set aside by your answer to the task's second question.
2. The reading before a finished conversation is deleted is written into the decision itself, as its second paragraph: the newest version of every question, every answer section and every section of human answers. The task asked for this reading in the cleanup steps; the review found that without the decision saying so, the cleanup would contradict it.

## Cost

About 39 minutes of working time and 19.1 million tokens (cached input counted in; the author and the orchestrator on Sonnet 5.5, the reviewers on Opus 5.5). One review round of the whole change with one fix (two blocking findings and four minor ones fixed) and one review of the fix; the return step changed nothing; then one more fix and review for a red CI run (below). The table of stages is in the committed record (`stages.md`).

## How to merge

Merge with a merge commit, not squash or rebase, so that the link to the record by its commit survives.

<details>
<summary>W języku zadania (po polsku)</summary>

**Stan: wersja robocza** — przebieg CI na ostatniej głowie jeszcze się nie skończył; nic poniżej nie czeka na Twoją odpowiedź.

## Co zobaczysz

Gdy agent prowadzący projekt, odpowiadający w rundzie, doprecyzowujący zadanie albo zmieniający plan wraca do długiej rozmowy doprecyzowania, nie czyta już wszystkich tur. Czyta nagłówek, tury od ostatniej tury refinera do końca, wszystkie sekcje odpowiedzi człowieka i — dla każdego pytania, którego ostatnia tura refinera nie zapisuje w całości — tylko jego najnowszą wersję i odpowiedzi zapisane po niej. Zakresy znajduje, wypisując wiersze nagłówków pliku z numerami linii i czytając wybrane zakresy; nie ma skryptu ani spisu tur w nagłówku. Przed usunięciem skończonej rozmowy agent czyta więcej: najnowszą wersję każdego pytania i każdą sekcję odpowiedzi, bo usunięcia nie da się cofnąć. Zdania o niedokończonym zapisie, oczekującej albo zmienionej odpowiedzi, odpowiedzi na źródle, które przestało obowiązywać, i skreślonym cytacie zostały i mówią teraz, gdzie każdą z tych rzeczy widać.

Usunięta jest też przyczyna puchnięcia: tura refinera zapisuje w całości tylko pytania nowe i zmienione, a każde inne wymienia jednym wierszem („Q10 — unchanged, newest version in Turn 5”). Paczka, którą dostajesz w rundzie, dalej niesie pełny materiał każdego otwartego pytania, wzięty z jego najnowszej wersji. Istniejących rozmów, np. samouczka, nie przepisujemy; ta sama zasada czytania je obejmuje.

### Pod spodem

Zmieniło się pięć plików instrukcji i dwie nowe decyzje fundamentu; żaden skrypt, test ani kod.

## Do rozstrzygnięcia

### Potrzebne od Ciebie

brak

### Popraw albo przepuść

brak

### Akceptujesz przez scalenie

Scalenie akceptuje te punkty; jeśli któryś Ci nie odpowiada, napisz który.

1. Wypisywanie wierszy `Actor:` razem z nagłówkami. Każda tura ma ten sam nagłówek i te same sekcje, kto by ją nie pisał, więc same nagłówki nie pokazują, która tura jest ostatnią turą refinera; zasada czytania wypisuje więc wiersz, który nazywa autora każdej tury. To wykracza poza słowa zadania. Inną drogę — skrypt albo spis tur w nagłówku — odłożyła Twoja odpowiedź na drugie pytanie zadania.
2. Czytanie przed usunięciem skończonej rozmowy jest zapisane w samej decyzji, jako jej drugi akapit: najnowsza wersja każdego pytania, każda sekcja odpowiedzi i każda sekcja odpowiedzi człowieka. Zadanie prosiło o to czytanie w krokach porządkowania; przegląd wykrył, że bez zapisu w decyzji porządkowanie byłoby z nią sprzeczne.

## Koszt

Około 39 minut czasu pracy i 19,1 mln tokenów (z wejściem z pamięci podręcznej; autor i orkiestrator na Sonnet 5.5, recenzenci na Opus 5.5). Jedna runda przeglądu całej zmiany z jedną poprawką (dwie uwagi blokujące i cztery drobne poprawione) i jednym przeglądem poprawki; krok zwrotny niczego nie zmienił; potem jeszcze jedna poprawka i przegląd po czerwonym przebiegu CI (niżej). Tabela etapów jest w zatwierdzonym zapisie (`stages.md`).

## Jak scalić

Scal zwykłym scaleniem z commitem scalającym, bez squasha i rebase, żeby link do zapisu po jego commicie przetrwał.

</details>

## Technical changes

The change is one commit of the author and one of the fix. The sentence below says what it concerns first; the code places follow.

- `9ce3c007`: the resumption paragraph, the rule of a refiner's turn and the cleanup paragraph in `project-level/lead/conversation_template.md`; the references in `project-level/lead/skill/SKILL.md`, `project-level/lead/answering.md`, `project-level/task/skill/orchestrated_mode.md` and `project-level/plan/skill/delegated_mode.md` now point to that paragraph in place of "all turns"; WAY-426 and WAY-427 in `foundations/decisions.md`.
- `731c239a`: the fix of the review: `delegated_mode.md` names the paragraph it refers to; WAY-426 carries the reading before cleanup; its *complies* example says "its newest version"; the fillable `### Questions` skeleton of the template has a line for the one-line mention; `SKILL.md` step 3.2 says "answer fields"; `answering.md` names the template in the package paragraph.

- `8b242bb6`: the fix of the red CI run: `project-level/lead/skill/SKILL.md` named the template by its bare file name at three places, which the test of references between skill files does not resolve; it now gives the path from the repository's root.

## Checks

- Final gate: the CI run on the request's last head; the cycle has no local time of it. The first run, on head `596e320c` ([run](https://github.com/mariusznazar/the-way/actions/runs/50438888488)), was red: `tests` failed in 1 min 22 s and `tests-windows` in 13 min 34 s, both on one test, `test_no_skill_file_holds_a_dead_pointer` of the directory `product-guidelines` (a bare file name in `project-level/lead/skill/SKILL.md`); it was fixed in `8b242bb6` and reviewed (PASS). The result of the run on the new head is filled in below once it ends.
- Base: the list of failing tests before the change is empty, taken from the final gate (CI, success) of the merged request of the cycle `readiness-check-length-limits`, whose copy of the record is `docs/task-cycles/readiness-check-length-limits/cycle.md` (added in `1d1bef9a`); base `33adedc8` is a merge commit whose tree equals that of its second parent, so no gate was run on it.
- Own-work checks: `python -B elements/common/foundation_check.py` exit 0, 0 errors; `python -B -m pytest project-level -q -x` exit 0, 331 passed (author, on `731c239a`); the reviewer ran `instruction-files/check_instructions.py` (0 warnings), the private-path checks on the six files and two focused test files (21 passed). The author did not run the heading listing on a real conversation; the reviewer did, read-only, on the tutorial conversation, and both acceptance criteria held.
- Not run: the full gate on the cycle's own system (CI is the final gate); `python -B agent-instructions/skill_entry_points.py --check` does not exist, and no skill name or description changed.
- Remarks check and check of the form of the rounds, on the original: `python -B task-cycle/remarks_check.py .runs/task-cycles/resume-reads-conversation-ranges` exit 0, `python -B task-cycle/record_form_check.py .runs/task-cycles/resume-reads-conversation-ranges` exit 0 (1 run each); on the copy (`docs/task-cycles/resume-reads-conversation-ranges`, commit `8835a565`) the same two commands exit 0 (1 run each); `python -B task-cycle/private_paths_check.py` on the copy exit 0 after one cleaning pass (2 runs; the first listed absolute paths and a note link, which were replaced), and on this description exit 0; `python -B task-cycle/image_files_check.py` on the copy exit 0 (1 run); the form check `python -B task-cycle/request_check.py` on this description exit 0.
- Working copies left: none. Directories of earlier tasks kept: none.

## Foundation entries

- WAY-426 (row 1): a resuming agent reads the header, the turns from the last refiner's turn, every `### Human answers`, and for each question not written in full its newest version and later `### Answers`, an earlier part only where the text points to it, and finds the ranges from the heading lines. Marked `row 1`; the `Actor:` lines and the second paragraph (the reading before cleanup) are marked `the cycle's`.
- WAY-427 (row 2): a refiner's turn writes in full only new and changed questions, names each other in one line with the turn of its newest version, and the package for the human carries each open question whole. Marked `row 2`.
- No pair of examples was added beyond the `complies` and `violates` of each decision's *Verification*, and no invariant test, surface or *Violated* mark changes; `foundation_check.py` lists nothing.

## Minor findings

- Review of the fix of the red CI run, within the task, not fixed: the three changed lines in `project-level/lead/skill/SKILL.md` (57, 155, 217) are now much longer than the lines around them and could be rewrapped.
- Review of the fix, within the task, not fixed: three added lines are longer than the lines around them: the `violates` line of WAY-426 in `foundations/decisions.md` (131 characters), `project-level/lead/answering.md:58` (125) and `project-level/plan/skill/delegated_mode.md:5` (146). "No reader is misled; rewrapping would match the surrounding text."

## Findings outside the task's scope

none

## Course of the cycle

- **Task and sources:** one independent task: the refinement-conversation reading of the project-leading session; the frozen task copy is in the record.
- **Process pin:** not applicable (the-way itself).
- **Spec:** none; the task's rows and answered questions left no open design choice.
- **Route:** one author without a plan, class `same`; one review round of the whole change (FAIL, one fix, PASS), then a fix and its review (PASS) after the red CI run.
- **Plan:** none.
- **Choices:** 2 other choices of the cycle (the `Actor:` lines and the reading before cleanup in WAY-426), questions table in the record.
- **Blocking findings left:** none.
- **Record:** https://github.com/mariusznazar/the-way/tree/8835a565adff12c747affa4c13aefc951828fafe/docs/task-cycles/resume-reads-conversation-ranges
