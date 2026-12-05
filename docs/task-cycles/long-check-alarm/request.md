**State: ready** — one item below, about two small gaps the reviews left, waits for your answer.

## What you will see

A request to merge will now tell you when a check run before the merge takes long. Long means over 15 minutes, or stopped after 30. This covers the full run of the product's tests, whether on the cycle's own computer or on the server that tests each request, and a check command that an agent or the leading agent of a cycle ran itself. A run slowed by other runs beside it counts too. Time a check spent waiting in the server's queue does not count.

For each long check you get one entry with its longest run, how many other full test runs went beside it, and a proposal of a task to speed it up, which says which check is long and whether it can be split to run in parallel. The proposal waits only for the answer whether to make that task. Where your backlog already holds an open task that speeds the check up, you get no proposal: one line at the end, in the part about merging, points to that task and asks nothing. A command stopped after 30 minutes appears once, as a check that did not run, with the same proposal or the same line.

The product's own testing rules get no new rule.

### Underneath

Instructions of the task cycle and of two of its agents' methods, one new decision, and one recorded fact about how GitHub reports the times of its checks. No script changed.

## For you to decide

### Needed from you

none

### Fix or let through

1. Two small gaps in the new alarm stay open. First: when a check on the testing server has started but has no result after 30 minutes, the request says in one place that the server did not answer, and in another how long that check had been running. You would read two accounts of the same run, and the first is not accurate, exactly in a case this task is about. Second: a long command that the leading agent of a cycle runs and times itself has no stated place for its time in the log of the cycle. If the cycle is continued in a later session, that run may be missed and the request would stay silent about it. This needs both a long command of that agent and a break between sessions, so it should be rare. Fixing both in this request costs one more round of the agents with its review and another wait for the testing server, about half an hour in all, and undoing it costs nothing. Making a task of them costs a whole later cycle, more than the fix here, and leaves both gaps until then; undoing it, nothing. Letting them through costs nothing now; the contradiction shows the first time a server check hangs, and undoing it means a later task. I recommend fixing them in this request, since each is a change of one sentence and the first one shows up just when the alarm matters. The weak point: half an hour of agents' work goes into two cases that may not occur for a long time. Fix them in this request, make a task of them, or let them through? (Minor findings, 2 and 3)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. Where the alarm stands. A proposal of a new task stands among the things you are asked to fix or let through, with only the question whether to make the task. A pointer to a task that is already open stands in the part about merging and asks nothing. Keeping the pointer among your decisions was not chosen, since that section could then never say that nothing waits for you while the task stays open. The proposal never offers to speed the check up inside the same request, since that is a change of its own.

3. How an open speed-up task is recognized. The cycle judges it from the task's name in your backlog and, where the name leaves it open, from its description. Where it cannot tell, it proposes a new task and names the line it was unsure about. A fixed phrase in the task's name was not chosen, since a task written in your own words would be missed and proposed again at every request.

4. What counts as one check. The product's whole test run is one entry, whether it ran on the cycle's computer or on the server on any system, with the longest run of each listed in that entry. Other server checks and agents' commands are entries of their own. A server check that started late and had run under 15 minutes when the cycle stopped waiting is shown only as a check that did not run, with no proposal.

5. For a long check other than the full test run on the cycle's own computer, the request says that other test runs going beside it were not counted. So for a long command an agent ran by itself, you cannot tell from the request whether other runs slowed it. Counting them would have meant changing the script that records the times of the full test runs, which starts a new series of those times in the audit of the process, or writing into those times runs that are no full test run. (Minor findings, 1)

6. How the times reach the request. An agent puts a long command into its report only when it has one, so a command it leaves out shows nowhere. Whether a check can run in parallel is answered yes, no or not known from what the agents saw; the leading agent does not study the check's code for it. A requirement that every report always carry such a section was not chosen, since it would be empty almost every time.

7. A new decision of the process: a run of the tests, a server check that started, or a check command of the cycle that lasts over 15 minutes, or is stopped after 30, is shown to you with a proposal of a speed-up task that says which check is long and whether it can run in parallel, or with one line pointing to an open task that already speeds it up; the testing rules of a product get no rule of it. It also says where the proposal and the line stand and how an open task is recognized. The cycle added those two parts and examples of what complies and what breaks it, which agents will compare later changes with. (Foundation entries, 1)

8. A new recorded fact: GitHub gives for each of its checks its state and the times it began and completed. The new decision relies on it. (Foundation entries, 2)

## Cost

About 53 minutes of working time of the leading agent and its agents, of which about 19 minutes waiting for tools. The one author and the leading agent ran on Claude Sonnet 5.5 (35.5 million tokens), the reviews on Claude Opus 5.5 (12.6 million tokens), together 48.1 million tokens, 46.6 million of them read from cache, measured up to the writing of this description. One review round with a fix, of five small findings of the review of the whole change; the review of the final comparison step passed with no fix. The table of stages stands in the record of the cycle, linked under Course of the cycle.

## How to merge

Merge with a merge commit, keeping the commits: the link to the record of the cycle survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowa** — jedna pozycja niżej, o dwóch drobnych lukach zostawionych po przeglądach, czeka na Twoją odpowiedź.

## Co zobaczysz

Prośba o scalenie powie Ci teraz, gdy sprawdzenie przed scaleniem trwa długo. Długo, czyli ponad 15 minut albo przerwane po 30. Dotyczy to pełnego przebiegu testów produktu, na komputerze cyklu albo na serwerze, który testuje każdą prośbę, oraz polecenia sprawdzającego, które uruchomił sam agent albo agent prowadzący cykl. Przebieg spowolniony przez inne przebiegi obok też się liczy. Czas spędzony w kolejce serwera się nie liczy.

Dla każdego długiego sprawdzenia dostajesz jedną pozycję: najdłuższy przebieg, ile innych pełnych przebiegów testów szło obok, i propozycję zadania na przyspieszenie, która mówi, które sprawdzenie jest długie i czy da się je zrównoleglić. Propozycja czeka tylko na odpowiedź, czy założyć to zadanie. Gdy na Twojej liście zadań stoi już otwarte zadanie przyspieszające to sprawdzenie, nie dostajesz propozycji: jedna linia na końcu, w części o scalaniu, wskazuje to zadanie i o nic nie pyta. Polecenie przerwane po 30 minutach pojawia się raz, jako niewykonane sprawdzenie, z tą samą propozycją albo tą samą linią.

Wytyczne testowania produktu nie dostają nowej reguły.

### Pod spodem

Instrukcje cyklu zadania i metod dwóch jego agentów, jedna nowa decyzja i jeden zapisany fakt o tym, jak GitHub podaje czasy swoich sprawdzeń. Żaden skrypt się nie zmienił.

## Do rozstrzygnięcia

### Potrzebne od Ciebie

none

### Poprawić albo przepuścić

1. W nowym alarmie zostają dwie drobne luki. Pierwsza: gdy sprawdzenie na serwerze testującym wystartowało, a po 30 minutach nie ma wyniku, prośba mówi w jednym miejscu, że serwer nie odpowiedział, a w innym, jak długo to sprawdzenie trwało. Czytasz dwie wersje tego samego przebiegu i pierwsza jest nieprawdziwa, akurat w przypadku, o który chodzi w tym zadaniu. Druga: długie polecenie, które agent prowadzący cykl sam uruchamia i mierzy, nie ma wskazanego miejsca na swój czas w dzienniku cyklu. Jeśli cykl dokończy późniejsza sesja, może ten przebieg przeoczyć i prośba o nim zamilczy. Wymaga to naraz długiego polecenia tego agenta i przerwy między sesjami, więc powinno być rzadkie. Poprawienie obu w tej prośbie kosztuje jeszcze jedną rundę agentów z przeglądem i kolejne czekanie na serwer testujący, razem około pół godziny, a cofnięcie nic nie kosztuje. Założenie z nich zadania kosztuje cały późniejszy cykl, więcej niż poprawka tutaj, i zostawia obie luki do tego czasu; cofnięcie nic nie kosztuje. Przepuszczenie nie kosztuje teraz nic; sprzeczność wyjdzie przy pierwszym zawieszonym sprawdzeniu na serwerze, a cofnięcie to późniejsze zadanie. Rekomenduję poprawić w tej prośbie, bo każda to zmiana jednego zdania, a pierwsza wychodzi akurat wtedy, gdy alarm ma znaczenie. Słaby punkt: pół godziny pracy agentów idzie na dwa przypadki, które mogą długo nie wystąpić. Poprawić w tej prośbie, założyć z tego zadanie czy przepuścić? (Minor findings, 2 i 3)

### Akceptujesz przez scalenie

Scalenie akceptuje te pozycje; jeśli któraś Ci nie pasuje, napisz która.

2. Gdzie stoi alarm. Propozycja nowego zadania stoi wśród rzeczy do poprawienia albo przepuszczenia, z samym pytaniem, czy założyć zadanie. Wskazanie zadania już otwartego stoi w części o scalaniu i o nic nie pyta. Nie wybrałem trzymania wskazania wśród Twoich decyzji, bo ta sekcja nie mogłaby wtedy powiedzieć, że nic na Ciebie nie czeka, dopóki zadanie jest otwarte. Propozycja nigdy nie oferuje przyspieszenia sprawdzenia w tej samej prośbie, bo to osobna zmiana.

3. Jak cykl poznaje otwarte zadanie przyspieszające. Ocenia po nazwie zadania na Twojej liście, a gdy nazwa nie rozstrzyga, po jego opisie. Gdy nie umie ocenić, proponuje nowe zadanie i wskazuje linię, co do której miał wątpliwość. Nie wybrałem stałej frazy w nazwie zadania, bo zadanie napisane Twoimi słowami zostałoby przeoczone i proponowane na nowo przy każdej prośbie.

4. Co liczy się jako jedno sprawdzenie. Pełny przebieg testów produktu to jedna pozycja, niezależnie od tego, czy szedł na komputerze cyklu, czy na serwerze i na którym systemie, z najdłuższym przebiegiem każdego z nich. Pozostałe sprawdzenia na serwerze i polecenia agentów są osobnymi pozycjami. Sprawdzenie na serwerze, które wystartowało późno i w chwili, gdy cykl przestał czekać, trwało mniej niż 15 minut, jest pokazane tylko jako niewykonane, bez propozycji.

5. Dla długiego sprawdzenia innego niż pełny przebieg testów na komputerze cyklu prośba mówi, że przebiegów idących obok nie policzono. Przy długim poleceniu, które agent uruchomił sam, nie dowiesz się więc z prośby, czy spowolniły je inne przebiegi. Liczenie ich wymagałoby zmiany skryptu, który zapisuje czasy pełnych przebiegów testów, co zaczyna nową serię tych czasów w audycie procesu, albo dopisywania do tych czasów przebiegów, które nie są pełnym przebiegiem testów.

6. Skąd biorą się czasy. Agent wpisuje długie polecenie do raportu tylko wtedy, gdy takie ma, więc pominięte polecenie nie pokaże się nigdzie. Na pytanie, czy sprawdzenie da się zrównoleglić, pada tak, nie albo nie wiadomo, na podstawie tego, co widzieli agenci; agent prowadzący nie bada w tym celu kodu sprawdzenia. Nie wybrałem obowiązkowej sekcji w każdym raporcie, bo byłaby prawie zawsze pusta.

7. Nowa decyzja procesu: przebieg testów, sprawdzenie na serwerze, które wystartowało, albo polecenie sprawdzające w cyklu, które trwa ponad 15 minut albo zostaje przerwane po 30, jest Ci pokazane z propozycją zadania na przyspieszenie, która mówi, które sprawdzenie jest długie i czy da się je zrównoleglić, albo z jedną linią wskazującą otwarte zadanie, które je już przyspiesza; wytyczne testowania produktu nie dostają o tym reguły. Mówi też, gdzie stoją propozycja i linia i jak rozpoznaje się otwarte zadanie. Te dwie części dopisał cykl, razem z przykładami tego, co ją spełnia i co ją łamie, z którymi agenci będą porównywać późniejsze zmiany. (Foundation entries, 1)

8. Nowy zapisany fakt: GitHub podaje dla każdego swojego sprawdzenia jego stan oraz czas rozpoczęcia i zakończenia. Nowa decyzja na nim stoi. (Foundation entries, 2)

## Koszt

Około 53 minut pracy agenta prowadzącego i jego agentów, z czego około 19 minut czekania na narzędzia. Jeden autor i agent prowadzący pracowali na Claude Sonnet 5.5 (35,5 mln tokenów), przeglądy na Claude Opus 5.5 (12,6 mln tokenów), razem 48,1 mln tokenów, z czego 46,6 mln odczytanych z pamięci podręcznej, mierzone do chwili pisania tego opisu. Jedna runda przeglądu z poprawką, pięciu drobnych uwag z przeglądu całej zmiany; przegląd końcowego porównania przeszedł bez poprawki. Tabela etapów leży w zapisie cyklu, do którego link stoi w części Course of the cycle.

## Jak scalić

Scal commitem scalającym, zachowując commity: tylko wtedy przetrwa link do zapisu cyklu.

</details>

## Technical changes

1. The rule itself: commit `059eda36` adds decision WAY-421 to the decision log (section "The request and the human").
2. The cycle's instructions: commit `30811e6d` adds the file `task-cycle/skill/long_checks.md` (how the long checks become items of the description), the section "Long checks" and the reading of each server check's status, start and end in `task-cycle/skill/SKILL.md`, a new item kind in `task-cycle/skill/request_template.md`, the matching lines of `task-cycle/record_template.md` and `task-cycle/skill/correction.md`, and the line of an agent's report in `task-cycle/change/SKILL.md` and `task-cycle/review/SKILL.md`.
3. The fix of the five small findings of the review of the whole change: commit `704a25f8` moves the pointer to an open task into *How to merge*, makes the product's gate one check across the cycle's computer and the server checks that run the same command, adds the started check to step 12's list of runs with no result and extends the examples of WAY-421.
4. The final comparison: commit `4b2325c2` writes into WAY-421 how the cycle knows an open task, adds the environment fact `github-check-run-times`, and makes the cycle count the leading agent's own timed check commands too.
5. `task-cycle/gate_times.py` and every other script and test are unchanged.

## Checks

1. Final gate: the CI run on this request's last head, which is the final gate; the cycle ran no full gate on its own system. Its result will be written here when the run ends.
2. Failing before the change: none. The base `a1037baf` is a merge commit with the tree of its second parent (`0b6fb7739a9f257534ef03482447bccc21994685` both), so no gate ran on the base; the list was taken from the *Checks* of the merged request https://github.com/mariusznazar/the-way/pull/163 (CI run https://github.com/mariusznazar/the-way/actions/runs/47079664793 on `97e0170c`, `tests` and `tests-windows` passed).
3. Focused checks of the author, the fix and the final comparison, last on `4b2325c2`: `python -B elements/common/foundation_check.py` exit 0 (0 errors); `python -B instruction-files/check_instructions.py` exit 0 (0 errors, 0 warnings); `python -B task-cycle/tracked_private_paths_check.py tracked-file-private-paths` exit 0 (349 files, 0 listed); `python -B gate/run_tests.py task-cycle` exit 0 (620 tests, 2 skipped); on earlier heads `project-level` exit 0 (302), `agent-instructions` exit 0 (53), `product-guidelines` exit 0 (14) and single test files of `elements/common`, `installation` and `gate` exit 0; the final comparison also ran `project-level/test_blocked_request_line.py` with `elements/common/test_decision_index.py`, exit 0 (35). The whole gate and the `process-audit` tests did not run on the cycle's system; CI runs them. One mistyped call of the private-path check without its argument ended with exit 2 and was run again with it.
4. The reviews' own runs: the review of the whole change `PASS 30811e6d` (foundation check, instruction-file check, change file sizes, tests of `task-cycle` 620 and `agent-instructions` 53, all exit 0; the size test on base and head not run, since the range changes no script); the review of the fix `PASS 704a25f8` (foundation check, instruction-file check, the 74 tests of the request check, `git diff --check`, all exit 0); the review of the final comparison `PASS 4b2325c2` (foundation check, private-path check, tests of `task-cycle` 620 and `elements/common` 317, all exit 0; the new fact's passages found on the live page and the archived copy). One mistyped call of the test runner with two directories ran no test; the directories were then run one by one.
5. Own-work check (WAY-164): the requirement the author judged most likely unmet, that a server check's time is read from its start to its end by a command that works. The command of step 12, taken from the text, ran on the heads `97e0170c` and `2230b956` with exit 0 and gave both times on every row (`tests-windows` 12.9 and 12.8 minutes). Not shown: a queued or running row, since none was there to read; what GitHub puts as the start of a queued run stays unchecked, and the instruction reads the start only by the status.
6. Walk through the running product (WAY-406): the change alters no behaviour a user sees in a running product, since it is instruction text, one decision and one fact, so no walk and no case marked unchecked stand for it. No agent was run on the new instructions.
7. The final comparison step ran and committed, and its review passed. No merge with the target branch was needed: `origin/foundations` stayed at the base.
8. Failed once and passed again: none.
9. The foundation check on the finished change without `--skip-test-citations`: `python -B elements/common/foundation_check.py` exit 0, 0 errors, no `listed:` line.
10. The form check of this description and the check of private paths on it: both exit 0 on each published version of the file.
11. The remarks check and the check of the form of the rounds on the original record: both exit 0. The runs of the four checks on the copy of the record will be written here when the copy is committed.
12. The count of merges since the last review of the foundation: `python -B task-cycle/review_reminder.py origin/foundations`: exit 0, `merges: 37`, `threshold: 60`, `reminder: no`.
13. Working copies left: none. Directories of earlier tasks kept: none.

## Foundation entries

1. WAY-421, new, `the cycle's` (it carries row 1 of the task's settlements; the cycle added the paragraphs on where the proposal and the line stand and on how an open task is recognized, and a pair of examples). Meaning: where a gate run, a started CI check or a check command of the cycle lasts over 15 minutes, slowed ones included, or is stopped after 30, the request shows it with a proposal of a speed-up task that says which check is long and whether it can run in parallel, or with one line pointing to an open task that already speeds it up, and the testing guidelines hold no rule of it; the proposal stands under *Fix or let through*, the line in *How to merge*, and a check shown as not run carries either in its own item; an open backlog line counts as such a task where it sets out to shorten that check's time, judged from its name and where needed its linked description, with no fixed mark, and in doubt the request proposes the task and names the line. The pair:
   - complies: a request whose CI run holds a check that ran 22 minutes after it started proposes, under *Fix or let through*, a task that names the check and says whether it can run in parallel; a run of the gate of 19 minutes beside two other runs of it is shown all the same, with the two runs given; a check that waited 25 minutes in a queue and then ran 5 raises nothing; a measurement an agent stopped after 30 minutes stands once, as a check that did not run, with the proposal; where an open task of the backlog already shortens the check, one line in *How to merge* points to it, asks nothing and no task is proposed; where the backlog cannot be read, the request proposes the task and says that the backlog was not checked; a line that sets out to run a measurement on several cores, written in the human's own words, is taken for the open task that speeds that measurement up; where the cycle cannot tell whether a line covers a check, the request proposes the task and names the line;
   - violates: a request says nothing of a check of 20 minutes because other runs slowed it; the time a check spent in a queue counts toward its 15 minutes; the request proposes a new task while an open one speeds the check up; the line that points to an open task stands under *Fix or let through* with a question; a stopped command stands both as a check that did not run and as an item of its own; the template of the testing guidelines gets a field for how long a check may last before a merge; a line counts as the open task only where its name holds a fixed phrase; the request points to a task that makes the check longer in place of proposing one.
2. Environment fact `github-check-run-times`, new, `the cycle's`: on GitHub, a check run holds its current status and the times it began and completed.
3. No invariant, glossary term or part of the map changed, and no invariant test or surface changed.

## Minor findings

1. The count of other gate runs is given only for local gate runs (review of the whole change; kept by the fix as a matter for this request, shown above as item 5). The reviewer's words: "*To do* 3 lists, for each long check, "ile innych przebiegów bramki szło obok" (how many other gate runs went alongside it). The change gives that count for local gate runs alone. A CI check or an agent's check command gets "not counted". […] For an agent's command — the motivating case of the task, a measurement an agent runs for 23 minutes on one core — the human cannot tell whether other gates slowed it. It is Minor and not a missed requirement". Place: `task-cycle/skill/long_checks.md`.
2. A started server check with no result is still called unanswered (review of the fix). The reviewer's words: "`task-cycle/skill/SKILL.md:774-775` — "CI did not answer" also covers a check that started and has not ended (within the task). This was left from finding 1. For such a check, *Checks* says that CI did not answer, while item 4 says how long the check had run. The human reads two accounts of one check, and the first is not accurate: CI answered, and the check was still running. The cycle's actions stay correct. Rewording it to "CI gave no result in 30 minutes" would fix it. It blocks nothing."
3. The record holds no time for a check command the orchestrator runs and times itself (review of the final comparison). The reviewer's words: "the step makes the orchestrator's own check commands a source of "Long checks" […] But the rule of what a row of *Verification* holds still gives a time only to "a check that its report gives as longer than 15 minutes, or as stopped after 30". No sentence tells the orchestrator to write its own timed command's time into its row; "noting its start and end" does not say where. […] a later session writing the description finds nothing long and WAY-421's alarm stays silent for it." Place: `task-cycle/record_template.md:186-187` against `task-cycle/record_template.md:202-204` and `task-cycle/skill/SKILL.md:697-699`.
4. The new GitHub fact names fields its quoted passages do not hold (review of the final comparison). The reviewer's words: "The sentence names `status`, `started_at` and `completed_at`; the four passages quote only the descriptions […] Were GitHub to rename `started_at`, every quoted passage would still be found word for word, so a reader comparing the passages with the source […] would not see the sentence fall. […] a departure of form whose content agrees with the source". Place: `foundations/environment_facts.md:343-345`.

## Findings outside the task's scope

none

## Course of the cycle

- **Task and sources:** an independent task, "the way: cykl zadania alarmuje o długim sprawdzeniu przed scaleniem i proponuje zadanie na jego przyspieszenie", accepted and readied on 2026-12-05; its sources are decisions WAY-255, WAY-160 and WAY-350 and the-way at `a1037baf`.
- **Process pin:** the-way itself at `a1037baf`; the task moves no pin.
- **Spec:** none: the task's answered questions and its row of settlements leave no open design choice; the two questions it carried to the cycle are choices of how to make what it settles.
- **Route:** one author without a plan, class `same` (Claude Sonnet 5.5), since one set of interlocking rules runs across the instructions of several stages and a new decision under the length limits.
- **Plan:** none.
- **Choices:** 3 other choices of the cycle, in the questions table of the record.
- **Blocking findings left:** none.
- **Record:** the link will be added when the record is committed.
