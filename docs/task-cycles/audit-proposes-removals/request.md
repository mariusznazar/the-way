**State: ready** — the change passed its reviews, and three items under "Fix or let through" wait for your answer.

## What you will see

The weekly audit of the process gets a fifth matter. It names at most three activities of the task cycle that you could remove. An activity is one thing the process makes agents do in a cycle, with its description and its script where it has one.

The audit proposes an activity only if it was run at least 30 times and its last 30 runs found nothing or mostly raised false alarms. The activity must leave its own result in the cycle record. The error it guards against must also show somewhere else if it comes back. Each proposal says how often the activity ran, what came of it, how large its description is, what error it guards against and what that error would cost. It ends with a yes or no question. "None" is a full result. One closing sentence names what the audit cannot judge.

The audit keeps your answer. After "no" it proposes the activity again only when something changed. After "yes" later audits check that the activity is gone and whether the error came back.

The audit also stops reading the whole count. It reads for each matter only the sections that matter needs, and it shows only the series of versions that got a new cycle.

### Underneath

The change is text: the instruction of the audit, two new decisions and two edited ones. No code of the counting command changes.

## For you to decide

### Needed from you

none

### Fix or let through

1. Nobody has run the new fifth matter yet. You would find a gap in it at your next audit, for example a proposal with numbers that are hard to check. A trial now costs an agent session and a round of review; undoing it, nothing. A task for the trial costs a later session; undoing it, nothing. Merging now costs nothing today, and the next audit is the first trial; undoing a bad instruction takes one more change. I recommend letting it through, since the audit removes nothing without your yes. The weak point: a wrong count of runs can look right to you and lead to a wrong yes. Try it in this request, make a task of it, or let it through?
   The steps of a check by hand, whose result you write as a remark:
   1. Open a session on a copy of this branch and type `/the-way-audit-process`.
   2. Answer the four earlier matters until the audit reaches the removals.
   3. You should see at most three activities or "none", each with its number of runs and the cycles it read, a yes or no question, and one closing sentence on what it cannot judge.

   (Checks, 3)
2. The audit can miss a before and after comparison of a fix. This happens when the comparison first appears after the audit at which the fix was new. You would not see that figure at any audit, although the count holds it. It happened three times between two earlier counts and not at all between the last two. Changing it in this request costs a round of correction and review, and departs from what the task asked. A task costs a later cycle. Letting it through keeps the gap; each of these costs nothing to undo. I recommend making a task, since the task you approved asked for this limit and the change of it deserves its own decision. The weak point: the case is rare and the problem that returned is still shown. Fix it in this request, make a task of it, or let it through? (Findings outside the task's scope, 1)
3. One run of the tests of the audit took 15 minutes 10 seconds, over the limit of 15 minutes. Other test runs beside it were not counted. A later agent that runs these tests waits as long. No open task speeds them up. A task could be named "speed up the tests of the audit of the process". Whether they can run in parallel is not known, so the task would start by finding that out. A task costs a later cycle; undoing it, nothing. Letting it through keeps the wait, and undoing that means making the task later. I recommend making the task. The weak point: the run is only 10 seconds over the limit. Make a task of it? (Checks, 4)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

4. A cycle counts as new when the count of the earlier audit did not have it, not by its date. If an audit ends early, the next one may not show a series unless the note lists it as not reached.
5. An activity whose removal you accepted but which still exists is not proposed again. It also does not count as the other place where an error would show.
6. A run whose result the record does not give is not counted. Counting it as "found nothing" would turn unknown into zero.
7. A line that repeats in many records is quoted once with its cycles, not up to 30 times.
8. After a removal, whether the error came back is judged by the version of the process each cycle ran on, not by date.
9. One description inside the counting command said that the audit never opens cycle records. It is corrected, although the task left that command out. Its code is unchanged.
10. A new decision: at each run the audit proposes at most three activities for removal, only ones with their own recorded result and an error that would show elsewhere, and nothing new is recorded or counted for it. The cycle added a pair of examples to it (Foundation entries, 1).
11. A new decision: the audit session shows only the series that got a cycle since the earlier audit and names the others in one sentence. It is separate because the decision it belongs to was full. The cycle added a pair of examples to it (Foundation entries, 2).
12. An existing decision changed: it is now the count, not the session, that gives every series as a whole picture.
13. An example in an existing decision now says that the critic of the audit gets lines of cycle records as well as rows of the count.
14. Ten lines in the tests of the audit that quote the changed decision follow its new wording. What the tests check is unchanged.

## Cost

About 49 minutes of work, 12 of them outside waiting for tools. 15.4 million tokens, of which 14.6 million came from the cache: 9.3 million on Claude Opus 5.6 for the author and reviewers, 6.2 million on Claude Sonnet 5.6 for the orchestrator. One round of fixes, for two minor findings. The table of stages is added with the record.

## How to merge

Merge with a merge commit, which keeps the commits, so that the link to the record survives.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** - zmiana przeszła przeglądy, a trzy punkty pod „Poprawić czy przepuścić” czekają na Twoją odpowiedź.

## Co zobaczysz

Cotygodniowy audyt procesu dostaje piątą sprawę. Wskazuje najwyżej trzy czynności cyklu zadania, które można usunąć. Czynność to jedna rzecz, którą proces każe agentom zrobić w cyklu, razem z jej opisem i skryptem, jeśli go ma.

Audyt proponuje czynność tylko wtedy, gdy wykonano ją co najmniej 30 razy, a ostatnie 30 wykonań nic nie dało albo głównie dawało fałszywe alarmy. Czynność musi sama zostawiać wynik w zapisie cyklu. Błąd, przed którym chroni, po powrocie musi być też widać gdzie indziej. Każda propozycja mówi, ile razy czynność wykonano, co z tego wynikło, jak duży jest jej opis, przed jakim błędem chroni i ile ten błąd by kosztował. Kończy się pytaniem na „tak” albo „nie”. „Żadna” jest pełnym wynikiem. Jedno zdanie na końcu mówi, czego audyt nie umie ocenić.

Audyt pamięta Twoją odpowiedź. Po „nie” proponuje czynność ponownie tylko wtedy, gdy coś się zmieniło. Po „tak” kolejne audyty sprawdzają, czy czynność zniknęła i czy błąd wrócił.

Audyt przestaje też czytać całe liczenie. Do każdej sprawy czyta tylko potrzebne jej sekcje, a z serii wersji pokazuje tylko te, które dostały nowy cykl.

### Pod spodem

Zmiana to tekst: instrukcja audytu, dwie nowe decyzje i dwie poprawione. Kod polecenia liczącego się nie zmienia.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Poprawić czy przepuścić

1. Nikt jeszcze nie przeprowadził nowej, piątej sprawy. Lukę zobaczysz przy następnym audycie, na przykład propozycję z liczbami, które trudno sprawdzić. Próba teraz kosztuje sesję agenta i rundę przeglądu; cofnięcie nic. Zadanie na próbę kosztuje późniejszą sesję; cofnięcie nic. Scalenie bez próby dziś nic nie kosztuje, a pierwszą próbą będzie następny audyt; naprawa złej instrukcji to jeszcze jedna zmiana. Rekomenduję przepuścić, bo audyt niczego nie usuwa bez Twojego „tak”. Słaby punkt: źle policzone wykonania mogą wyglądać wiarygodnie i skończyć się błędnym „tak”. Spróbować w tej prośbie, zrobić z tego zadanie czy przepuścić?
   Kroki sprawdzenia ręcznego, którego wynik wpisujesz jako uwagę:
   1. Otwórz sesję na kopii tej gałęzi i wpisz `/the-way-audit-process`.
   2. Odpowiadaj na cztery wcześniejsze sprawy, aż audyt dojdzie do usunięć.
   3. Powinny się pojawić najwyżej trzy czynności albo „żadna”, każda z liczbą wykonań i przeczytanymi cyklami, pytanie na „tak” albo „nie” i jedno zdanie o tym, czego audyt nie umie ocenić.

   (Checks, 3)
2. Audyt może pominąć porównanie przed poprawką i po niej. Dzieje się tak, gdy porównanie pojawia się pierwszy raz dopiero po audycie, na którym poprawka była nowa. Tej liczby nie zobaczysz wtedy na żadnym audycie, choć liczenie ją ma. Zdarzyło się to trzy razy między dwoma wcześniejszymi liczeniami i ani razu między dwoma ostatnimi. Zmiana w tej prośbie kosztuje rundę poprawki i przeglądu i odchodzi od tego, o co prosiło zadanie. Zadanie kosztuje późniejszy cykl. Przepuszczenie zostawia lukę; cofnięcie każdej z tych dróg nic nie kosztuje. Rekomenduję zadanie, bo zatwierdzone zadanie prosiło o to ograniczenie, a jego zmiana zasługuje na osobną decyzję. Słaby punkt: przypadek jest rzadki, a powrót problemu nadal widać. Poprawić w tej prośbie, zrobić zadanie czy przepuścić? (Findings outside the task's scope, 1)
3. Jeden przebieg testów audytu trwał 15 minut 10 sekund, ponad próg 15 minut. Innych przebiegów testów obok niego nie liczono. Następny agent, który je uruchomi, poczeka tyle samo. Żadne otwarte zadanie ich nie przyspiesza. Zadanie mogłoby się nazywać „przyspiesz testy audytu procesu”. Nie wiadomo, czy mogą iść równolegle, więc zadanie zaczęłoby od sprawdzenia tego. Zadanie kosztuje późniejszy cykl; cofnięcie nic. Przepuszczenie zostawia czekanie, a cofnięcie to założenie zadania później. Rekomenduję zadanie. Słaby punkt: przebieg przekroczył próg tylko o 10 sekund. Zrobić z tego zadanie? (Checks, 4)

### Akceptujesz przez scalenie

Scalenie przyjmuje te punkty; jeśli któryś nie pasuje, napisz który.

4. Cykl jest nowy, gdy nie było go w liczeniu poprzedniego audytu, a nie według daty. Gdy audyt skończy się wcześniej, następny może nie pokazać serii, chyba że notatka wymienia ją jako nieomówioną.
5. Czynność, której usunięcie przyjąłeś, a która jeszcze istnieje, nie jest proponowana ponownie. Nie liczy się też jako drugie miejsce, w którym błąd byłoby widać.
6. Wykonanie, którego wyniku zapis nie podaje, nie jest liczone. Liczenie go jako „nic nie dało” zamieniłoby nieznane w zero.
7. Wiersz powtarzający się w wielu zapisach jest cytowany raz z jego cyklami, a nie do 30 razy.
8. Po usunięciu o powrocie błędu decyduje wersja procesu, na której szedł cykl, a nie data.
9. Jeden opis wewnątrz polecenia liczącego mówił, że audyt nie otwiera zapisów cykli. Jest poprawiony, choć zadanie nie obejmowało tego polecenia. Kod jest bez zmian.
10. Nowa decyzja: audyt przy każdym przebiegu proponuje najwyżej trzy czynności do usunięcia, tylko z własnym zapisanym wynikiem i błędem widocznym gdzie indziej, i niczego nowego się w tym celu nie zapisuje ani nie liczy. Cykl dodał do niej parę przykładów (Foundation entries, 1).
11. Nowa decyzja: sesja audytu pokazuje tylko serie, które dostały cykl od poprzedniego audytu, a pozostałe nazywa jednym zdaniem. Stoi osobno, bo decyzja, do której należy, była pełna. Cykl dodał do niej parę przykładów (Foundation entries, 2).
12. Zmieniona istniejąca decyzja: to liczenie, a nie sesja, daje obraz każdej serii.
13. Przykład w istniejącej decyzji mówi teraz, że krytyk audytu dostaje wiersze zapisów cykli, nie tylko wiersze liczenia.
14. Dziesięć linii w testach audytu, które cytują zmienioną decyzję, idzie za jej nowym brzmieniem. To, co testy sprawdzają, się nie zmienia.

## Koszt

Około 49 minut pracy, w tym 12 poza czekaniem na narzędzia. 15,4 mln tokenów, z czego 14,6 mln z pamięci podręcznej: 9,3 mln na Claude Opus 5.6 (autor i recenzenci), 6,2 mln na Claude Sonnet 5.6 (prowadzący cykl). Jedna runda poprawek, dla dwóch drobnych uwag. Tabela etapów dochodzi razem z zapisem cyklu.

## Jak scalić

Scal zwykłym commitem scalającym, który zachowuje commity, żeby link do zapisu przetrwał.

</details>

## Technical changes

- The audit session gains its fifth matter, the reading by sections and the two new passages on earlier answers (`826cf35a`, `process-audit/SKILL.md`; the two entry points of the skill are generated).
- The decision log holds what the audit proposes and what it shows (`6a29b85c`, `foundations/decisions.md`).
- The fix for the two minor findings of the review states the first condition of a proposal and limits two general sentences to points 1-4 (`cdb2053b`).
- The return step corrected one example of WAY-120 (`b45ad53f`).
- A docstring of `process-audit/audit_count.py`, ten `decision:` lines of two test files and one line of `README.md` follow the change.

## Checks

1. The final gate is the CI run on the request's last head. Its result is added here when the run ends.
2. Failing before the change: none. The list comes from the final gate of the merged request #180, since the files of the base equal those of that request's head.
3. The fifth matter was not tried in a session, since that needs a person and an audit. The author checked only that the reading by sections finds the series with a new cycle in two real counts.
4. Long run: `python -B gate/run_tests.py process-audit`, 15 min 10 s, exit 0, run by the author on the tree of `826cf35a`. Other gate runs beside it were not counted, since only the script that runs the gate counts them.
5. `python -B gate/run_tests.py agent-instructions` exit 0; `python -B gate/run_tests.py elements/common` exit 0.
6. `python -B elements/common/foundation_check.py` exit 0, 0 errors, no listed line. One earlier run exit 1: a decision went over its limit of words, and the author split it.
7. Own-work check: the author checked the reading of the count against two real counts, and each fix against its requirement.

## Foundation entries

1. `WAY-435` (rows 1 and 2, marked `the cycle's`): at each run the audit proposes at most three activities of the cycle for removal, only ones that leave their own result in the record and whose error would show elsewhere, and reads the results from the records and the register.
   - complies: the session of the audit proposes to remove a check that found nothing in its last runs and whose error the review of the change would show, and names the cycles it read this from; the session proposes nothing, since no activity fits;
   - violates: the session proposes to remove a safeguard whose error would return with no sign; a change adds to the cycle's record a field that only says what an activity gave, or adds to the count of the audit a table of activities.
2. `WAY-436` (`the cycle's`): the session shows the series that got a cycle since the earlier audit and names the others in one sentence.
   - complies: the count gives every series, and the session shows the two that got a cycle since the earlier audit and names the rest in one sentence;
   - violates: the session goes through every series of the count, those with no new cycle included; the count leaves out a series because it got no new cycle.
3. `WAY-339` (`the cycle's`): the count, no longer "the audit", gives each series as an image of all its cycles.
4. `WAY-120` (`the cycle's`): an example only; the critic gets the rows or the lines of the records a recommendation rests on.
5. Changed tests that hold a decision: ten lines `decision:` that quote `WAY-339`, nine in `process-audit/test_process_versions.py` and one in `process-audit/test_series_summary.py`. No assertion changed.

## Minor findings

none

## Findings outside the task's scope

1. A comparison can be missed. The reviewer's words: "A comparison that first appears after the audit at which its issue was newly fixed is never shown. This goes beyond the task: *To do* 8 mandates the limit." Place: `process-audit/SKILL.md`, the passages on the comparison in step 2 and in point 4 of step 3. A way out the reviewer named: show a comparison that the earlier count lacks, in place of one whose issue is newly fixed.

## Course of the cycle

- **Task and sources:** the audit proposes activities of the cycle to remove; an independent task, approved on 2026-12-22.
- **Process pin:** `a093617b`, not moved.
- **Spec:** none, since the task settled each open way.
- **Route:** one author without a plan, since one instruction file and its decisions fit one agent.
- **Plan:** none.
- **Choices:** 8 rows of the questions table, in the record.
- **Blocking findings left:** none.
- **Record:** added in the next commit.
