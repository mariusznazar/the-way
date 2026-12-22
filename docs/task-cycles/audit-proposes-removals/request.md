**State: ready** — corrected for your answer to an item, and one item under "Fix or let through" waits for your answer.

## What you will see

The weekly audit of the process gets a fifth matter. It names at most three activities of the task cycle that you could remove. An activity is one thing the process makes agents do in a cycle, with its description and its script where it has one.

The audit proposes an activity only if it was run at least 30 times and its last 30 runs found nothing or mostly raised false alarms. The activity must leave its own result in the cycle record. The error it guards against must also show somewhere else if it comes back. Each proposal says how often the activity ran, what came of it, how large its description is, what error it guards against and what that error would cost. It ends with a yes or no question. "None" is a full result. One closing sentence names what the audit cannot judge.

The audit keeps your answer. After "no" it proposes the activity again only when something changed. After "yes" later audits check that the activity is gone and whether the error came back.

The audit also stops reading the whole count. It reads for each matter only the sections that matter needs, and it shows only the series of versions that hold a new cycle or a new before and after comparison of a fix.

### Underneath

The change is text: the instruction of the audit, two new decisions and two edited ones. No code of the counting command changes.

## For you to decide

### Needed from you

none

### Fix or let through

1. A repository's gate time total can stay hidden. It happens when the earlier count already had the comparison with the result unknown, and the first real result arrives later. You would not see that result at any audit. It happened to six issues between two earlier counts and to none in the following week, and no audit has missed one yet. Fixing it now would need another correction, which this process does not run for a leftover of a correction. A task costs a later cycle; undoing it, nothing. Letting it through keeps the gap; undoing that means making the task later. I recommend a task, since the omission is silent, which you did not accept last time. The weak point: the case is rare. Make a task of it? (Minor findings, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. A cycle counts as new when the count of the earlier audit did not have it, not by its date. If an audit ends early, the next one may not show a series unless the note lists it as not reached.
3. An activity whose removal you accepted but which still exists is not proposed again. It also does not count as the other place where an error would show.
4. A run whose result the record does not give is not counted. Counting it as "found nothing" would turn unknown into zero.
5. A line that repeats in many records is quoted once with its cycles, not up to 30 times.
6. After a removal, whether the error came back is judged by the version of the process each cycle ran on, not by date.
7. One description inside the counting command said that the audit never opens cycle records. It is corrected, although the task left that command out. Its code is unchanged.
8. A new decision: at each run the audit proposes at most three activities for removal, only ones with their own recorded result and an error that would show elsewhere, and nothing new is recorded or counted for it. The cycle added a pair of examples to it (Foundation entries, 1).
9. A new decision: the audit session shows the series that hold a cycle or a fix comparison which the earlier audit's count lacks, and each such comparison, and names the others in one sentence. It is separate because the decision it belongs to was full. The cycle added a pair of examples to it (Foundation entries, 2).
10. An existing decision changed: it is now the count, not the session, that gives every series as a whole picture.
11. An example in an existing decision now says that the critic of the audit gets lines of cycle records as well as rows of the count.
12. Ten lines in the tests of the audit that quote the changed decision follow its new wording. What the tests check is unchanged.
13. This correction answered your answer about the missed comparison, and the cycle judged that neither the task nor the foundation required the change: the task asked for the narrower limit. A new comparison is now shown also where its series got no new cycle. Two series are told apart by their kind and the version they begin at, not by number. A comparison the earlier count already had is not shown again when later cycles change its figures.

## Cost

About 57 minutes of work, 17 of them outside waiting for tools. 22.4 million tokens, of which 21.3 million came from the cache: 12.4 million on Claude Opus 5.6 for the author and reviewers, 10.0 million on Claude Sonnet 5.6 for the orchestrator. Two rounds of fixes: one for two minor findings, one for your remark. [Table of stages](https://github.com/mariusznazar/the-way/blob/41d0e24e66fc45d0be247991c67cde2e107bba2f/docs/task-cycles/audit-proposes-removals/stages.md).

## How to merge

Merge with a merge commit, which keeps the commits, so that the link to the record survives.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** - poprawione po Twojej odpowiedzi na punkt, a jeden punkt pod „Poprawić czy przepuścić” czeka na Twoją odpowiedź.

## Co zobaczysz

Cotygodniowy audyt procesu dostaje piątą sprawę. Wskazuje najwyżej trzy czynności cyklu zadania, które można usunąć. Czynność to jedna rzecz, którą proces każe agentom zrobić w cyklu, razem z jej opisem i skryptem, jeśli go ma.

Audyt proponuje czynność tylko wtedy, gdy wykonano ją co najmniej 30 razy, a ostatnie 30 wykonań nic nie dało albo głównie dawało fałszywe alarmy. Czynność musi sama zostawiać wynik w zapisie cyklu. Błąd, przed którym chroni, po powrocie musi być też widać gdzie indziej. Każda propozycja mówi, ile razy czynność wykonano, co z tego wynikło, jak duży jest jej opis, przed jakim błędem chroni i ile ten błąd by kosztował. Kończy się pytaniem na „tak” albo „nie”. „Żadna” jest pełnym wynikiem. Jedno zdanie na końcu mówi, czego audyt nie umie ocenić.

Audyt pamięta Twoją odpowiedź. Po „nie” proponuje czynność ponownie tylko wtedy, gdy coś się zmieniło. Po „tak” kolejne audyty sprawdzają, czy czynność zniknęła i czy błąd wrócił.

Audyt przestaje też czytać całe liczenie. Do każdej sprawy czyta tylko potrzebne jej sekcje, a z serii wersji pokazuje tylko te, w których jest nowy cykl albo nowe porównanie przed poprawką i po niej.

### Pod spodem

Zmiana to tekst: instrukcja audytu, dwie nowe decyzje i dwie poprawione. Kod polecenia liczącego się nie zmienia.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Poprawić czy przepuścić

1. Łączny czas bramki dla repozytorium może pozostać niewidoczny. Dzieje się tak, gdy poprzednie liczenie miało już to porównanie z wynikiem „unknown”, a pierwszy prawdziwy wynik przychodzi później. Tego wyniku nie zobaczysz na żadnym audycie. Zdarzyło się to sześciu sprawom między dwoma wcześniejszymi liczeniami i żadnej w następnym tygodniu, a żaden audyt jeszcze nic przez to nie pominął. Poprawka teraz wymagałaby kolejnej korekty, której proces nie robi dla pozostałości po korekcie. Zadanie kosztuje późniejszy cykl; cofnięcie nic. Przepuszczenie zostawia lukę, a cofnięcie to założenie zadania później. Rekomenduję zadanie, bo pominięcie jest ciche, a takiego poprzednio nie przyjąłeś. Słaby punkt: przypadek jest rzadki. Zrobić z tego zadanie? (Minor findings, 1)

### Akceptujesz przez scalenie

Scalenie przyjmuje te punkty; jeśli któryś nie pasuje, napisz który.

2. Cykl jest nowy, gdy nie było go w liczeniu poprzedniego audytu, a nie według daty. Gdy audyt skończy się wcześniej, następny może nie pokazać serii, chyba że notatka wymienia ją jako nieomówioną.
3. Czynność, której usunięcie przyjąłeś, a która jeszcze istnieje, nie jest proponowana ponownie. Nie liczy się też jako drugie miejsce, w którym błąd byłoby widać.
4. Wykonanie, którego wyniku zapis nie podaje, nie jest liczone. Liczenie go jako „nic nie dało” zamieniłoby nieznane w zero.
5. Wiersz powtarzający się w wielu zapisach jest cytowany raz z jego cyklami, a nie do 30 razy.
6. Po usunięciu o powrocie błędu decyduje wersja procesu, na której szedł cykl, a nie data.
7. Jeden opis wewnątrz polecenia liczącego mówił, że audyt nie otwiera zapisów cykli. Jest poprawiony, choć zadanie nie obejmowało tego polecenia. Kod jest bez zmian.
8. Nowa decyzja: audyt przy każdym przebiegu proponuje najwyżej trzy czynności do usunięcia, tylko z własnym zapisanym wynikiem i błędem widocznym gdzie indziej, i niczego nowego się w tym celu nie zapisuje ani nie liczy. Cykl dodał do niej parę przykładów (Foundation entries, 1).
9. Nowa decyzja: sesja audytu pokazuje serie, w których jest cykl albo porównanie poprawki, jakiego nie było w liczeniu poprzedniego audytu, i każde takie porównanie, a pozostałe serie nazywa jednym zdaniem. Stoi osobno, bo decyzja, do której należy, była pełna. Cykl dodał do niej parę przykładów (Foundation entries, 2).
10. Zmieniona istniejąca decyzja: to liczenie, a nie sesja, daje obraz każdej serii.
11. Przykład w istniejącej decyzji mówi teraz, że krytyk audytu dostaje wiersze zapisów cykli, nie tylko wiersze liczenia.
12. Dziesięć linii w testach audytu, które cytują zmienioną decyzję, idzie za jej nowym brzmieniem. To, co testy sprawdzają, się nie zmienia.
13. Ta korekta odpowiada na Twoją odpowiedź o pomijanym porównaniu, a cykl ocenił, że ani zadanie, ani fundament nie wymagały tej zmiany: zadanie prosiło o węższe ograniczenie. Nowe porównanie jest teraz pokazywane także wtedy, gdy jego seria nie dostała nowego cyklu. Serie rozróżnia się po rodzaju i wersji, od której się zaczynają, a nie po numerze. Porównanie, które poprzednie liczenie już miało, nie jest pokazywane ponownie, gdy późniejsze cykle zmienią jego liczby.

## Koszt

Około 57 minut pracy, w tym 17 poza czekaniem na narzędzia. 22,4 mln tokenów, z czego 21,3 mln z pamięci podręcznej: 12,4 mln na Claude Opus 5.6 (autor i recenzenci), 10,0 mln na Claude Sonnet 5.6 (prowadzący cykl). Dwie rundy poprawek: jedna dla dwóch drobnych uwag, jedna po Twojej uwadze. [Tabela etapów](https://github.com/mariusznazar/the-way/blob/41d0e24e66fc45d0be247991c67cde2e107bba2f/docs/task-cycles/audit-proposes-removals/stages.md).

## Jak scalić

Scal zwykłym commitem scalającym, który zachowuje commity, żeby link do zapisu przetrwał.

</details>

## Technical changes

- The audit session gains its fifth matter, the reading by sections and the two new passages on earlier answers (`826cf35a`, `process-audit/SKILL.md`; the two entry points of the skill are generated).
- The decision log holds what the audit proposes and what it shows (`6a29b85c`, `foundations/decisions.md`).
- The fix for the two minor findings of the review states the first condition of a proposal and limits two general sentences to points 1-4 (`cdb2053b`).
- The return step corrected one example of WAY-120 (`b45ad53f`).
- The correction for the remarks shows every comparison the earlier count lacks, and every series that holds one or a new cycle (`a2a6b133`, `process-audit/SKILL.md`, `WAY-436`).
- A docstring of `process-audit/audit_count.py`, ten `decision:` lines of two test files and one line of `README.md` follow the change.

## Checks

1. The final gate is the CI run on the request's last head. Its result is added here when the run ends.
2. Failing before the change: none. The list comes from the final gate of the merged request #180, since the files of the base equal those of that request's head.
3. The fifth matter was not tried in a session, since that needs a person and an audit. The author checked only that the reading by sections finds the series with a new cycle in two real counts.
4. Long run: `python -B gate/run_tests.py process-audit`, 15 min 10 s, exit 0, run by the author on the tree of `826cf35a`. Other gate runs beside it were not counted, since only the script that runs the gate counts them.
5. `python -B gate/run_tests.py agent-instructions` exit 0; `python -B gate/run_tests.py elements/common` exit 0.
6. `python -B elements/common/foundation_check.py` exit 0, 0 errors, no listed line. One earlier run exit 1: a decision went over its limit of words, and the author split it.
7. Own-work check: the author checked the reading of the count against two real counts, and each fix against its requirement. In the correction, the author applied the new measure to two pairs of real counts: 24 new comparisons from 2026-12-05 to 2026-12-12, 6 of them passed over by the old wording, and 16 from 2026-12-12 to 2026-12-19.
8. Checks on the committed copy of the record, 1 run each, all exit 0: `python -B task-cycle/private_paths_check.py`, `python -B task-cycle/image_files_check.py`, `python -B task-cycle/remarks_check.py` and `python -B task-cycle/record_form_check.py`, the last two on the original too.
9. Description: form check and private-paths check, last run exit 0.

## Foundation entries

1. `WAY-435` (rows 1 and 2, marked `the cycle's`): at each run the audit proposes at most three activities of the cycle for removal, only ones that leave their own result in the record and whose error would show elsewhere, and reads the results from the records and the register.
   - complies: the session of the audit proposes to remove a check that found nothing in its last runs and whose error the review of the change would show, and names the cycles it read this from; the session proposes nothing, since no activity fits;
   - violates: the session proposes to remove a safeguard whose error would return with no sign; a change adds to the cycle's record a field that only says what an activity gave, or adds to the count of the audit a table of activities.
2. `WAY-436` (`the cycle's`): the session shows each series that holds a cycle or a comparison of a fix which the earlier audit's count lacks, and each such comparison, and names the other series in one sentence.
   - complies: the count gives every series, and the session shows the two that hold a cycle the earlier count lacks and names the rest in one sentence; an issue was fixed before the earlier audit, its comparison first stands in the new count, and the session shows it;
   - violates: the session goes through every series of the count, those with nothing new included; the count leaves out a series because it holds nothing new; the session passes over a new comparison because its issue was fixed before the earlier audit or its series got no cycle.
3. `WAY-339` (`the cycle's`): the count, no longer "the audit", gives each series as an image of all its cycles.
4. `WAY-120` (`the cycle's`): an example only; the critic gets the rows or the lines of the records a recommendation rests on.
5. Changed tests that hold a decision: ten lines `decision:` that quote `WAY-339`, nine in `process-audit/test_process_versions.py` and one in `process-audit/test_series_summary.py`. No assertion changed.

## Minor findings

The review of the correction left these three.

1. A first result for a repository's gate total can be passed over. The reviewer's words: "A repository's gate total that gets its first two-sided figure inside a comparison the earlier count already held is not shown." Place: `process-audit/SKILL.md:159-160`; the price in the *Rationale* of `WAY-436`.
2. The session may read more than needed to find new comparisons. The reviewer's words: "The search the skill prescribes returns much text, and its rows do not say which series they stand in." Place: `process-audit/SKILL.md:250-251`.
3. Form only. The reviewer's words: "One line of WAY-436 is left unwrapped." Place: `foundations/decisions.md:10128`.

## Findings outside the task's scope

none

## Course of the cycle

- **Task and sources:** the audit proposes activities of the cycle to remove; an independent task, approved on 2026-12-22.
- **Process pin:** `a093617b`, not moved.
- **Spec:** none, since the task settled each open way.
- **Route:** one author without a plan, since one instruction file and its decisions fit one agent.
- **Plan:** none.
- **Correction 1:** started by the [remarks on this request](https://github.com/mariusznazar/the-way/pull/181#issuecomment-7950726560), with no reset of the branch.
- **Choices:** 8 rows of the questions table, in the record.
- **Blocking findings left:** none.
- **Record:** [cycle record](https://github.com/mariusznazar/the-way/blob/41d0e24e66fc45d0be247991c67cde2e107bba2f/docs/task-cycles/audit-proposes-removals/cycle.md), with the [questions table and reports](https://github.com/mariusznazar/the-way/blob/41d0e24e66fc45d0be247991c67cde2e107bba2f/docs/task-cycles/audit-proposes-removals/reports/).
