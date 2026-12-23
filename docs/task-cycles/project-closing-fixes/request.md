**State: ready** — one item under "Fix or let through" waits for your answer; the rest you accept by merging.

## What you will see

The reader of a project plan's state now recognises finished tasks by itself. Before, it confirmed none of the 33 tasks finished in projects 2, 3 and 4 of the game; now it confirms all 33, each checked by hand against its record and its merged request. It ties a cleaned record to its task by the plan's file name and the task's name, and when it cannot tell, it says so instead of guessing. On copies of today's plans it also proposes "done" for four tasks of projects 3 and 4 that the plans do not yet show as done; their requests are merged.

Closing a project now asks one short question: which parts of the scope were delivered only in part, and which measures of success are already known. Your words go into the closing entry. Before asking where a dropped task goes, the agent checks whether the next project has already decided it, and it warns you when your choice would change an approved definition.

### Underneath

The change is in the script that reads the records of task cycles and in the written steps of closing a project. No script of closing was added.

## For you to decide

### Needed from you

none

### Fix or let through

1. A record of another project's task with the same name can still be reported as a conflict, if that record only describes its plan in words instead of naming its file, and either still carries the full path of its source or the plan links a saved copy of the task. You would see it while leading a project: the task gets no progress proposal until you resolve the conflict. No record in the game has this form today. Fixing it now costs one more round of fix and review; undoing it, nothing. Making a task of it costs a later cycle, and the false conflict can appear until then; undoing it, nothing. Letting it through costs nothing today, and a false conflict would cost you one manual check; undoing it, a later fix. I recommend letting it through, because the case needs a record that no cycle has written so far. The weak point: cycle records are written by agents, so such a line can appear. Fix it in this request, make a task of it, or let it through? (Minor findings, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. When a record only describes its plan in words, or adds a note after the file name, the reader leaves the task unconfirmed and says why. Reading the name out of such a line would be guessing.
3. A record that names a different plan from the one its saved task copy names is now reported as a conflict also in the short written form, which was not read before.
4. In an already approved definition of the next project, a dropped task you choose to add goes at the end of the section on inputs and constraints. The place right above the approval note, which the task's wording suggests, would block the new approval.
5. One explanation in the decision on what the cycle removes from its records was rewritten: the reader no longer loses proof on cleaned records, and it cannot tell apart two projects of one product that share both a plan file name and a task name.
6. Tests that hold the rule of the reader were changed: a cleaned record that matches by names is now confirmed, where before it stayed unconfirmed. Two new cases keep "unconfirmed" for two matching records and for a plan that cannot be told.

## Cost

About 1 hour 30 minutes of agents' work before the request, 24.7 million tokens, of which 23.6 million were read from cache (19.6 million on Sonnet 5.6, 5.1 million on Opus 5.6). One round of fix and review, then one review of the last comparison step. The table of stages is in the record (link under "Course of the cycle"). Directories of two earlier tasks still stand because the script could not tell they were no longer needed; nothing here waits for them, and you may remove them by hand.

## How to merge

Merge with a merge commit, which keeps the commits; the link to the record survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — jedna pozycja w „Naprawić czy przepuścić” czeka na Twoją odpowiedź; resztę przyjmujesz scaleniem.

## Co zobaczysz

Skrypt stanu planu projektu sam rozpoznaje teraz zrobione zadania. Wcześniej nie potwierdzał żadnego z 33 zadań zrobionych w projektach 2, 3 i 4 gry; teraz potwierdza wszystkie 33, a każde sprawdzono ręcznie z jego zapisem i scaloną prośbą. Oczyszczony zapis wiąże z zadaniem po nazwie pliku planu i nazwie zadania, a gdy nie da się tego ustalić, mówi to, zamiast zgadywać. Na kopiach dzisiejszych planów proponuje też „zrobione” dla czterech zadań z projektów 3 i 4, których plany jeszcze tak nie pokazują; ich prośby są scalone.

Zamykanie projektu zadaje teraz jedno krótkie pytanie: co z zakresu dowieziono tylko w części i które miary sukcesu są już znane. Twoje słowa trafiają do wpisu zamknięcia. Zanim agent zapyta o miejsce porzuconego zadania, sprawdza, czy następny projekt już o nim rozstrzygnął, i ostrzega, gdy Twój wybór zmieniłby zatwierdzoną definicję.

### Pod spodem

Zmiana jest w skrypcie czytającym zapisy przebiegów zadań i w spisanych krokach zamykania projektu. Żaden nowy skrypt nie powstał.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Naprawić czy przepuścić

1. Zapis zadania o tej samej nazwie z innego projektu może nadal zostać zgłoszony jako sprzeczność, gdy tylko opisuje swój plan słowami zamiast podać nazwę pliku, a przy tym ma jeszcze pełną ścieżkę źródła albo plan wskazuje zapisaną kopię zadania. Zobaczysz to przy prowadzeniu projektu: zadanie nie dostanie propozycji postępu, dopóki nie rozstrzygniesz sprzeczności. W grze nie ma dziś żadnego zapisu w tej formie. Naprawa teraz kosztuje jeszcze jedną rundę poprawki i przeglądu; cofnięcie nic. Zrobienie z tego zadania kosztuje późniejszy przebieg, a fałszywa sprzeczność może się do tego czasu pojawić; cofnięcie nic. Przepuszczenie nic dziś nie kosztuje, a fałszywa sprzeczność kosztowałaby Cię jedno ręczne sprawdzenie; cofnięcie to późniejsza poprawka. Polecam przepuścić, bo potrzeba zapisu, jakiego żaden przebieg dotąd nie napisał. Słaba strona: zapisy piszą agenci, więc taka linia może się pojawić. Naprawić w tej prośbie, zrobić z tego zadanie czy przepuścić? (Minor findings, 1)

### Przyjmujesz scaleniem

Scalenie przyjmuje te pozycje; jeśli któraś Ci nie pasuje, powiedz która.

2. Gdy zapis tylko opisuje swój plan słowami albo dopisuje coś po nazwie pliku, skrypt zostawia zadanie niepotwierdzone i mówi dlaczego. Wyłuskiwanie nazwy z takiej linii byłoby zgadywaniem.
3. Zapis, który wskazuje inny plan niż zapisana kopia jego zadania, jest teraz sprzecznością także w krótkiej formie, której wcześniej skrypt nie czytał.
4. W już zatwierdzonej definicji następnego projektu porzucone zadanie, które zdecydujesz dopisać, staje na końcu części o danych wejściowych i ograniczeniach. Miejsce tuż nad wpisem zatwierdzenia, które sugeruje brzmienie zadania, zablokowałoby ponowne zatwierdzenie.
5. Przepisano jedno uzasadnienie w decyzji o tym, co przebieg usuwa ze swoich zapisów: skrypt nie traci już dowodu na oczyszczonych zapisach, a nie odróżni dwóch projektów jednego produktu z tą samą nazwą pliku planu i tą samą nazwą zadania.
6. Zmieniły się testy trzymające regułę skryptu: oczyszczony zapis pasujący po nazwach jest teraz potwierdzany, a wcześniej zostawał niepotwierdzony. Dwa nowe przypadki pilnują „niepotwierdzone” przy dwóch pasujących zapisach i przy planie, którego nie da się ustalić.

## Koszt

Około 1 godziny 30 minut pracy agentów przed prośbą, 24,7 miliona tokenów, z czego 23,6 miliona z pamięci podręcznej (19,6 miliona na Sonnet 5.6, 5,1 miliona na Opus 5.6). Jedna runda poprawki i przeglądu, potem jeden przegląd ostatniego porównania. Tabela etapów jest w zapisie przebiegu (odnośnik w części „Course of the cycle”). Katalogi dwóch wcześniejszych zadań nadal stoją, bo skrypt nie mógł stwierdzić, że są niepotrzebne; nic tu na nie nie czeka i możesz je usunąć ręcznie.

## Jak scalić

Scal commitem scalającym, który zachowuje commity; tylko wtedy odnośnik do zapisu przetrwa.

</details>

## Technical changes

- **The reader** (`29ed24f5`, `project-level/plan_state.py`): ties a record with no absolute source path, for a task with no linked frozen copy, by plan file name and task name; reads two forms of `Task relation:`; finds a frozen task written from the repository root; passes over the record of the same-named task of another plan; leaves a snapshot with two matching records unchecked.
- **Closing** (`29ed24f5`, `project-level/lead/skill/closure.md`): the question on partial delivery and success measures with two new sub-items, the check of the next project, the warning on an approved definition, the decision numbers.
- **Texts and foundation** (`29ed24f5`): WAY-153, WAY-308 *Rationale*, `task-cycle/skill/SKILL.md`, `task-cycle/record_template.md`.
- **Fix of the review** (`2d15b09c`): a relation line that only describes its plan is unchecked, not a conflict; the section of a dropped task goes at the end of `Inputs and constraints`.
- **Return step** (`cd07558c`): one sentence of WAY-153 narrowed to what the code does, and one reason added to two rules of `closure.md`.
- **Merge** (`b9a53266`): `foundations` at `422a5664` (#186), no conflict.

## Checks

- The final gate is the CI run on the last head of this request; its result is added here when it ends.
- Own-work check of the author: the case of another plan's record with a linked copy; its test failed on the old code and passes now.
- Acceptance measurement: 33 of 33 `done` tasks of the loop2 plans of projects 2, 3 and 4 confirmed, 0 before, on copies; `samouczek` of projects 2 and 4 confirmed from its own record each.
- Focused tests of `project-level`, `agent-instructions`, `product-guidelines`, the foundation check and the instruction check passed in the agents' runs; no run of the gate on the cycle's own system.
- Form check: `python -B task-cycle/request_check.py`, exit 0. Private paths check of this description: exit 0.
- Directories of earlier tasks kept: `audit-drop-two-measures` (branch `task/audit-drop-two-measures`, no merge git can see on the target branch), `misleading-sentences` (branch `task/misleading-sentences`, commits not on origin and no merge git could see at the start).

## Foundation entries

- WAY-153, `row 1`: a record with no absolute source path, for a task whose plan links no frozen copy, is tied by plan file name and task name; where two records of one snapshot match, or the names do not establish the plan, the task stays unchecked there with the reason.
- WAY-308, `the cycle's`: its *Rationale* says the reader no longer needs the absolute source path of a cleaned record and cannot tell apart two projects of one product with the same plan file name and task name. Binding sentences unchanged.
- Invariant test of `project-plan-state-evidence` changed: `test_unanchored_same_basename_provenance_remains_unchecked` is replaced by `test_two_records_of_one_snapshot_remain_unchecked` and `test_cleaned_record_with_an_untold_plan_remains_unchecked`.

## Minor findings

1. A described plan in the record of another plan is still a conflict with an absolute source or a linked copy (review of the fix): `project-level/plan_state.py`, `of_another_plan`.
2. The message of `cd07558c` says more than the code does (review of the return step): a record with a linked copy can also stay unchecked over its plan; the entry itself claims no such limit. The reviewer advises against rewriting history.

## Findings outside the task's scope

none

## Course of the cycle

- **Task and sources:** repair project closing after its first use; an independent task, compared with the merged changes of #182–#186.
- **Process pin:** the-way itself at `d4770acb`; not moved.
- **Spec:** none, no open design choice.
- **Route:** one author without a plan, on the class of the orchestrator.
- **Plan:** none
- **Choices:** 4 choices of the orchestrator, in the questions table of the record.
- **Blocking findings left:** none
- **Record:** written and checked after this description.
