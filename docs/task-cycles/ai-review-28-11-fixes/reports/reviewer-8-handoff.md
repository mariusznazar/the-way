# Handoff — reviewer of slice 8

You are the reviewer of one slice of a task cycle of the-way. The person who requested this cycle has delegated intermediate choices to the orchestrator; you never ask a human. Send every question to the orchestrator in your report. No answer of the orchestrator is a human's approval.

## Where you work

- Worktree: `the worktree's root` (the-way itself, branch `task/ai-review-28-11-fixes`, target branch `foundations`). Work from its root and read every file from this worktree.
- The slice's base: `6b0588ef`. The slice's range starts there.
- Your directory for working copies: `.runs/reviewer-8/` of that worktree.
- Your report: `.runs/task-cycles/ai-review-28-11-fixes/reports/reviewer-8-report.md`. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it); write it there.
- The files in `.runs/task-cycles/ai-review-28-11-fixes/` other than those this handoff names (`cycle.md`, other agents' handoffs, reports and findings, `plan.md`, `task.md`) are not yours to read; the passages you need are copied below.

## Method and boundary

- Method: `task-cycle/review/SKILL.md` (`review-change`) in the worktree, read whole; read a file it names when the step that names it comes. Review the range from the slice's base to its head, and the executor's report, against the slice's section and its *Read* below.
- Answers of step 4: trust boundary: yes — the part map names `process-audit/audit_count.py`, `record_items.py`, `problem_register.py`, `record_reading.py` and `audit_shared.py` as a trust boundary; irreversible operation: no.
- The slice's *Risk* below says whether this slice changes such a file; where it does, handle crafted input (lines of a record of another repository are untrusted) in the code and, as reviewer, check it.

## The slice's section of the plan (copied word for word)


### Slice 8 — the total time of the gate stands apart for each repository

- **Goal:** in each series of the gate times of *Measure versions*, the measure "Total time of the
  run" stands once for each repository whose runs the group holds, named
  `Total time of the run (<repository>)`, in the image of the series, in the comparison before and
  after each fix and in the rows per version, as the plan's *Choices* settle the form: the totals
  first, in the order of the repositories' keys, then the directories, each directory keeping its
  one row as today; each total takes only the runs of its repository's cycles, and its fall is set
  against the same repository's total — of the side before in a comparison, of the previous version
  of the series in the rows, `unknown` with its reason where that has no run compared. The
  comparison of an issue stands where runs compared stand on both sides of the total of at least
  one repository, and only the runs that WAY-350 compares enter a median, as today. The series of
  the mechanism measures, the count of remarks and the cost do not change. `gate_values`,
  `gate_image` and `gate_comparison` in `process-audit/series_summary.py`, `gate_rows` in
  `process-audit/version_analysis.py` and the text of the gate series in
  `process-audit/audit_report.py` carry it; the size rule stands as for slice 7. The docstring of
  `process-audit/audit_count.py` (the paragraph on the measure versions, about lines 196-214, changed by search within the lines *Read* names of the file) and
  `process-audit/SKILL.md` step 3 point 4 (the paragraph on the series of *Measure versions*) say
  that the total stands for each repository. The tests start from the failing ones, in
  `process-audit/test_process_versions.py` and `process-audit/test_series_summary.py`, with the
  times written out by hand: runs of two repositories in one series give a total for each, with
  its own number and median, beside the directories; a comparison gives each repository's total
  with its fall; a repository whose runs stand on one side only gives its total with `unknown`
  for its fall; a version row of a repository whose total the previous version lacks gives
  `unknown`. A test that holds the sentence the foundation step added to WAY-339 carries a line
  `decision:` that quotes it; an existing test whose expected table changes names its cause, the
  task's *To do* 6.
- **Change:** `process-audit/series_summary.py` · `process-audit/version_analysis.py` ·
  `process-audit/audit_report.py` · `process-audit/audit_count.py` · `process-audit/SKILL.md` ·
  `process-audit/test_process_versions.py` · `process-audit/test_series_summary.py`
- **Read:** `.runs/task-cycles/ai-review-28-11-fixes/task.md:75-78` To do, item 6 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:126-131` Questions to settle, the question on
  the cost of two products · `.runs/task-cycles/ai-review-28-11-fixes/task.md:180-183` Context, the
  lines on case 6 · `.runs/task-cycles/ai-review-28-11-fixes/task.md:219-231` Settlements to record
  · `.runs/task-cycles/ai-review-28-11-fixes/plan.md:507-522` Choices, the rows of the cost and
  the gate time by repository · `process-audit/record_reading.py:182-223` ·
  `process-audit/audit_count.py:111-214` ·
  `foundations/decisions.md:8835-8988` WAY-339 · *Settlements to record* row 5, the sentence the
  foundation step wrote into WAY-339 · `foundations/decisions.md:8989-9025` WAY-350 ·
  `foundations/decisions.md:9225-9269` WAY-417 · `foundations/decisions.md:766-837` WAY-12 ·
  `foundations/decisions.md:2681-2714` WAY-48 · `foundations/decisions.md:11378-11425` WAY-385 ·
  `foundations/decisions.md:11447-11468` WAY-387 · `foundations/decisions.md:11534-11552` WAY-391
  · `foundations/decisions.md:11611-11637` WAY-394 · `foundations/invariants.md:421-430`
  audit-series-script-paths · `foundations/invariants.md:561-570` audit-count-refuses-record-links
  · `foundations/invariants.md:451-480` ruff-blocking-rules, formatter-layout,
  function-and-file-size · `foundations/part_map.md:129-144` process-audit · `guidelines/coding.md`
  · `guidelines/coding-measuring-report.md` · `guidelines/coding-shared-module.md` ·
  `guidelines/testing.md`
- **Model:** same — the change runs through five modules of the audit's series logic and its tables, which is a change across many parts, and the Q3 and the order of the repositories are easy to get subtly wrong
- **Risk:** trust boundary — `process-audit/audit_count.py`
- **Checks:** the new tests first fail on the base and then pass:
  `python -B -m unittest discover -s process-audit -p "test_process_versions.py"` and
  `python -B -m unittest discover -s process-audit -p "test_series_summary.py"`;
  `python -B gate/run_tests.py process-audit`; `python -B gate/run_tests.py agent-instructions`;
  `python -B elements/common/foundation_check.py`
- **Depends on:** Slice 7

Rows of the task's *Settlements to record* that the section above names:
- row 5 — Mediany kosztu i łącznego czasu bramki nie łączą cykli różnych produktów: obraz serii, porównanie przed i po poprawce i wiersze wersji stoją dla nich osobno dla każdego repozytorium, a serie liczby uwag i pomiary mechanizmu zostają wspólne. — WAY-339


## Passages of the task and the plan that the section's *Read* names (copied word for word)

### `task.md` lines 75-78 — To do, item 6


6. **Koszt i łączny czas bramki w audycie osobno dla każdego produktu (audyt procesu 28.11).**
   - `process-audit/audit_count.py` i moduły, które składają sekcje *Process versions* i *Measure versions*: w seriach kosztu obraz serii, porównanie przed i po poprawce i wiersze wersji stoją osobno dla każdego repozytorium; w seriach czasów bramki to samo dla miary „Total time of the run”; serie liczby uwag i pomiary mechanizmu zostają wspólne.
   - WAY-339: dopisane zdanie, że mediany kosztu i łącznego czasu bramki nie łączą cykli różnych produktów (*Settlements to record*, wiersz 5).
   - `process-audit/SKILL.md`, krok 3, punkt 4: audyt pokazuje te wiersze osobno dla każdego repozytorium.

### `task.md` lines 126-131 — Questions to settle, the question on the cost of two products


- Jak audyt ma pokazywać koszt i łączny czas bramki, gdy liczy cykle dwóch produktów o kosztach różnych mniej więcej siedmiokrotnie?
  - Answer: w seriach kosztu i w mierze „Total time of the run” osobno dla każdego repozytorium — obraz serii, porównanie przed i po poprawce i wiersze wersji; serie liczby uwag i pomiary mechanizmu zostają wspólne.
  - Not chosen:
    - rozbicie wszystkich serii, także liczby uwag i pomiarów mechanizmu — 22 z 56 serii liczby uwag mają jeden cykl, rozbicie nic nie wnosi
    - osobne przebiegi liczenia dla każdego produktu istniejącą opcją `--repository` z drugim plikiem lokalizacji — bez kodu, ale problemy rejestru z drugiego produktu wypadają jako „cycle not read”, a w nocy dochodzą dwa przebiegi
  - Source: Mariusz, 2026-11-28, audyt procesu (po krytyce świeżym agentem): zakres przyjęty, brzmienie do doprecyzowania (notatka zadania, 2026-11-28).

### `task.md` lines 180-183 — Context, the lines on case 6


- Sprawa 6 — liczenie z 28.11, seria kosztu 7: po poprawce `fad52af3` mediana łączna 31.83 → 46.54 USD (Q3 `no`), a osobno loop2 84.08 → 73.26 (8 i 9 cykli) i the-way 15.55 → 10.47 (5 i 4 cykle); po `80006b25` łącznie `no`, loop2 `no`, the-way `yes`; dwa takie przypadki na 18 porównań w serii.
- Sprawa 6 — przyczyną nie jest przesunięcie proporcji (8:5 → 9:4), tylko dwie grupy kosztów różne mniej więcej siedmiokrotnie (w tym tygodniu loop2 33–155 USD, the-way 8–45 USD): mediana łączna leży między nimi i przeskakuje od jednego cyklu.
- Sprawa 6 — „Total time of the run” w serii czasów bramki 10 łączy 2 przebiegi bramki loop2 i 2 przebiegi bramki the-way, które sprawdzają inne katalogi; czasy katalogów są już osobne z samej nazwy.
- Sprawa 6 — granica tego, co rozbicie da: w samym loop2 cykle kosztują od ok. 3 do 209 USD, więc wielkość zadania dalej rusza medianą; po rozbiciu każda strona porównania ma 4–9 cykli.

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

### `plan.md` lines 507-522 — Choices, the rows of the cost and the gate time by repository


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

- `process-audit/record_reading.py:182-223`
- `process-audit/audit_count.py:111-214`
- `foundations/decisions.md:8933-9097` WAY-339
- `foundations/decisions.md:9098-9134` WAY-350
- `foundations/decisions.md:9353-9397` WAY-417
- `foundations/decisions.md:766-837` WAY-12
- `foundations/decisions.md:2692-2725` WAY-48
- `foundations/decisions.md:11506-11553` WAY-385
- `foundations/decisions.md:11575-11596` WAY-387
- `foundations/decisions.md:11662-11680` WAY-391
- `foundations/decisions.md:11739-11765` WAY-394
- `foundations/invariants.md:421-430` audit-series-script-paths
- `foundations/invariants.md:561-570` audit-count-refuses-record-links
- `foundations/invariants.md:451-480` ruff-blocking-rules, formatter-layout, function-and-file-size
- `foundations/part_map.md:129-144` process-audit
- `guidelines/coding.md`
- `guidelines/coding-measuring-report.md`
- `guidelines/coding-shared-module.md`
- `guidelines/testing.md`

## What the orchestrator adds

- The foundation step's report names two things the slices pick up: WAY-404's *Verification* tests clause says "no sub-item in neither form", which counts two forms — the slice that writes tests for the `spec` form updates it to "in none of its forms" (slice 4); WAY-337's *Rationale* stands stale and is left to the return step.

## The range and the executor's work

- Range to review: `6b0588ef..26756f33` (one commit, `26756f33`), in the worktree. The executor's report is
  `.runs/task-cycles/ai-review-28-11-fixes/reports/executor-8-report.md`; read it. Write your report to
  `.runs/task-cycles/ai-review-28-11-fixes/reports/reviewer-8-report.md`; its first line is `PASS <sha>` or
  `FAIL <sha>` as `review-change` gives.
- The slice touches a trust boundary (`process-audit/audit_count.py`): check crafted input at it — a repository
  key with odd characters, an empty series, a series with runs of one repository only, runs that WAY-350 leaves
  out of a median, a version whose previous version lacks a repository's total, division by zero.
- The executor's report says it did not read whole: WAY-350, WAY-417, WAY-12, WAY-48, WAY-387, WAY-391,
  WAY-394, two invariant ranges, the part map range, and parts of `audit_count.py`, `audit_report.py`,
  `test_process_versions.py` and `record_reading.py`. Read what bears on your judgment.
- The executor's two concerns, to be judged with the evidence: (1) a series whose cycles hold no gate run now
  gives an empty image of the gate times, where the total "Total time of the run" stood as a row of zeros
  before; the plan says the total stands "once for each repository whose runs the group holds" — judge whether
  the change departs from the plan or from WAY-339/WAY-350/WAY-417, and whether a row of zeros was a statement
  the audit relied on; (2) the reason of a fall that has no run to be compared with, in the rows per version,
  does not name the repository in its text (the value of the row does).
- Slice 7 (reviewed before, `PASS`) left a Minor finding in the foundation: WAY-339's *Verification* `tests:`
  list does not name the repository-apart sentence; the return step will correct it. Do not report it again
  unless slice 8 makes it worse.
- The tests of this slice that hold WAY-339's sentence should carry a line `decision:` that begins a sentence of
  the decision; check them.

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
