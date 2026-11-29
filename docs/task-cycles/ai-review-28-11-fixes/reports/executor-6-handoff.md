# Handoff — executor of slice 6

You are the executor of one slice of a task cycle of the-way. The person who requested this cycle has delegated intermediate choices to the orchestrator; you never ask a human. Send every question to the orchestrator in your report. No answer of the orchestrator is a human's approval.

## Where you work

- Worktree: `the worktree's root` (the-way itself, branch `task/ai-review-28-11-fixes`, target branch `foundations`). Work from its root and read every file from this worktree.
- The slice's base: `392f02f0`. The slice's range starts there.
- Your directory for working copies: `.runs/executor-6/` of that worktree.
- Your report: `.runs/task-cycles/ai-review-28-11-fixes/reports/executor-6-report.md`. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it); write it there.
- The files in `.runs/task-cycles/ai-review-28-11-fixes/` other than those this handoff names (`cycle.md`, other agents' handoffs, reports and findings, `plan.md`, `task.md`) are not yours to read; the passages you need are copied below.

## Method and boundary

- Method: `task-cycle/change/SKILL.md` (`make-change`) in the worktree, variant "a slice, or the retry of a slice". Read it whole; read a file it names (`task-cycle/change/slice.md`, `fix.md`, the guideline files) when the step that names it comes.
- Boundary: this slice only; commit by path; run the slice's *Checks* (never the gate) and return before any review. The plan is not yours to open; its section below is what you make.
- The handoff lists no failing test: you measure each test that fails for you on your slice's base (`task-cycle/change/slice.md`).
- Answers of step 4: trust boundary: yes — the part map names `process-audit/audit_count.py`, `record_items.py`, `problem_register.py`, `record_reading.py` and `audit_shared.py` as a trust boundary; irreversible operation: no.
- The slice's *Risk* below says whether this slice changes such a file; where it does, handle crafted input (lines of a record of another repository are untrusted) in the code and, as reviewer, check it.

## The slice's section of the plan (copied word for word)


### Slice 6 — the check of the form of the record's rounds, and its run beside the remarks check

- **Goal:** a new script `task-cycle/record_form_check.py`, run as
  `python -B task-cycle/record_form_check.py RECORD`, of the kind `check`, with its test
  `task-cycle/test_record_form_check.py`. RECORD is the directory of a cycle's record, the original
  `.runs/task-cycles/<task-slug>` or its copy `docs/task-cycles/<task-slug>`, as
  `task-cycle/remarks_check.py` takes it; the script reads its `cycle.md` and the item *Review
  rounds* with the reader the count uses, `read_rounds` of `process-audit/record_items.py`, on the
  lines and the fence flags of `remarks_check.fenced_flags`, and judges the item as the count
  judges it: exit code 1 and the reason the reader gives where it gives none of the sub-items, and
  exit code 1 and the reason `read_contradiction` gives for it where a sub-item of the form
  `findings` carries no mark of contradiction; exit code 0 where the item reads `none` or every
  sub-item is in a form and each `findings` sub-item has its mark, a spec round needing none; exit
  code 2 with `Error: <message>` for a wrong call or a RECORD with no `cycle.md`, naming it
  (WAY-344); a missing item *Review rounds*, whose presence the script checks, is exit code 1 with
  the reader's reason. It checks no other item. It imports `process-audit/record_items.py` as
  `process-audit/audit_count.py` imports `task-cycle/remarks_check.py`, through `sys.path`; for
  that, `foundations/part_map.md` names `process-audit` in the *Depends on* of `task-cycle`, and the
  commit that writes it names its source, the task's *To do* 5 and its answer on the record of the
  rounds, as `elements/part-map/template.md` ("Allowed dependencies") gives. Its docstring gives
  the run and each exit code. The test, a files test, starts from the failing cases, written out by
  hand: an item in its form gives 0; an item `see the sub-items`, `none` with sub-items, text beside
  the sub-items, a sub-item in no form, a findings file named twice and a `findings` sub-item with
  no mark each give 1 with the count's reason; a spec round with no mark gives 0; a record with no
  item gives 1; a RECORD with no `cycle.md` gives 2. In `task-cycle/skill/SKILL.md`: "The process
  remarks check" (about lines 818-856) has the orchestrator run this script beside
  `remarks_check.py`, on the original and on the copy, and fix the record until it exits 0, a
  listing it holds an error of the script taking the same way out as a listing of the remarks
  check (WAY-295, *Settlements to record* row 4); "The record before it is committed" (about lines
  858-941) runs it where steps 1, 6 and 7 run the remarks check and records its last run beside
  the others. `task-cycle/skill/request_template.md`: item 10 of the kinds (about lines 333-336),
  the paragraph of *Checks* (about line 510) and the row of a remarks listing held wrong among the
  variants (about line 578) take a listing of `record_form_check.py` held wrong beside that of the
  remarks check. `task-cycle/record_template.md`, the sub-item of the orchestrator in *Process
  remarks on the-way* (about line 254), names a listing of `task-cycle/record_form_check.py` held
  wrong beside one of `task-cycle/remarks_check.py`.
- **Change:** `task-cycle/record_form_check.py` · `task-cycle/test_record_form_check.py` ·
  `task-cycle/skill/SKILL.md` · `task-cycle/skill/request_template.md` ·
  `task-cycle/record_template.md` · `foundations/part_map.md`
- **Read:** `.runs/task-cycles/ai-review-28-11-fixes/task.md:65-74` To do, item 5 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:117-125` Questions to settle, the question on
  the record of the rounds · `.runs/task-cycles/ai-review-28-11-fixes/task.md:173-179` Context, the
  lines on case 5 · `.runs/task-cycles/ai-review-28-11-fixes/task.md:219-231` Settlements to record
  · `.runs/task-cycles/ai-review-28-11-fixes/plan.md:507-522` Choices, the rows of the round of the
  spec and of the check of the record · `process-audit/record_items.py` ·
  `task-cycle/remarks_check.py:1-140` · `task-cycle/tracked_private_paths_check.py` ·
  `elements/part-map/template.md:88-125` · `foundations/glossary.md:37-41` dependency of a part ·
  `foundations/part_map.md:105-144` task-cycle, foundation-review, process-audit ·
  `foundations/decisions.md:2624-2680` WAY-44 · `foundations/decisions.md:8169-8229` WAY-294 ·
  `foundations/decisions.md:8230-8262` WAY-295 · *Settlements to record* row 4, the sentence the
  foundation step wrote into WAY-295 · `foundations/decisions.md:7925-8054` WAY-287 ·
  `foundations/decisions.md:8772-8834` WAY-337 · `foundations/decisions.md:9026-9077` WAY-404 ·
  `foundations/decisions.md:3043-3142` WAY-344 · `foundations/decisions.md:11378-11425` WAY-385 ·
  `foundations/decisions.md:11426-11446` WAY-386 · `foundations/decisions.md:11611-11637` WAY-394
  · `foundations/invariants.md:371-380` cross-part-imports · `foundations/invariants.md:126-135`
  script-imports · `foundations/invariants.md:451-480` ruff-blocking-rules, formatter-layout,
  function-and-file-size · `guidelines/coding.md` · `guidelines/coding-check.md` ·
  `guidelines/testing.md`
- **Model:** same — six files across three processes (a new script with its reader import, three process texts and the part map), 107k tokens of reading
- **Risk:** none
- **Checks:** the new tests first fail on the base and then pass:
  `python -B -m unittest discover -s task-cycle -p "test_record_form_check.py"`;
  `python -B gate/run_tests.py elements/part-map` (the invariant `cross-part-imports`);
  `python -B gate/run_tests.py task-cycle`; `python -B gate/run_tests.py process-audit`;
  `python -B gate/run_tests.py agent-instructions`; `python -B gate/run_tests.py product-guidelines`;
  `python -B elements/common/foundation_check.py`
- **Depends on:** Slice 4 · Slice 5

Rows of the task's *Settlements to record* that the section above names:
- row 4 — Listę skryptu formy zapisu (`task-cycle/record_form_check.py`), którą prowadzący uważa za błąd skryptu, obejmuje ta sama furtka co listę sprawdzenia uwag procesu. — WAY-295


## Passages of the task and the plan that the section's *Read* names (copied word for word)

### `task.md` lines 65-74 — To do, item 5


5. **Zapis rund przeglądu, których audyt nie umie odczytać (audyt procesu 28.11).**
   - `task-cycle/record_template.md`, punkt *Review rounds* (ok. linii 63–83), mówi wprost:
     - rundę poprawki czerwonej bramki albo czerwonego CI zapisuje się w pierwszej formie: jej błędy idą do pliku uwag `reports/<…>-findings.md`, który dostają agent poprawki i recenzent poprawki;
     - korektę po uwagach człowieka zapisuje się w pierwszej formie z plikiem uwag człowieka: ``findings `reports/correction-<n>-remarks.md`, contradiction <yes | no>: …``;
     - rundę przeglądu specu (poprawka specu po `FAIL` i przegląd tej poprawki) zapisuje się jako rundę oznaczoną rodzajem `spec`, z plikiem uwag `reports/spec-findings.md` i bez pola sprzeczności z ustaleniami;
     - jeden podpunkt nazywa jeden plik uwag; po dwukropku punktu nie stoi nic poza `none`, a `none` nie ma podpunktów.
   - `task-cycle/skill/spec_review.md` (i `task-cycle/spec/SKILL.md`, gdzie opisuje przegląd): przy `FAIL` uwagi przeglądu specu idą do pliku `reports/spec-findings.md`, który wiadomość podaje projektantowi poprawiającemu spec i recenzentowi tej poprawki, tak że WAY-337 bez zmiany przypina tę rundę do jej wywołań.
   - Liczenie audytu (`process-audit/record_items.py` i moduły, które czytają *Review rounds*): runda `spec` wlicza się do udziału kosztu poprawek, a do odpowiedzi Q1 (sprzeczność wykryta dopiero po kodzie) audyt bierze tylko rundy przeglądów kodu.
   - Nowy skrypt `task-cycle/record_form_check.py`, nie tryb `remarks_check.py`: czyta *Review rounds* z `cycle.md` czytnikiem, którego używa liczenie audytu (`process-audit/record_items.py`, z kreską sprzeczności), i kończy się błędem z tym powodem, jaki podałoby liczenie; z testem w `task-cycle/`.
   - `task-cycle/skill/SKILL.md`, sekcja „## The process remarks check” (ok. linii 818): prowadzący puszcza ten skrypt obok `remarks_check.py`, na oryginale i na kopii zapisu, z tą samą furtką co przy liście, którą prowadzący uważa za błąd skryptu (ok. linii 846–856, WAY-295).

### `task.md` lines 117-125 — Questions to settle, the question on the record of the rounds


- Jak zapis cyklu ma opisywać rundy, których audyt dziś nie umie odczytać, i co ma to pilnować?
  - Answer: szablon zapisu mówi wprost, jak zapisać rundę czerwonej bramki albo CI, korektę po uwagach człowieka, rundę przeglądu specu i jak wygląda forma punktu; nowy skrypt `task-cycle/record_form_check.py` czyta *Review rounds* czytnikiem liczenia i prowadzący puszcza go obok `remarks_check.py`. Runda przeglądu specu wchodzi do *Review rounds* jako runda oznaczona rodzajem `spec`, z plikiem uwag `reports/spec-findings.md` podawanym w wiadomości do projektanta i recenzenta poprawki, tak że WAY-337 liczy ją bez zmiany; pola sprzeczności z ustaleniami nie ma, a audyt bierze do Q1 tylko rundy po kodzie (odpowiedź z 2026-11-29, która zastępuje „przegląd specu nie jest rundą *Review rounds*” z 2026-11-28).
  - Not chosen:
    - przegląd specu poza *Review rounds* i zawężenie WAY-337 do rund przeglądu kodu (odpowiedź z 2026-11-28 z dopisanym zawężeniem) — audyt po cichu nie widzi kosztu poprawek specu i nawet nie mówi, że go nie mierzy; Mariusz: „pomiar gorszy niż dziś, a w the way nic nie ma się pogarszać”
    - runda specu w pierwszej formie, zawsze z `contradiction no` — jedno pole o dwóch znaczeniach: w rundzie specu „nie po kodzie”, w pozostałych „nie było sprzeczności”
    - trzecia forma podpunktu „fix `reports/<raport poprawki>.md`” — raport poprawki pisze agent poprawki, nie dostaje go, więc udział kosztu dalej `unknown`; przegląd specu w niej zafałszowałby Q1
    - sprawdzanie także *Discarded attempt* — od wejścia formy ani jednego nieczytelnego
    - tryb `remarks_check.py` zamiast osobnego skryptu — `process-audit/record_items.py:39` importuje `remarks_check`, wyszedłby import w kółko
  - Source: Mariusz, 2026-11-28, audyt procesu (po krytyce świeżym agentem): brzmienie przyjęte (notatka zadania, 2026-11-28); runda specu — Mariusz przez doradcę dnia, 2026-11-29: „2 — b, ze zmianą, która usuwa jego słaby punkt. Runda przeglądu specu wchodzi do Review rounds jako runda oznaczona rodzajem (spec), z plikiem uwag reports/spec-findings.md podawanym w wiadomości do projektanta i recenzenta poprawki — tak WAY-337 liczy ją bez zmiany. Pole sprzeczności z ustaleniami w rundzie specu nie występuje, a audyt bierze do Q1 tylko rundy po kodzie — jedno pole ma jedno znaczenie. Powód: to nowy fakt wobec odpowiedzi z 28.11 (wtedy nie było na stole WAY-337); a sprawiłby, że audyt po cichu nie widzi kosztu poprawek specu i nawet nie mówi, że go nie mierzy — pomiar gorszy niż dziś, a w the way nic nie ma się pogarszać. Koszt b mały (spec w 1 z 36 cykli), wycofanie tanie. Jeśli rodzaj rundy wymaga zdania w WAY-404 albo szablonie zapisu cyklu — dopisz to do Settlements to record.”

### `task.md` lines 173-179 — Context, the lines on case 5


- Sprawa 5 — z 36 zapisów od wejścia obecnych form (ab2c8c80, na `foundations` od 16.11) 7 audyt czyta jako `unknown` w *Review rounds*: 4 × korekta po uwagach człowieka, 2 × poprawka czerwonej bramki albo CI bez pliku uwag, 1 × przegląd specu, 3 × pomyłka wobec formy (`Review rounds: see the sub-items`, `none` z podpunktami, tekst obok podpunktów); niektóre zapisy mają kilka przyczyn (pomiar krytyka z audytu 28.11, wszystkie zapisy obu repozytoriów, czytnik `record_items.read_rounds`).
- Sprawa 5 — przykłady: loop2 `katalog-map` (25.11; `- Review rounds: see the sub-items`, `- findings gate failure, contradiction no: …`), loop2 `wyposazenie-postaci` (26.11; `- Review rounds: none` z podpunktami), loop2 `model-czynnosci-i-przedmiotow` (21.11; przegląd specu bez pliku uwag), the-way `small-fixes-from-ai-review-and-audit` (21.11; ``- findings: the human's remarks `reports/correction-1-remarks.md` …``).
- Sprawa 5 — skutek: udział kosztu w rundach poprawek `unknown`, a `contradiction yes` z takiego punktu nie liczy się w Q1 audytu (Q1 pyta o sprzeczność wykrytą dopiero po kodzie, dlatego runda specu nie niesie znaku sprzeczności).
- Sprawa 5 — udział kosztu przypina rundę po pliku uwag, który podały co najmniej dwa wywołania agentów — poprawka i jej przegląd (`process-audit/record_reading.py:737-742`, WAY-337); dlatego bez nowej formy, tylko z plikiem uwag.
- Sprawa 5 — `task-cycle/skill/correction.md:44-45` daje recenzentowi korekty plik uwag człowieka zamiast pliku uwag przeglądu.
- Sprawa 5 — działająca droga dla czerwonego CI: the-way `ci-replaces-local-final-gate`, `reports/ci-windows-findings.md` dany poprawce i jej przeglądowi.
- Sprawa 5 — żaden z trzech zmienianych plików nie zaczyna nowej serii liczby uwag w audycie (te zaczynają zmiany w `task-cycle/change`, `plan`, `review`, `spec` i `agent-types/the-way-stage.md`).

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

### `plan.md` lines 507-522 — Choices, the rows of the round of the spec and of the check of the record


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

- `process-audit/record_items.py`
- `task-cycle/remarks_check.py:1-140`
- `task-cycle/tracked_private_paths_check.py`
- `elements/part-map/template.md:88-125`
- `foundations/glossary.md:37-41` dependency of a part
- `foundations/part_map.md:105-144` task-cycle, foundation-review, process-audit
- `foundations/decisions.md:2635-2691` WAY-44
- `foundations/decisions.md:8258-8318` WAY-294
- `foundations/decisions.md:8319-8360` WAY-295
- `foundations/decisions.md:8013-8143` WAY-287
- `foundations/decisions.md:8870-8932` WAY-337
- `foundations/decisions.md:9135-9205` WAY-404
- `foundations/decisions.md:3054-3153` WAY-344
- `foundations/decisions.md:11506-11553` WAY-385
- `foundations/decisions.md:11554-11574` WAY-386
- `foundations/decisions.md:11739-11765` WAY-394
- `foundations/invariants.md:371-380` cross-part-imports
- `foundations/invariants.md:126-135` script-imports
- `foundations/invariants.md:451-480` ruff-blocking-rules, formatter-layout, function-and-file-size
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
