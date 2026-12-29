**State: ready** — two small items below ask whether to fix them, make a task of them or let them through.

## What you will see

A task cycle repeats fewer tests and waits less. The agent that makes a change, the agent that merges the main branch and the reviewers now run on your computer only the test files named one by one, never a whole folder of tests, unless a project's own rules know nothing smaller. All the tests run on GitHub in the middle of a large task, ordered by the leading session: after each merge of the main branch between two pieces without waiting, and after the last piece with a wait of at most 30 minutes before the review of the whole change. A long measurement, such as a balance run of a game, that the next step does not depend on is no longer waited for during a piece: the leading session orders it and collects the result before that review. An agent that tunes numbers by the result still waits. Where a project cannot start its tests on GitHub by hand, only the ban on folders applies, and the last run before the merge checks everything.

### Underneath

One new decision holds the rule, and the instructions of the agents and of the leading session follow it. The longer procedure of the ordered runs stands in a file of its own.

## For you to decide

### Needed from you

none

### Fix or let through

1. For a run on GitHub in the middle of a task, the leading session puts the work on a temporary branch and deletes it later. The wording lets it delete that branch as soon as it stops waiting, also while the run still stands in a queue, so a wanted result could be lost. A person working with the process would see a measurement reported as not done; the tests themselves run again before the merge in any case. Fixing it here costs one short correction with its review; undoing it, nothing. A task costs a later session; undoing it, nothing. Letting it through costs nothing today and shows the first time a queued run is dropped; undoing it, a later change. I recommend fixing it here, since it is one sentence. Its weak point: a correction round costs more than the sentence is worth if queued runs turn out to survive the deletion, which nobody checked. Fix it in this request, make a task of it, or let it through? (Minor findings, 1)
2. The instructions of the planner and of the plan's reviewer do not yet say that the tests of a piece are named file by file. A plan could name a whole folder; the agent making that piece then reports a mismatch instead of running it, and the person working with the process reads that noise. Fixing it here changes files the task left to another task, at the price of a correction with its review and a possible clash with that task; undoing it, one revert. A task, or a line added to that other task, costs a later session; undoing it, nothing. Letting it through costs nothing today; undoing it, a later change. I recommend making a task of it, since another task already changes those files. Its weak point: until then a plan can still ask for a folder. Fix it in this request, make a task of it, or let it through? (Findings outside the task's scope, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

3. The task says to push the task's branch for a run on GitHub. The cycle pushes the same commit to a temporary branch instead: some recoveries throw commits away, and a pushed task branch could then only be updated by force, which is forbidden.
4. A measurement that misses a requirement is fixed even when its result arrives after the review of the whole change has started, and that fix gets a review of its own. Only writing it down would hide an unmet requirement.
5. A fix made after a failed run on GitHub in the middle of a task is not counted among the review rounds, because it has no review of its own; the audit of cycle costs will not count it as a round.
6. A measurement left by a later fix or correction is waited for before the review of that fix or correction. The task spoke only of the review of the whole change.
7. The new decision holds the rule, and beyond the wording accepted with the task it adds the exception for a project whose smallest choice of tests is a folder, and an example of following and of breaking the rule. (Foundation entries, 1)

## Cost

About 35 minutes of working time, 12.3 million tokens, of which 11.6 million read from cache; the strongest allowed model wrote and reviewed the change. One round of review fixes. The table of stages is in the record linked below.

## How to merge

Merge with a merge commit that keeps the commits, since the link to the record survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — dwa drobne punkty niżej pytają, czy je poprawić, zrobić z nich zadanie, czy przepuścić.

## Co zobaczysz

Cykl zadania mniej powtarza testy i mniej czeka. Agent robiący zmianę, agent dołączający gałąź główną i recenzenci puszczają na twoim komputerze tylko pliki testów wskazane z nazwy, nigdy cały katalog, chyba że zasady projektu nie znają nic mniejszego. Wszystkie testy w trakcie dużego zadania idą na GitHubie, zamawia je sesja prowadząca: po każdym dołączeniu gałęzi głównej między kawałkami bez czekania, a po ostatnim kawałku z czekaniem najwyżej 30 minut przed przeglądem całości. Na długi pomiar, na przykład balansu gry, od którego nie zależy następny krok, nikt już nie czeka w trakcie kawałka: zamawia go sesja prowadząca i odbiera wynik przed tym przeglądem. Agent, który stroi liczby według wyniku, czeka jak dotąd. Gdzie projekt nie pozwala uruchomić testów na GitHubie ręcznie, działa sam zakaz katalogów, a wszystko sprawdza ostatni przebieg przed scaleniem.

### Pod spodem

Regułę trzyma jedna nowa decyzja, a instrukcje agentów i sesji prowadzącej za nią idą. Dłuższy opis zamawianych przebiegów stoi w osobnym pliku.

## Do twojej decyzji

### Potrzebne od ciebie

none

### Poprawić albo przepuścić

1. Do przebiegu na GitHubie w trakcie zadania sesja prowadząca wystawia pracę na tymczasową gałąź i potem ją kasuje. Brzmienie pozwala skasować ją od razu, gdy przestaje czekać, także gdy przebieg stoi jeszcze w kolejce, więc potrzebny wynik mógłby przepaść. Zobaczysz wtedy pomiar opisany jako niewykonany; same testy i tak idą jeszcze raz przed scaleniem. Poprawka tutaj to jedna krótka korekta z przeglądem; cofnięcie nic nie kosztuje. Zadanie to osobna sesja później; cofnięcie nic nie kosztuje. Przepuszczenie dziś nic nie kosztuje i wyjdzie przy pierwszym zgubionym przebiegu z kolejki; cofnięcie to późniejsza zmiana. Polecam poprawić tutaj, bo to jedno zdanie. Słaby punkt: jeśli przebieg z kolejki przeżywa skasowanie gałęzi, czego nikt nie sprawdził, runda korekty kosztuje więcej niż to zdanie jest warte. Poprawić w tym PR, zrobić zadanie czy przepuścić? (Minor findings, 1)
2. Instrukcje planisty i przeglądu planu nie mówią jeszcze, że testy kawałka wskazuje się plik po pliku. Plan może wskazać cały katalog; agent robiący kawałek zgłosi wtedy niezgodność zamiast go puścić, a ty przeczytasz ten szum. Poprawka tutaj rusza pliki, które zadanie zostawiło innemu zadaniu, za cenę korekty z przeglądem i możliwego zderzenia; cofnięcie to jeden revert. Zadanie albo dopisek do tamtego zadania to późniejsza sesja; cofnięcie nic nie kosztuje. Przepuszczenie dziś nic nie kosztuje; cofnięcie to późniejsza zmiana. Polecam zrobić z tego zadanie, bo inne zadanie i tak zmienia te pliki. Słaby punkt: do tego czasu plan nadal może prosić o katalog. Poprawić w tym PR, zrobić zadanie czy przepuścić? (Findings outside the task's scope, 1)

### Akceptujesz przez merge

Merge przyjmuje te punkty; jeśli któryś ci nie pasuje, napisz który.

3. Zadanie każe wypchnąć gałąź zadania do przebiegu na GitHubie. Cykl wypycha ten sam commit na tymczasową gałąź: część dróg odzyskiwania wyrzuca commity, a wypchniętą gałąź zadania dałoby się potem zaktualizować tylko siłą, czego robić nie wolno.
4. Pomiar, który nie spełnia wymagania, jest naprawiany także wtedy, gdy wynik przyszedł po starcie przeglądu całości, i ta naprawa dostaje własny przegląd. Samo zapisanie ukryłoby niespełnione wymaganie.
5. Naprawa po czerwonym przebiegu na GitHubie w trakcie zadania nie liczy się jako runda przeglądu, bo nie ma własnego przeglądu; audyt kosztów cykli nie policzy jej jako rundy.
6. Na pomiar zostawiony przez późniejszą poprawkę albo korektę czeka się przed przeglądem tej poprawki albo korekty. Zadanie mówiło tylko o przeglądzie całości.
7. Nowa decyzja trzyma regułę i poza brzmieniem przyjętym z zadaniem dodaje wyjątek dla projektu, w którym najmniejszym wyborem testów jest katalog, oraz przykład zachowania i złamania reguły. (Foundation entries, 1)

## Koszt

Około 35 minut pracy, 12,3 mln tokenów, z czego 11,6 mln czytanych z pamięci podręcznej; zmianę pisał i przeglądał najmocniejszy dozwolony model. Jedna runda poprawek po przeglądzie. Tabela etapów jest w zapisie przebiegu.

## Jak scalić

Commitem scalającym, który zachowuje commity, bo tylko wtedy przetrwa link do zapisu przebiegu.

</details>

## Technical changes

- What changed: which tests an agent runs and who orders the rest. `c84f8cfd` adds WAY-441, changes `task-cycle/change/SKILL.md`, `task-cycle/review/SKILL.md`, step 9 and step 12 of `task-cycle/skill/SKILL.md`, the record and request templates, and adds `task-cycle/skill/ordered_runs.md`.
- The review's three findings are fixed in `a31f5f5a`: a run now goes to a branch of its own, the last look for a late measurement opens the publishing step, and a test that failed in a local gate is among those an agent may run.

## Checks

- The final gate is the CI run on the last head of this request; its result is added below when it ends. No full run was made on the author's system.
- Focused checks passed: `python -B elements/common/foundation_check.py` exit 0; `python -B instruction-files/check_instructions.py` exit 0; `python -B agent-instructions/skill_entry_points.py` exit 0; the test directories `task-cycle`, `elements/common`, `product-guidelines`, `agent-instructions`, `process-audit`, `gate`, `instruction-files` and `installation` passed on the first commit, and the first four again on the fix.
- Not run: no agent has yet worked a cycle by the new text, so how it is applied is unverified.

## Foundation entries

1. WAY-441 (`the cycle's`): before the final gate the agents of a cycle run on their own system only tests named by file, the orchestrator orders all the tests in CI between slices and before the review of the whole change, and nobody waits during a slice for a long measurement that the next change does not need. The pair of examples it carries:
   - complies: an executor runs the two test files that its slice changes and the one that its *Checks* names; after a merge of the target branch between two slices the orchestrator starts the run of all the tests in CI and dispatches the next slice at once; an author whose change is ready names a measurement of 40 minutes in its report, and the orchestrator orders it; in the-way an author runs the tests of one directory, the smallest selection its rules give;
   - violates: an executor runs every test of a directory by a pattern, because the ban names only the full tests; a reviewer lists each file of a directory in one command; the reviewer of a merge repeats all the tests on the cycle's own system; the review of the whole change starts while the run after the last slice still goes and its wait has not passed; an agent waits 40 minutes for a measurement and then goes on to a change that the result does not touch.

## Minor findings

1. The rule for deleting the branch of a run can lose a wanted result. Reviewer: "The branch goes \"once you have read the result, or no longer wait for it\". [...] \"Once you have read the result, or will not look for it again\" would settle it." Place: `task-cycle/skill/ordered_runs.md`, lines 18-22.

## Findings outside the task's scope

1. The planner is not told to name test files. Reviewer: "`task-cycle/plan/SKILL.md`, *Checks*, does not tell the planner to name tests by file. Outside the task: its *Context* keeps `task-cycle/plan/` for another task."
2. A stated reason no longer holds on every route. Reviewer: "WAY-403, *Rationale*: \"a task branch reaches the remote only when its request opens\" stops being true on some routes. Outside the task: WAY-420 leaves a *Rationale* as it is, and the rule of WAY-403 still holds." The fix that followed pushes runs to a branch of their own, so the sentence is true again.
3. The list of merges at which decisions are renumbered lacks the merge between slices. Reviewer: "\"The renumbering of the task's decisions\" lists the merges it is read at and does not list a merge between slices. Outside the task: the list was so before the change." Place: `task-cycle/skill/SKILL.md`.

## Course of the cycle

- **Task and sources:** repeat fewer tests and measurements in a task cycle; an independent task, read at its state of 2026-12-29.
- **Process pin:** `f540a6a2`, the head of `foundations` at the start.
- **Spec:** none, the task left no open design choice.
- **Route:** one author without a plan, since one agent holds the change.
- **Plan:** none.
- **Choices:** 7 choices of the author and 1 of the orchestrator, in the questions table and reports of the record.
- **Blocking findings left:** none
- **Record:** linked once committed.
