# Handoff — executor of slice 3

You are the executor of one slice of a task cycle of the-way. The person who requested this cycle has delegated intermediate choices to the orchestrator; you never ask a human. Send every question to the orchestrator in your report. No answer of the orchestrator is a human's approval.

## Where you work

- Worktree: `the worktree's root` (the-way itself, branch `task/ai-review-28-11-fixes`, target branch `foundations`). Work from its root and read every file from this worktree.
- The slice's base: `f2aa9461`. The slice's range starts there.
- Your directory for working copies: `.runs/executor-3/` of that worktree.
- Your report: `.runs/task-cycles/ai-review-28-11-fixes/reports/executor-3-report.md`. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it); write it there.
- The files in `.runs/task-cycles/ai-review-28-11-fixes/` other than those this handoff names (`cycle.md`, other agents' handoffs, reports and findings, `plan.md`, `task.md`) are not yours to read; the passages you need are copied below.

## Method and boundary

- Method: `task-cycle/change/SKILL.md` (`make-change`) in the worktree, variant "a slice, or the retry of a slice". Read it whole; read a file it names (`task-cycle/change/slice.md`, `fix.md`, the guideline files) when the step that names it comes.
- Boundary: this slice only; commit by path; run the slice's *Checks* (never the gate) and return before any review. The plan is not yours to open; its section below is what you make.
- The handoff lists no failing test: you measure each test that fails for you on your slice's base (`task-cycle/change/slice.md`).
- Answers of step 4: trust boundary: yes — the part map names `process-audit/audit_count.py`, `record_items.py`, `problem_register.py`, `record_reading.py` and `audit_shared.py` as a trust boundary; irreversible operation: no.
- The slice's *Risk* below says whether this slice changes such a file; where it does, handle crafted input (lines of a record of another repository are untrusted) in the code and, as reviewer, check it.

## The slice's section of the plan (copied word for word)


### Slice 3 — the check of the rows a slice's handoff names, and its run before dispatch

- **Goal:** a new script `task-cycle/handoff_rows_check.py`, run as
  `python -B task-cycle/handoff_rows_check.py HANDOFF TASK [--fix]`, of the kind `check`, with its
  test `task-cycle/test_handoff_rows_check.py`, and the orchestrator's run of it in
  `task-cycle/skill/planning.md`. The script, in the form the plan's *Choices* settle for it:
  - HANDOFF is the handoff of a slice's executor or of a slice's reviewer; its copied section is the
    lines from the first line that opens with `### Slice ` (the heading of a slice of the plan, as
    `task-cycle/slice_size.py` reads it) to the line before the first of these: the block's marker
    line, the next heading of level 1 to 3, the end of the file;
  - TASK is the frozen task; the rows are those of the Markdown table under its heading
    `## Settlements to record`, each by the number of its cell `#` and the text of its cell
    *Settlement*, the columns found by their names;
  - a row number is every number in the copied section that stands after the word `row` or `rows`,
    in any case of its letters, as a whole word: the first number after the word and each further
    number joined to it by `,`, `and`, `or`, `·` or a range written `<first>-<last>` or
    `<first>–<last>` with no space, a range giving each number from its first to its last; a number
    counts only where the table holds a row with that number;
  - the block stands right under the copied section: the marker line
    `Rows of the task's *Settlements to record* that the section above names:` and under it one
    list item for each number, `- row <n> — <the text of that row's cell Settlement>`, with the
    identifier of the entry the foundation step wrote for the row after it, ` — <identifier>`, where
    the entry stands; a line counts for row `<n>` where its text after `- row <n> — ` begins with
    the cell's words, every run of whitespace taken as one space, and what follows them is not
    checked;
  - exit code 0 where every number has its line; 1 where one or more lack it, printing on stdout
    the marker line, where the handoff lacks it, and each missing line, ready to paste; 2 with
    `Error: <message>` on stderr for a call that is wrong, a file that cannot be read as UTF-8, a
    handoff with no copied section, and a task without the heading, the table or one of the two
    columns, the message naming the file and the field that is missing (WAY-344); with `--fix` it
    writes the marker line where the handoff lacks it and the missing lines at the end of the block,
    in the order of their numbers, changes nothing else of the file, and ends with exit code 0;
    without `--fix` it writes nothing. Its output is UTF-8, since a row's words can hold any
    letters.

  The script never checks an identifier: neither that one stands nor that it exists. Its docstring
  gives the run, the form above and each exit code, as `guidelines/coding.md` ("How a script starts
  and ends") gives. The test, a files test in the shape of the exemplar's tests, starts from the
  failing cases, written out by hand: a section that names `row 2` with no block, a block whose
  line for a number lacks the row's words, `Rows 2–4`, `rows 1, 3 and 5`, a number that is no row
  of the table, a number after `row` outside the copied section (no row), a line with an identifier
  after the words, `--fix` on a handoff with no block and on one with part of it, and a run that
  writes nothing without `--fix`; and one test for each missing field of the two readings. In
  `task-cycle/skill/planning.md`, section "A slice's handoff", right after the sentence "Give the
  current ranges beside the copied section; where they differ from the plan's, the current ones
  hold." (about line 37): the orchestrator runs this script on every handoff of a slice's executor
  and of a slice's reviewer before it dispatches it, with `--fix` where lines are missing, and adds
  to a line of the block, after the row's words, the identifier of the entry where the entry for
  the row stands; the sentence of the task's *To do* 2, third bullet, is the wording to start from,
  changed so that the row's words stand always and the identifier beside them where the entry
  stands, as that bullet says.
- **Change:** `task-cycle/handoff_rows_check.py` · `task-cycle/test_handoff_rows_check.py` ·
  `task-cycle/skill/planning.md`
- **Read:** `.runs/task-cycles/ai-review-28-11-fixes/task.md:46-53` To do, item 2 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:92-105` Questions to settle, the questions on a
  row named by its number and on what the script recognises ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:153-160` Context, the lines on case 2 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:190-193` Questions carried to cycle ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:219-231` Settlements to record ·
  `.runs/task-cycles/ai-review-28-11-fixes/plan.md:507-522` Choices, the rows of the check of a
  handoff · `task-cycle/tracked_private_paths_check.py` · `task-cycle/slice_size.py:1-120` ·
  `task-cycle/plan/SKILL.md:114-160` · `foundations/decisions.md:6515-6611` WAY-148 · *Settlements
  to record* row 1, the sentence the foundation step wrote into WAY-148 ·
  `foundations/decisions.md:3043-3142` WAY-344 · `foundations/decisions.md:11378-11425` WAY-385 ·
  `foundations/decisions.md:11426-11446` WAY-386 · `foundations/decisions.md:11611-11637` WAY-394
  · `foundations/invariants.md:86-95` tracked-file-private-paths ·
  `foundations/invariants.md:126-135` script-imports · `foundations/invariants.md:451-480`
  ruff-blocking-rules, formatter-layout, function-and-file-size · `foundations/part_map.md:105-117`
  task-cycle · `guidelines/coding.md` · `guidelines/coding-check.md` · `guidelines/testing.md`
- **Model:** cheaper
- **Risk:** none
- **Checks:** the new tests first fail on the base and then pass:
  `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"`; a run on a copy
  of your own handoff, made in your directory for working copies, against the frozen task, without
  and then with `--fix`:
  `python -B task-cycle/handoff_rows_check.py .runs/<your directory>/handoff-copy.md .runs/task-cycles/ai-review-28-11-fixes/task.md`;
  `python -B gate/run_tests.py task-cycle`; `python -B gate/run_tests.py agent-instructions`;
  `python -B gate/run_tests.py product-guidelines`; `python -B elements/common/foundation_check.py`
- **Depends on:** Foundation entries


## Passages of the task and the plan that the section's *Read* names (copied word for word)

### `task.md` lines 46-53 — To do, item 2


2. **Numer wiersza *Settlements to record* w zleceniu kawałka (AIR-755).**
   - Nowy skrypt w `task-cycle/`, który dostaje plik zlecenia kawałka i zamrożoną kopię zadania: za numer wiersza liczy każdą liczbę po słowie „row” albo „rows” w skopiowanej sekcji planu, która jest numerem istniejącego wiersza tabeli *Settlements to record*; kończy się błędem, gdy któryś taki numer nie ma pod skopiowaną sekcją, w stałym bloku, linii z numerem i słowami tego wiersza z zadania, i wtedy wypisuje gotowe brakujące linie; z przełącznikiem `--fix` sam dopisuje je do bloku pod skopiowaną sekcją. Identyfikatora wpisu skrypt nie sprawdza.
   - `task-cycle/skill/planning.md`, sekcja „A slice's handoff”, po zdaniu „Give the current ranges beside the copied section; where they differ from the plan's, the current ones hold.” (ok. linii 37): prowadzący puszcza ten skrypt na każdym zleceniu wykonawcy kawałka i recenzenta kawałka przed jego wysłaniem (z `--fix`, gdy blok trzeba dopisać) i dopisuje w linii bloku identyfikator wpisu tam, gdzie wpis dla wiersza już stoi; zdanie, od którego brzmienie wychodzi, zmienione tak, że słowa wiersza stoją zawsze, a identyfikator obok nich tam, gdzie wpis stoi:
     ```
     Where the copied section names a row of the task's *Settlements to record* by its number — in its
     *Goal*, its *Read* or elsewhere — give beside it what that row now is: the identifier of the entry
     the foundation step wrote for it, or, for a row that writes no entry, the row's words.
     ```

### `task.md` lines 92-105 — Questions to settle, the questions on a row named by its number and on what the script recognises


- Jak zlecenie kawałka ma nieść wiersz *Settlements to record*, który plan nazywa samym numerem?
  - Answer: prowadzący dopisuje obok skopiowanej sekcji, czym ten wiersz jest teraz — identyfikator wpisu zapisanego przez krok fundamentu albo, dla wiersza bez wpisu, treść wiersza — a skrypt w `task-cycle/` sprawdza każde zlecenie przed wysłaniem i kończy się błędem, gdy przy numerze nie stoi ani jedno, ani drugie; co skrypt rozpoznaje i że słowa wiersza stoją zawsze, a identyfikator obok nich, rozstrzyga pytanie o rozpoznawanie numeru niżej.
  - Not chosen:
    - zamiana numeru na identyfikator wprost w celu kawałka (pierwsze brzmienie sprawy) — łamie kopiowanie sekcji słowo w słowo (`task-cycle/plan/SKILL.md:122-124`, WAY-148); recenzent kawałka dostałby inny tekst niż plan
    - planista pisze przy numerze treść wiersza (`task-cycle/plan/SKILL.md:153`) — identyfikatora wpisu planista nie zna, powstaje dopiero w kroku fundamentu, więc prowadzący i tak musi dopisywać; reguła w dwóch miejscach
    - samo zdanie w `planning.md`, bez skryptu — reguła tekstowa tego rodzaju już zawiodła (`planning.md:33-35`, cykl mechanizm-drabiny), a uzasadnienie the way przy niezmiennikach mówi „a checkable rule left only in a decision's prose escapes the gate” (`foundations/decisions.md:980-981`)
  - Source: Mariusz, 2026-11-28, przegląd warstwy AI (sesja `9d54ca14`): kształt uzgodniony, szczegóły sprawdzenia do doprecyzowania; powód skryptu: „gdy da się coś sprawdzić bez agenta, sprawdzenie jest pożądane” (notatka zadania, 2026-11-28).
- Co skrypt sprawdzający zlecenie kawałka rozpoznaje jako numer wiersza *Settlements to record*, co uznaje za „stoi obok” i gdzie się wpina?
  - Answer: stały blok pod skopiowaną sekcją, z jedną linią na każdy nazwany numer wiersza (numer wiersza — słowa wiersza z zadania, a gdzie wpis dla wiersza już stoi, także jego identyfikator); skrypt dostaje plik zlecenia i zamrożoną kopię zadania, za numer wiersza liczy każdą liczbę po słowie „row” albo „rows” w skopiowanej sekcji, która jest numerem istniejącego wiersza tabeli, i kończy się błędem, gdy któryś numer nie ma w bloku linii ze słowami tego wiersza; przy błędzie wypisuje gotowe brakujące linie, a z przełącznikiem `--fix` sam dopisuje je pod skopiowaną sekcją, a prowadzący uzupełnia tylko identyfikator wpisu tam, gdzie wpis już stoi; prowadzący puszcza skrypt na każdym zleceniu wykonawcy kawałka i recenzenta kawałka przed wysłaniem. Skrypt nie sprawdza identyfikatora — ani jego obecności, ani istnienia w fundamencie.
  - Not chosen:
    - skrypt szuka identyfikatora albo treści wiersza gdziekolwiek w zleceniu, bez stałego bloku — nie wiąże identyfikatora z numerem: zlecenie kawałka 5 z cyklu mechanizm-drabiny przeszłoby, bo jego lista lektur niosła inne numery decyzji
    - jak w odpowiedzi, plus sprawdzenie, że identyfikator istnieje w fundamencie gałęzi — trzy formy identyfikatorów (numer decyzji, nazwa niezmiennika, hasło słownika) to większy skrypt czytający pliki fundamentu produktu; Mariusz: „c odpada: łapie przypadek, którego nie było”
    - stały blok bez `--fix`, dopisywany przez prowadzącego ręcznie — słaby punkt ręcznego dopisku dla wiersza bez wpisu; Mariusz: „prowadzący nie przepisuje ręcznie tego, co skrypt już ma”
  - Source: Mariusz przez doradcę dnia, 2026-11-29: „1 — a, z jedną zmianą. Skrypt, który i tak czyta tabelę ustaleń z zamrożonej kopii zadania, przy błędzie wypisuje gotowe brakujące linie bloku (numer wiersza — słowa wiersza z zadania), a z przełącznikiem --fix sam dopisuje je pod skopiowaną sekcją; prowadzący uzupełnia tylko identyfikator wpisu tam, gdzie wpis już stoi. Powód: wykonawca dostaje treść wiersza zawsze, nawet gdy prowadzący zapomni, a prowadzący nie przepisuje ręcznie tego, co skrypt już ma (taniej, a słaby punkt a — ręczny dopisek — znika dla wiersza bez wpisu). c odpada: łapie przypadek, którego nie było.”

### `task.md` lines 153-160 — Context, the lines on case 2


- Sprawa 2 — `task-cycle/plan/SKILL.md:114-116`: tabela planu *Foundation entries* wymienia „each row of *Settlements to record*, as its row number”, a kolumna *From* nazywa wiersz („Settlements to record, row 10”); `:153-154`: wpis, którego jeszcze nie ma, plan nazywa „by its row there”.
- Sprawa 2 — `task-cycle/plan/SKILL.md:121-124`: prowadzący kopiuje sekcję kawałka do zlecenia słowo w słowo, a agent planu nie otwiera (WAY-148), dlatego dopisek idzie obok skopiowanej sekcji, nie zamiast numeru.
- Sprawa 2 — reguła tekstowa, która każe nazywać wpisy na liście lektur identyfikatorem (`task-cycle/skill/planning.md:33-35`, od 28.10, commit 73699938), zawiodła w cyklu mechanizm-drabiny: lista niosła numery wierszy, choć wpisy już stały.
- Sprawa 2 — dziś żaden skrypt `task-cycle/` nie składa ani nie sprawdza zleceń kawałków (są `request_check.py`, `remarks_check.py`, `slice_size.py`, sprawdzenia ścieżek i plików).
- Sprawa 2 — w zleceniach słowo „row” pada też w innych znaczeniach („a row of the map's data”, „Row 4 — the English word `rung`…” w tabeli planu), stąd ryzyko fałszywych alarmów.
- Sprawa 2 — loop2 PR #183, cykl rana-i-opatrunek: cel kawałka 9 mówi „with the icon of „Opatrz” (row 10)” (`reports/executor-9-handoff.md:52`), zlecenie: „The plan is not yours to open” (`:14`); wiersz 10 to ustalenie, które trafia do danych, bez wpisu (`plan.md:20`); wykonawca (Haiku) wziął ikonę z danych, wynik zgodny z domysłu (`cycle.md:167`).
- Sprawa 2 — loop2 PR #184, cykl mechanizm-drabiny (`git -C the author's checkout of loop2 show d281c9b:docs/task-cycles/mechanizm-drabiny/...`): cel i lista lektur kawałka 5 odsyłają do „row 2 · row 3 · row 4 · row 5” (`reports/executor-5-handoff.md:33`, `:35`), choć wpisy D-464, D-465, hasło słownika `rung` i D-466 już stały; wykonawca nie znalazł wiersza 4 (`reports/executor-5-report.md:48`; `cycle.md:175-176`).
- Sprawa 2 — niesprawdzone (wskazanie z krytyki sprawy): podobne uwagi w cyklach skad-wiem-o-awarii (9.11), drobne-bledy-ekranow (17.11), cztery-usterki-recenzji (18.11).

### `task.md` lines 190-193 — Questions carried to cycle


## Questions carried to cycle

- Skrypt sprawdzający zlecenie kawałka (*To do* 2): znacznik bloku pod skopiowaną sekcją, forma jego linii, sposób, w jaki skrypt znajduje skopiowaną sekcję, oraz czy liczy zakresy („rows 2–4”) i „Row” wielką literą; ustalone przez dokument zostaje: blok pod sekcją, jedna linia na numer, linia liczy się, gdy niesie słowa wiersza (komórka *Settlement*), identyfikatora skrypt nie sprawdza, a `--fix` dopisuje tylko brakujące numery.
- Pierwsze słowo podpunktu rundy specu w *Review rounds* (*To do* 5): `spec` albo `findings` ze znacznikiem rodzaju; WAY-337 rozróżnia formy podpunktów po pierwszym słowie, a podpunkt rundy specu nie niesie pola sprzeczności.

### `task.md` lines 219-231 — Settlements to record


## Settlements to record

Candidates: 11 shown, 7 accepted — 2026-11-29

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Gdy skopiowana sekcja planu nazywa wiersz *Settlements to record* numerem, zlecenie niesie pod nią linię z numerem i słowami tego wiersza (z identyfikatorem wpisu, gdzie wpis stoi), a skrypt sprawdza to przed wysłaniem i z `--fix` sam dopisuje brakujące linie. | sentence of WAY-148 | *Questions to settle*, pytania o wiersz nazwany numerem i o rozpoznawanie numeru (ich *Not chosen*) | czy wykonawca dostaje słowa wiersza, czy sam identyfikator, i czy dopisek trzyma skrypt, czy pamięć prowadzącego |
| 2 | Uwaga, że zmiana zostawia część zdania wiążącego bez testu i bez pary przykładów, gdy baza albo krok fundamentu dawały tej części jedno z nich, jest Important bez względu na formę wpisu. | decision (nowa, zawęża WAY-364) | *Questions to settle*, pytanie o ocenę części zdania bez testu i bez pary (jego *Not chosen*); miejsce: Mariusz przez doradcę dnia, 2026-11-29: „przy 2 nowa decyzja (inne pytanie niż forma wpisu WAY-364 i niż rozjazd z fundamentem WAY-263; niesie realne ograniczenie — Important — więc zasługuje na wpis)”; nie wybrane: zdanie dopisane do WAY-364 — inne pytanie niż forma wpisu; zdanie dopisane do WAY-263 — rozciąga pytanie o rozjazd z fundamentem na coś, co rozjazdem nie jest | czy zdjęcie pary, której żaden test nie zastąpił, jest odstępstwem od formy, które WAY-364 każe ocenić jako Minor, jak ocenił recenzent w loop2 PR #179 |
| 3 | Runda przeglądu specu stoi w *Review rounds* jako runda rodzaju `spec`, bez pola sprzeczności z ustaleniami, a audyt bierze do Q1 tylko rundy po kodzie. | sentence of WAY-404 | *Questions to settle*, pytanie o zapis rund (jego *Not chosen*); Mariusz, 2026-11-29 | czy runda specu niesie znak sprzeczności i czy liczy się w Q1 |
| 4 | Listę skryptu formy zapisu (`task-cycle/record_form_check.py`), którą prowadzący uważa za błąd skryptu, obejmuje ta sama furtka co listę sprawdzenia uwag procesu. | sentence of WAY-295 | *To do* 5, trzeci punkt (brzmienie przyjęte 2026-11-28) | czy taka lista zatrzymuje archiwizację zapisu i czy cykl poprawia skrypt w tym samym cyklu |
| 5 | Mediany kosztu i łącznego czasu bramki nie łączą cykli różnych produktów: obraz serii, porównanie przed i po poprawce i wiersze wersji stoją dla nich osobno dla każdego repozytorium, a serie liczby uwag i pomiary mechanizmu zostają wspólne. | sentence of WAY-339 | *Questions to settle*, pytanie o koszt dwóch produktów (jego *Not chosen*) | czy rozbić wszystkie serie, czy tylko koszt i „Total time of the run” |
| 6 | Rekomendacje cotygodniowego audytu procesu są kompletem, który przed pokazaniem pierwszej przechodzi przez jednego krytyka, a `process-audit` wchodzi do *Scope* WAY-120. | sentence of WAY-120 | *Questions to settle*, pytanie o krytykę rekomendacji audytu (jego *Not chosen*) | czy rekomendacje audytu, pokazywane po jednej, są „a completed set for collective human review”, i czy krytyk idzie na komplet, czy na każdą osobno |
| 7 | Błąd sprawdzenia fundamentu widoczny także na bazie kawałka nie jest błędem kawałka, tak jak padający test. | sentence of WAY-136 | *To do* 1, pierwsze zdanie (brzmienie przyjęte 2026-11-28) | czy błąd cytatu po wcześniejszym kawałku liczy się jako nieudane sprawdzenie bieżącego kawałka i daje mu powtórkę na mocniejszym modelu |

### `plan.md` lines 507-522 — Choices, the rows of the check of a handoff


## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| Eight slices in the order: the index, the four skill sentences, the check of a handoff, the count's reading of the spec round, the template and the spec texts, the check of the record, the cost by repository, the gate total by repository | the sentences of *To do* 1, 3 and 7 each with the code of their item — they change no code, and a slice of the four passages alone is judged by comparing them with the task | none in the result; a slice's agent reads a passage it could have read with another slice |
| The sentence of *To do* 3 in `task-cycle/review/SKILL.md` ends with the identifier of row 2's decision in parentheses, after the task's words, and the other three passages stand as the task gives them | the sentence with no identifier — the paragraph it joins names a decision after every grading rule, so a reviewer would not find the reason of this one | a finding that the passage departs from the task's words; the fix removes one parenthesis |
| The check of a handoff is `task-cycle/handoff_rows_check.py HANDOFF TASK [--fix]`, of the kind `check`, its `--fix` rewriting only the handoff it is given, which lies in the ignored `.runs/`; with `--fix` it ends with 0 once it has written the lines | a mode of `task-cycle/request_check.py` or of `slice_size.py` — they read other files for other rules; the kind `repository-changer` — the handoff is no file of the repository's tree | a rename of the script and of its mention in `planning.md` |
| The copied section runs from the first line `### Slice ` to the block's marker, the next heading of level 1 to 3 or the end of the file; the block is the marker line `Rows of the task's *Settlements to record* that the section above names:` and one item `- row <n> — <the cell Settlement>` per number, with ` — <identifier>` after the words where the entry stands | a block marked by a heading — a heading of level 1 to 3 would end the section, and the handoff's own headings are the orchestrator's; a line that holds the identifier before the words — the words, which stand always, would not open every line alike | a change of the marker or of the line's form in the script, its test and `planning.md` |
| A row number is every number after the word `row` or `rows` in any case, with the numbers joined to it by `,`, `and`, `or`, `·` and the ranges `<a>-<b>` and `<a>–<b>`, each number counting only where it is a row of the table | only the first number after the word — "rows 2, 3 and 5" would carry one line of three; `Row` with a capital left out — a sentence that opens with it names a row as well | a false alarm on a "row" in another meaning that is followed by a number of a row, which `--fix` answers with one line the agent does not need; a row missed in a joining the script does not read |
| The round of the review of the spec is a sub-item of a third form that opens with the word `spec`, ``spec `reports/spec-findings.md`: …``, with no field of contradiction, a `spec` sub-item that carries one being in no form | the word `findings` with a mark of the kind — WAY-337 tells the forms of a sub-item by their first word, and a `findings` sub-item with no mark of contradiction would read as a round that lacks its mark | the sentence of row 3, the reader, the template and the two spec texts change together; a cycle written in the rejected form gives Q1 `unknown` |
| The spec round counts in *Fix rounds* and in the share of the cost in fix rounds, through `review_rounds`, and Q1 leaves it out | a spec round apart from the fix rounds — the task settles that it enters the share of the cost | the number of fix rounds of a cycle with a spec review is one higher than a reader expects; the audit shows it in *Cost* |
| `task-cycle/record_form_check.py RECORD` takes the record's directory, as `remarks_check.py` does, and checks the item *Review rounds* alone, with `read_rounds` and the reason `read_contradiction` gives for a `findings` sub-item with no mark | the file `cycle.md` as the argument — the orchestrator runs both checks on the same directory, on the original and on the copy; a check of *Discarded attempt* as well — the task rejects it | a change of the argument in the script and in `task-cycle/skill/SKILL.md` |
| `foundations/part_map.md` names `process-audit` in the *Depends on* of `task-cycle`, by the slice that adds the script, since the task's *To do* 5 has the script of `task-cycle` read with the reader of `process-audit/record_items.py` | the reader moved into a module of `task-cycle` that `record_items.py` imports — it moves code of a trust boundary of `process-audit` out of it and changes the part map's trust boundary; the script placed in `process-audit` — against the path the task gives | where the human holds the dependency not allowed, it goes to the human as `elements/part-map/template.md` ("Allowed dependencies") gives, and the reader moves in a task of its own |
| The way out of WAY-295 for a listing of the check of the record reaches the request through `task-cycle/skill/request_template.md` (item 10, *Checks*, the row of the variants) and the record's template, in slice 6 | the skill alone — its step 3 sends the orchestrator to item 10 of the template, which would name only the remarks check | a passage of the request's template that the return step would have corrected |
| The cost of a series of the cost stands apart for each repository with a first column *Repository* in the image, the comparison and the rows per version, the repositories in the order of their keys; a repository's row of a version is set against the same repository's row of the previous version of the series, `unknown` where that version has none | the previous version of the series that holds cycles of the repository — it reads "the previous version of its series" of WAY-417 in a way the log does not settle, and the rows of the directories of the gate times already compare with the version just before | many rows per version give Q3 `unknown`, while the image and the comparison before and after a fix give their answers; changing the rule is one function and a sentence of WAY-417 |
| The total time of the gate stands once for each repository as the measure `Total time of the run (<repository>)`, the totals first and then the directories, which keep one row each | a column *Repository* in the tables of the gate times — every directory row would carry a repository that its name already tells | a change of the label in the script, its tests and the text of the audit |

## The foundation entries and files by address (current ranges hold)

Read each entry whole, from its heading to the next heading; the ranges below are in the worktree as it stands at the slice's base. The foundation step wrote the entries of the task's *Settlements to record* into `foundations/decisions.md`: row 1 into WAY-148, row 2 into the new decision WAY-419, row 3 into WAY-404, row 4 into WAY-295 (and a correction in WAY-287), row 5 into WAY-339, row 6 into WAY-120, row 7 into WAY-136; the ranges below are the current ones where they differ from the plan's.

- `task-cycle/tracked_private_paths_check.py`
- `task-cycle/slice_size.py:1-120`
- `task-cycle/plan/SKILL.md:114-160`
- `foundations/decisions.md:6531-6658` WAY-148
- `foundations/decisions.md:3054-3153` WAY-344
- `foundations/decisions.md:11505-11552` WAY-385
- `foundations/decisions.md:11553-11573` WAY-386
- `foundations/decisions.md:11738-11764` WAY-394
- `foundations/invariants.md:86-95` tracked-file-private-paths
- `foundations/invariants.md:126-135` script-imports
- `foundations/invariants.md:451-480` ruff-blocking-rules, formatter-layout, function-and-file-size
- `foundations/part_map.md:105-117` task-cycle
- `guidelines/coding.md`
- `guidelines/coding-check.md`
- `guidelines/testing.md`

## What the orchestrator adds

- The foundation step's report names two things the slices pick up: WAY-404's *Verification* tests clause says "no sub-item in neither form", which counts two forms — the slice that writes tests for the `spec` form updates it to "in none of its forms" (slice 4); WAY-337's *Rationale* stands stale and is left to the return step.

## Return

Return under the cycle's file-transfer contract: your status, your commits, a one-line check result naming what failed or did not run, and the report's path. The report holds each check you ran with its command and exit code, for each failing test its result on the slice's base, **Unread material** (each file or passage this handoff names that you did not read whole, or `none`), **Searches not found or unclear** (`none` where nothing), your own-work check (the requirement most likely not met, the check and its result), and the line on working copies.

## Working copies

An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own
directly under the ignored `.runs/` of the task's worktree, the directory its handoff names; never
in the system's temporary directory, in the scratch directory of a session or in the main checkout
of the repository. In a product, a worktree or checkout made to run checks gets its `.the-way`
populated, and the dependencies those checks need installed as the product's own rules give,
before they run; otherwise they fail for that reason. The screenshot that a screenshot tool, such as the Playwright server, saves by
itself under its session's directory is moved into the agent's directory and the original removed,
except a screenshot that is shown to the human: that one goes where `task-cycle/change/ui_check.md`
says, to the place the product's foundation settles for screenshots, and into the agent's directory
only where no such place is settled. The files that a product's own tools and tests make by
themselves are no working copy of the agent and stay outside this rule. Before the agent returns,
each time it returns, it removes its copy — a worktree with `git worktree remove --force`, then
`git worktree prune` — keeps in `reports/` beside its report what the report needs, the input and
command of a probe that shows a finding among them, and states in
the report where each copy stood and that it was removed. Where a removal fails, the agent finishes
all the same and names in the report the remainder, with its full path and the reason it stayed. It
removes a copy, as any directory, by its path written out in full in the command, never through a
shell variable: an empty variable turns the removal on the directory the shell stands in.
