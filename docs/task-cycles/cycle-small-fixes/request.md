**State: ready** — nothing below waits for your answer; merging accepts the listed choices.

## What you will see

Five small changes in how a task cycle works:

- An agent's 30-minute limit on a command now starts when the command itself starts, so time spent in a queue does not count. The leader of the cycle may give a named command a longer limit, at most twice the time it took before.
- The script that checks a helper's instructions now reads row ranges written in words, such as "3 to 8", and warns when it passes a number over. A helper that sees a row number without its text reads the text itself with that script.
- The leader of the cycle reads only the headers of a product's guidelines and opens a whole file only when a decision depends on it.
- The reviewer of the whole change lists the checks the product asks of it, each as run or not run. A report without that list goes back.
- A reviewer of one part of the work is told which later part delivers what is still missing.

### Underneath

Changes to the texts that guide the agents, to one checking script and its tests, and to the written decisions behind them.

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

1. A new written decision holds the reviewer's list of checks: where a change touches code or tests, the reviewer lists each check the product gives it, and a report without the list goes back. It comes with a pair of examples that the task did not give, and later changes will be compared with them (Foundation entries, 4).
2. The written decision about warning of long checks now says that a stopped check counts as long when it was stopped at the limit that held for it, which may be longer than 30 minutes. The old wording would have named 30 minutes for a command given more time (Foundation entries, 5).
3. Where the script meets a range that runs backwards, such as "row 5 to 2 files", it keeps the first number and warns. A dash that opens a line joins no numbers. Without this, a row was lost with no signal.
4. A dash with spaces before a larger number, as in "row 2 - 7 tests", is still read as rows 2 to 7, because the task asks for that form. It adds rows and loses none.
5. Four answers in the task were given by the day adviser on your behalf and you have not confirmed them: the helpers run the checking script themselves; a stopped run gives a longer limit only if it kept moving forward; a product without testing guidelines gets one sentence and no return; a change of texts alone needs no list of checks. The change is built on all four.

## Cost

About half an hour. One author and one reviewer, about 21.6 million tokens up to the writing of this text, almost all read from cache. One round of fixes: the first review found one serious fault and five small ones, and all six were fixed. Table of stages: in the record (Course of the cycle).

## How to merge

Use a merge commit, which keeps the commits: the link to the record of the cycle works only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — nic poniżej nie czeka na Twoją odpowiedź; scalając, przyjmujesz wymienione wybory.

## Co zobaczysz

Pięć drobnych zmian w przebiegu cyklu zadania:

- Limit 30 minut na polecenie agenta liczy się od startu samego polecenia, więc czas w kolejce się nie wlicza. Prowadzący cykl może dać nazwanemu poleceniu dłuższy limit, najwyżej dwukrotność czasu z wcześniejszego przebiegu.
- Skrypt sprawdzający zlecenie dla pomocnika czyta zakresy wierszy zapisane słowami, np. „3 to 8”, i ostrzega, gdy pomija liczbę. Pomocnik, który widzi numer wiersza bez treści, sam odczytuje ją tym skryptem.
- Prowadzący cykl czyta tylko nagłówki wytycznych produktu, a cały plik otwiera tylko wtedy, gdy zależy od niego decyzja.
- Recenzent całej zmiany wypisuje sprawdzenia, których wymaga od niego produkt, każde jako wykonane albo nie. Raport bez tej listy wraca do niego.
- Recenzent jednego kawałka pracy dowiaduje się, który późniejszy kawałek dostarcza to, czego jeszcze brakuje.

### Pod spodem

Zmiany w tekstach, które prowadzą agentów, w jednym skrypcie sprawdzającym i jego testach oraz w zapisanych decyzjach.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Poprawić albo przepuścić

none

### Przyjmujesz, scalając

Scalając, przyjmujesz te punkty; jeśli któryś Ci nie pasuje, napisz który.

1. Nowa zapisana decyzja obejmuje listę sprawdzeń recenzenta: gdy zmiana dotyka kodu albo testów, recenzent wypisuje każde sprawdzenie od produktu, a raport bez listy wraca. Ma parę przykładów, której zadanie nie podawało, i z nią będą porównywane kolejne zmiany.
2. Decyzja o ostrzeganiu przed długimi sprawdzeniami mówi teraz, że przerwane sprawdzenie jest długie, gdy przerwano je na limicie, który dla niego obowiązywał, czyli czasem dłuższym niż 30 minut.
3. Gdy skrypt trafia na zakres biegnący wstecz, np. „row 5 to 2 files”, zostawia pierwszą liczbę i ostrzega. Myślnik na początku linii nie łączy liczb. Bez tego wiersz ginął bez sygnału.
4. Myślnik ze spacjami przed większą liczbą, jak w „row 2 - 7 tests”, nadal czyta się jako wiersze 2 do 7, bo zadanie chce takiego zapisu. Dodaje wiersze, żadnego nie gubi.
5. Cztery odpowiedzi w zadaniu dał doradca dnia w Twoim imieniu i jeszcze ich nie potwierdziłeś: pomocnicy sami uruchamiają skrypt; przerwany przebieg daje dłuższy limit tylko, gdy do końca posuwał się naprzód; produkt bez wytycznych testów dostaje jedno zdanie i raport nie wraca; zmiana samych tekstów nie wymaga listy sprawdzeń. Zmiana opiera się na wszystkich czterech.

## Koszt

Około pół godziny. Jeden autor i jeden recenzent, około 21,6 mln tokenów do chwili pisania tego tekstu, prawie wszystkie z pamięci podręcznej. Jedna runda poprawek: pierwsza recenzja znalazła jedną poważną usterkę i pięć drobnych, wszystkie sześć poprawiono.

## Jak scalić

Scal commitem scalającym, który zachowuje commity: tylko wtedy działa odnośnik do zapisu cyklu.

</details>

## Technical changes

Head `d05080ce`, base `41f4444b`.

- `9d2e941d`: `task-cycle/handoff_rows_check.py` reads ranges and lists written in words and warns of a number it passes over; tests added.
- `fc3b3ef5`: the five rules in the task-cycle skills, the review method, the plan method and `product-guidelines/reading.md`.
- `1bdc014d`: the decisions of the five changes.
- `d05080ce`: the fix of the review's findings, one serious and five Minor.

## Checks

- The final gate is the CI run on the last head of this request. Its result is added here once it ends.
- Focused checks of the author after the fix, each exit 0: the tests of `task-cycle` (661, 2 skipped by their Windows conditions), `agent-instructions` (53) and `elements/common` (329), Ruff, `elements/common/foundation_check.py`. The tests of `product-guidelines` passed before the fix.
- Review of the whole change: `FAIL 1bdc014d`, then `PASS d05080ce` on the fix.
- Own-work check of the author: the old and the new reading of row numbers over 31 plans of the history differ in 7 references, each a range the old script cut to its first number.
- The script that reads records of cycles was run once on a real record: exit 0.
- Checks the product gives the reviewer: the level, sources and inputs of the new tests were checked. No mutation tool was run, since the-way's testing guidelines take none (WAY-402); the reviewer made mutants by hand.
- The form check, the check of private paths, the image check and the remarks check: their results are added with the link to the record.

## Foundation entries

1. WAY-255, row 1: the 30 minutes start with the command; a handoff may lengthen them for a named command to at most twice an earlier run, and a stopped run counts only where its output shows progress.
2. WAY-429, rows 2 and 3: the script reads row ranges written in words and warns of a number passed over; a slice's executor or reviewer runs it where a row has no words. Its *Verification* lost the description of its tests (WAY-12). Tests with a line `decision: WAY-429` were added in `task-cycle/test_handoff_rows_check.py`.
3. WAY-213, row 4: the orchestrator reads the headers of the guidelines and the kind index, and a file whole only where a judgment or question turns on it.
4. WAY-439, the cycle's (row 5 and an added pair of examples): where a change touches code or tests, the reviewer of the whole change lists each check the product gives it, and a report without the list returns.
   - complies: the testing guidelines give the reviewer of the whole change a mutation run, and its report lists the run with its result, or as not run with the reason; a report on a change of code without the list returns to the reviewer; in a product with no testing guidelines the report says so and stands; a change of texts alone gets no list;
   - violates: the report of a change of code says nothing of a mutation run the guidelines give the reviewer, and the cycle goes on; the orchestrator returns a report for a list on a change that touches no code and no test.
5. WAY-421, the cycle's: a stopped check counts as long where it was stopped at the limit that held for it.

## Minor findings

none

## Findings outside the task's scope

none

## Course of the cycle

- **Task and sources:** an independent task, accepted 2026-12-26: five small fixes of the task cycle from a review of agent sessions.
- **Process pin:** none moved; the-way at `41f4444b`.
- **Spec:** none; the task settles each entry and gives the accepted texts.
- **Route:** one author without a plan, since one agent holds the change.
- **Plan:** none.
- **Choices:** 3 further choices of the script, held by its tests; the questions table of the record is empty.
- **Blocking findings left:** none.
- **Record:** added after the request opens.
