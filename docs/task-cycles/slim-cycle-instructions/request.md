**State: ready** — nothing in this request waits for your answer; merging accepts the items listed below.

## What you will see

The instructions of the task cycle are shorter: 276,289 bytes of text in place of 289,969, so 13,680 bytes less (4.7 %). The agent that leads a cycle has less to read and fewer steps to do.

- The cycle no longer draws up a list of the tests that failed before the change. When the final run of the tests is red, it runs only the failed checks on the last commit of the target branch that the task branch already holds, to tell its own fault from an older one. A check that fails there too is not fixed, and the request names it.
- The check of how the review rounds are written down is gone.
- A script now adds to the cycle's record the remarks that agents give about the process. Nobody copies them by hand. The cycle no longer has a way to report a remark the script took wrongly.
- A request says nothing about a review of the foundation while an open task for that review stands in the backlog.
- Five rules that stood in several places now stand in one each.
- One change of behaviour comes from merging the descriptions of a stopped cycle: the sentence that marks a blocked request in the record is now written at every stop, also after a part of the work failed twice. Before, the state of a plan could not see that block.

### Underneath

One script gained a mode that writes the missing remarks, one script and its tests are removed, and six decisions of the foundation are changed or withdrawn.

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

1. Besides the marking sentence, having one procedure for every stop changes three smaller things, which the old descriptions left unsaid for some stops: a stop after a part failed twice and a stop after a review finding now set the record's state to blocked, keep the working directory and end with the same closing check; and a review finding that remains in a correction returns the open request to a draft. Keeping the old silences was the other way; it would have left separate descriptions of one thing.
2. Where the two descriptions of a stop gave a different order, the cycle now sets the record's state before it takes its measurements. The measurements do not read the state, so the order changes no number. (Technical changes, 3)
3. Three entries of the foundation that you did not see at the task document were changed. The rule about the wording of a blocked request now names the one file that holds it. The map of parts no longer says that the task cycle depends on the audit of the process. Two lines in the list of withdrawn decisions now name the files where their rules stand. (Foundation entries)
4. The test that holds the wording of a blocked request reads one file in place of two, since the wording now stands in one. (Foundation entries)

## Cost

About 1 hour 7 minutes of working time, one round of review findings with its fix, and 22.5 million tokens, of which 21.0 million came from the cache and 155 thousand were written by the models: 17.4 million on Opus and 5.1 million on Sonnet. The figures were read before this request opened. The table of stages is in the record linked under *Course of the cycle*.

## How to merge

Merge with a merge commit, which keeps the commits; the link to the record of the cycle survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — nic w tej prośbie nie czeka na Twoją odpowiedź; scalenie przyjmuje pozycje wymienione niżej.

## Co zobaczysz

Instrukcje cyklu zadania są krótsze: 276 289 bajtów tekstu zamiast 289 969, czyli o 13 680 bajtów mniej (4,7 %). Agent prowadzący cykl ma mniej do czytania i mniej kroków do wykonania.

- Cykl nie układa już listy testów, które padały przed zmianą. Gdy końcowy przebieg testów jest czerwony, uruchamia same padające sprawdzenia na ostatnim commicie gałęzi docelowej, który gałąź zadania już zawiera, żeby odróżnić swój błąd od zastanego. Sprawdzenia, które pada także tam, nie naprawia, a prośba je wymienia.
- Znika sprawdzenie formy zapisu rund przeglądu.
- Uwagi agentów o procesie dopisuje teraz do zapisu cyklu skrypt. Nikt ich nie przepisuje ręcznie. Cykl nie ma już drogi, żeby zgłosić uwagę, którą skrypt wziął błędnie.
- Prośba nic nie mówi o przeglądzie fundamentu, gdy w backlogu stoi otwarte zadanie tego przeglądu.
- Pięć reguł opisanych w kilku miejscach stoi teraz w jednym.
- Z połączenia opisów zatrzymanego cyklu wynika jedna zmiana zachowania: zdanie oznaczające w zapisie zablokowaną prośbę wpisuje się teraz przy każdym zatrzymaniu, także gdy część pracy nie udała się dwa razy. Wcześniej stan planu nie widział takiej blokady.

### Pod spodem

Jeden skrypt dostał tryb, który dopisuje brakujące uwagi, jeden skrypt z testami zniknął, a sześć decyzji fundamentu zmieniono lub wycofano.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Do poprawienia albo przepuszczenia

none

### Przyjmujesz scalając

Scalenie przyjmuje te pozycje; jeśli któraś Ci nie pasuje, napisz która.

1. Poza zdaniem o blokadzie jedna procedura dla wszystkich zatrzymań zmienia trzy drobniejsze rzeczy, o których stare opisy przy części zatrzymań milczały: zatrzymanie po dwóch nieudanych próbach i po uwadze z przeglądu ustawia teraz w zapisie stan „zablokowany", zostawia katalog roboczy i kończy się tym samym sprawdzeniem na koniec; a uwaga, która zostaje w poprawce, wraca otwartą prośbę do wersji roboczej. Drugą drogą było zachowanie dawnych przemilczeń; zostałyby wtedy osobne opisy jednej rzeczy.
2. Tam, gdzie dwa opisy zatrzymania podawały inną kolejność, cykl najpierw ustawia stan w zapisie, a potem robi pomiary. Pomiary nie czytają stanu, więc kolejność nie zmienia żadnej liczby. (Technical changes, 3)
3. Zmieniły się trzy wpisy fundamentu, których nie widziałeś w dokumencie zadania. Reguła o zdaniu zablokowanej prośby wskazuje teraz jeden plik, który je zawiera. Mapa części nie mówi już, że cykl zadania zależy od audytu procesu. Dwie linie na liście wycofanych decyzji wskazują pliki, w których stoją teraz ich reguły. (Foundation entries)
4. Test pilnujący zdania zablokowanej prośby czyta jeden plik zamiast dwóch, bo zdanie stoi teraz w jednym. (Foundation entries)

## Koszt

Około 1 godziny 7 minut pracy, jedna runda uwag z przeglądu z poprawką i 22,5 mln tokenów, z czego 21,0 mln z pamięci podręcznej, a 155 tys. napisały modele: 17,4 mln na Opusie i 5,1 mln na Sonnecie. Liczby odczytano przed otwarciem tej prośby. Tabela etapów jest w zapisie cyklu, do którego link stoi w *Course of the cycle*.

## Jak scalić

Scal commitem scalającym, który zachowuje commity; tylko wtedy przetrwa link do zapisu cyklu.

</details>

## Technical changes

1. **The changed steps of the cycle** (`faa7bb9b`). No list of failing checks and no run of the gate on the base; after a red gate the failed checks run on `git merge-base HEAD origin/<target branch>`. `task-cycle/record_form_check.py` and its tests are removed. `task-cycle/remarks_check.py --apply` appends the missing remarks, each with `reports/<file>.md` and no stage name, and changes no other line. A request has no reminder of the foundation review while an open line of it stands. Kind 10 of the items of a description is removed and its number stays unused.
2. **Five rules in one place each.** No result from CI in 30 minutes: step 12 of the skill. A stop in a blocked request: the new `task-cycle/skill/blocked_stop.md`, which replaces `blocked_finding.md`. A discarded attempt: the record template. The cause of a correction: `correction.md`. A check that fails and then passes: step 10. The author compared each pair sentence by sentence; the report with every difference and where it stands is in the record. One sentence that the merging had dropped was put back in `1c8a770d`.
3. **Contradictions found while merging.** (a) The stop after a remaining finding ran the measuring scripts and then wrote the record, while the reserved choice set the status first; no decision gives an order, and the status now comes first. (b) The stop after a slice failed twice did not ask for the wording of a blocked request, which the other three stops asked for; the task settles it for every stop. The descriptions of CI with no result held an omission and no contradiction: `correction.md` did not name the slice failed twice among the requests not waited for, which WAY-160 settles.
4. **The fix after the review** (`6814a8fb`). The script took an item for held when its words stood in the opening line of the remarks, so a second run could change the record; it now leaves that line out of the search. `README.md`, `foundation-review/SKILL.md` and the docstring of `task-cycle/review_reminder.py` now say that an open review line keeps the reminder out of a request.

## Checks

1. The final gate is the CI run on the request's last head; its result is added here when the run ends.
2. Failing before the change: none. The list comes from the final gate of the merged request #181, since the files of the base equal those of that request's head; the cycle followed the instructions as they stood at its start.
3. Focused runs of the author, all exit 0: `python -B gate/run_tests.py` for `task-cycle`, `project-level`, `process-audit`, `elements/common`, `agent-instructions`, `elements/part-map`, `product-guidelines` and `instruction-files`; `ruff format --check` and `ruff check` (0.17.1); `python -B elements/common/foundation_check.py`, 0 errors. The longest took under 14 minutes. The reviewer did not run `ruff`.
4. Own-work check: the author laid the old descriptions beside the merged ones sentence by sentence and found one loss, which it repaired; after the fix, a random trial of 4,000 records found none that a second run changed.
5. The audit reads earlier records as before: the author ran its reading over the 150 cycle records of this repository before and after the change, with the same result byte for byte, and both versions of the remarks script gave the same listing. Records of products were not read.
6. Checks on the description and the record: they are added here with the link to the record.

## Foundation entries

- `WAY-160` (row 1): after a red gate the cycle runs only the failed checks on the last target-branch commit its branch holds, and it keeps no list of checks failing before the change.
- `WAY-294` (rows 2 and 4): a script adds to the record every remark it finds in the reports and the record lacks, changes no other line, and the cycle reports no mistake of the script.
- `WAY-260` (row 3): each remark stands in the record word for word with the path of its report, without the name of a stage.
- `WAY-295` (row 4): withdrawn; its row in the list of withdrawn identifiers points to `WAY-294`.
- `WAY-287` (row 5): a request no longer lists what the remarks script or the script of the rounds listed wrongly.
- `WAY-300` (row 6): a request says nothing of a foundation review while an open task for it stands in the backlog.
- Row 7 of the task's settlements goes to the skill files: `task-cycle/skill/blocked_stop.md`, step 4.
- Invariant `blocked-request-wording` (the cycle's): the wording that marks a blocked request stands in `task-cycle/skill/blocked_stop.md` alone.
- Part map, `task-cycle` (the cycle's): the part no longer depends on `process-audit`, whose only import there was the removed script.
- Withdrawn rows of `WAY-163` and `WAY-358` (the cycle's): they name the files where the two rules stand now.
- Changed invariant test: `project-level/test_blocked_request_line.py`, of `blocked-request-wording`, reads one file in place of two.

## Minor findings

none

## Findings outside the task's scope

- A very short remark can still be missed by the remarks script where its words stand inside another remark. The reviewer's words: "An item whose words stand inside another remark still counts as held, such as `no` in "cannot" of a remark of the orchestrator, so a very short item can be missed there. The rule is older than this task and lies outside the fix diff. It gives the same result in each run, and the author names it among the choices of the fix report. It goes beyond the task." Place: `task-cycle/remarks_check.py`, `missing_items`.

## Course of the cycle

- **Task and sources:** shorten the instructions of the task cycle (an independent task, ready for the cycle on 2026-12-22); the source is the frozen task document in the record.
- **Process pin:** the-way itself, at `49639a42`.
- **Spec:** none; each settlement of the task carries its meaning and its place.
- **Route:** one author without a plan, on the strongest class (Opus), since merging the descriptions without losing a difference needs design. One review of the whole change failed with one blocking finding and one Minor; one fix, whose review passed. The return step changed nothing.
- **Plan:** none.
- **Choices:** the choices of the author and of the orchestrator stand in the reports and the questions table of the record.
- **Blocking findings left:** none.
- **Record:** added with the commit that holds it.
