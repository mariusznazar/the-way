**State: ready** — corrected for your answer to an item: both fixes you asked for are made, and nothing below waits for an answer.

## What you will see

A task cycle repeats fewer tests and waits less. The agent that makes a change, the agent that merges the main branch and the reviewers now run on your computer only the test files named one by one, never a whole folder of tests, unless a project's own rules know nothing smaller. All the tests run on GitHub in the middle of a large task, ordered by the leading session: after each merge of the main branch between two pieces without waiting, and after the last piece with a wait of at most 30 minutes before the review of the whole change. A long measurement, such as a balance run of a game, that the next step does not depend on is no longer waited for during a piece: the leading session orders it and collects the result before that review. An agent that tunes numbers by the result still waits. A plan of a large task now names the tests of each piece file by file. Where a project cannot start its tests on GitHub by hand, only the ban on folders applies, and the last run before the merge checks everything.

### Underneath

One new decision holds the rule, and the instructions of the agents and of the leading session follow it. The longer procedure of the ordered runs stands in a file of its own.

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

1. The task says to push the task's branch for a run on GitHub. The cycle pushes the same commit to a temporary branch instead: some recoveries throw commits away, and a pushed task branch could then only be updated by force, which is forbidden.
2. A measurement that misses a requirement is fixed even when its result arrives after the review of the whole change has started, and that fix gets a review of its own. Only writing it down would hide an unmet requirement.
3. A fix made after a failed run on GitHub in the middle of a task is not counted among the review rounds, because it has no review of its own; the audit of cycle costs will not count it as a round.
4. A measurement left by a later fix or correction is waited for before the review of that fix or correction. The task spoke only of the review of the whole change.
5. A run on GitHub that cannot be cancelled keeps its temporary branch, and the request says so. Your remark did not cover that case; deleting the branch anyway would go against it.
6. The new decision holds the rule, and beyond the wording accepted with the task it adds the exception for a project whose smallest choice of tests is a folder, and an example of following and of breaking the rule. (Foundation entries, 1)
7. This correction answered your answer to two items of this request, and the cycle judged that the task required one of the changes, keeping the temporary branch while its run goes, and did not require the other, the sentences for the planner.

## Cost

About 43 minutes of working time, 19.8 million tokens, of which 18.8 million read from cache; the strongest allowed model wrote and reviewed the change. One round of review fixes and one correction for your answer. The table of stages is in the record linked below.

## How to merge

Merge with a merge commit that keeps the commits, since the link to the record survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — poprawione po twojej odpowiedzi na punkty: obie poprawki, o które prosiłeś, są zrobione i nic niżej nie czeka na odpowiedź.

## Co zobaczysz

Cykl zadania mniej powtarza testy i mniej czeka. Agent robiący zmianę, agent dołączający gałąź główną i recenzenci puszczają na twoim komputerze tylko pliki testów wskazane z nazwy, nigdy cały katalog, chyba że zasady projektu nie znają nic mniejszego. Wszystkie testy w trakcie dużego zadania idą na GitHubie, zamawia je sesja prowadząca: po każdym dołączeniu gałęzi głównej między kawałkami bez czekania, a po ostatnim kawałku z czekaniem najwyżej 30 minut przed przeglądem całości. Na długi pomiar, na przykład balansu gry, od którego nie zależy następny krok, nikt już nie czeka w trakcie kawałka: zamawia go sesja prowadząca i odbiera wynik przed tym przeglądem. Agent, który stroi liczby według wyniku, czeka jak dotąd. Plan dużego zadania wskazuje teraz testy każdego kawałka plik po pliku. Gdzie projekt nie pozwala uruchomić testów na GitHubie ręcznie, działa sam zakaz katalogów, a wszystko sprawdza ostatni przebieg przed scaleniem.

### Pod spodem

Regułę trzyma jedna nowa decyzja, a instrukcje agentów i sesji prowadzącej za nią idą. Dłuższy opis zamawianych przebiegów stoi w osobnym pliku.

## Do twojej decyzji

### Potrzebne od ciebie

none

### Poprawić albo przepuścić

none

### Akceptujesz przez merge

Merge przyjmuje te punkty; jeśli któryś ci nie pasuje, napisz który.

1. Zadanie każe wypchnąć gałąź zadania do przebiegu na GitHubie. Cykl wypycha ten sam commit na tymczasową gałąź: część dróg odzyskiwania wyrzuca commity, a wypchniętą gałąź zadania dałoby się potem zaktualizować tylko siłą, czego robić nie wolno.
2. Pomiar, który nie spełnia wymagania, jest naprawiany także wtedy, gdy wynik przyszedł po starcie przeglądu całości, i ta naprawa dostaje własny przegląd. Samo zapisanie ukryłoby niespełnione wymaganie.
3. Naprawa po czerwonym przebiegu na GitHubie w trakcie zadania nie liczy się jako runda przeglądu, bo nie ma własnego przeglądu; audyt kosztów cykli nie policzy jej jako rundy.
4. Na pomiar zostawiony przez późniejszą poprawkę albo korektę czeka się przed przeglądem tej poprawki albo korekty. Zadanie mówiło tylko o przeglądzie całości.
5. Przebieg na GitHubie, którego nie da się anulować, zachowuje swoją tymczasową gałąź, a PR o tym mówi. Twoja uwaga nie obejmowała tego przypadku; skasowanie gałęzi mimo to byłoby jej wbrew.
6. Nowa decyzja trzyma regułę i poza brzmieniem przyjętym z zadaniem dodaje wyjątek dla projektu, w którym najmniejszym wyborem testów jest katalog, oraz przykład zachowania i złamania reguły. (Foundation entries, 1)
7. Ta korekta odpowiada na twoją odpowiedź na dwa punkty tego PR, a cykl ocenił, że zadanie wymagało jednej ze zmian, zachowania tymczasowej gałęzi póki przebieg trwa, a drugiej, zdań dla planisty, nie wymagało.

## Koszt

Około 43 minut pracy, 19,8 mln tokenów, z czego 18,8 mln czytanych z pamięci podręcznej; zmianę pisał i przeglądał najmocniejszy dozwolony model. Jedna runda poprawek po przeglądzie i jedna korekta po twojej odpowiedzi. Tabela etapów jest w zapisie przebiegu.

## Jak scalić

Commitem scalającym, który zachowuje commity, bo tylko wtedy przetrwa link do zapisu przebiegu.

</details>

## Technical changes

- What changed: which tests an agent runs and who orders the rest. `c84f8cfd` adds WAY-441, changes `task-cycle/change/SKILL.md`, `task-cycle/review/SKILL.md`, step 9 and step 12 of `task-cycle/skill/SKILL.md`, the record and request templates, and adds `task-cycle/skill/ordered_runs.md`.
- The review's three findings are fixed in `a31f5f5a`: a run now goes to a branch of its own, the last look for a late measurement opens the publishing step, and a test that failed in a local gate is among those an agent may run.
- The correction you asked for, `4b712168`: the branch of a run is deleted only once the run has ended or been cancelled, and the planner and the review of the plan name tests by file (`task-cycle/plan/SKILL.md`, `task-cycle/skill/planning.md`).

## Checks

- The final gate is the CI run on the last head of this request; its result is added below when it ends. No full run was made on the author's system.
- Focused checks passed: `python -B elements/common/foundation_check.py` exit 0; `python -B instruction-files/check_instructions.py` exit 0; `python -B agent-instructions/skill_entry_points.py` exit 0; the test directories `task-cycle`, `elements/common`, `product-guidelines`, `agent-instructions`, `process-audit`, `gate`, `instruction-files` and `installation` passed on the first commit, and the first four again on the fix; on the correction, `task-cycle` and `product-guidelines` passed. Cancelling a real CI run was not tried.
- Checks on the record: `python -B task-cycle/private_paths_check.py` on the description exit 0 and on the copy exit 0 (15 files); `python -B task-cycle/image_files_check.py` on the copy exit 0; `python -B task-cycle/remarks_check.py` on the original with `--apply` exit 0 and on the copy exit 0; `python -B task-cycle/request_check.py` exit 0.
- Not run: no agent has yet worked a cycle by the new text, so how it is applied is unverified.

## Foundation entries

1. WAY-441 (`the cycle's`): before the final gate the agents of a cycle run on their own system only tests named by file, the orchestrator orders all the tests in CI between slices and before the review of the whole change, and nobody waits during a slice for a long measurement that the next change does not need. The pair of examples it carries:
   - complies: an executor runs the two test files that its slice changes and the one that its *Checks* names; after a merge of the target branch between two slices the orchestrator starts the run of all the tests in CI and dispatches the next slice at once; an author whose change is ready names a measurement of 40 minutes in its report, and the orchestrator orders it; in the-way an author runs the tests of one directory, the smallest selection its rules give;
   - violates: an executor runs every test of a directory by a pattern, because the ban names only the full tests; a reviewer lists each file of a directory in one command; the reviewer of a merge repeats all the tests on the cycle's own system; the review of the whole change starts while the run after the last slice still goes and its wait has not passed; an agent waits 40 minutes for a measurement and then goes on to a change that the result does not touch.

## Minor findings

none

## Findings outside the task's scope

1. A stated reason no longer holds on every route. Reviewer: "WAY-403, *Rationale*: \"a task branch reaches the remote only when its request opens\" stops being true on some routes. Outside the task: WAY-420 leaves a *Rationale* as it is, and the rule of WAY-403 still holds." The fix that followed pushes runs to a branch of their own, so the sentence is true again.
2. The list of merges at which decisions are renumbered lacks the merge between slices. Reviewer: "\"The renumbering of the task's decisions\" lists the merges it is read at and does not list a merge between slices. Outside the task: the list was so before the change." Place: `task-cycle/skill/SKILL.md`.

## Course of the cycle

- **Task and sources:** repeat fewer tests and measurements in a task cycle; an independent task, read at its state of 2026-12-29.
- **Process pin:** `f540a6a2`, the head of `foundations` at the start.
- **Spec:** none, the task left no open design choice.
- **Route:** one author without a plan, since one agent holds the change.
- **Plan:** none.
- **Choices:** the choices of the author, its correction included, and 1 of the orchestrator, in the questions table and reports of the record.
- **Blocking findings left:** none
- **Record:** [cycle record](https://github.com/mariusznazar/the-way/blob/ddf76a9fa9a06a0e6a5049ae262406ffccaf5b43/docs/task-cycles/fewer-test-reruns/cycle.md).
