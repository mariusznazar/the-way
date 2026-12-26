**Status:** done

Branch `task/cycle-small-fixes`, base `41f4444b`, head `1bdc014d`. Not pushed, no request opened, the full gate not run.

## Commits

- `9d2e941d` Read row ranges written in words and warn of a number passed over
- `fc3b3ef5` Change five rules of the task cycle
- `1bdc014d` Write the decisions of the five changes to the task cycle

## Files changed (added / removed)

| File | + | - |
|---|---|---|
| `foundations/decisions.md` | 135 | 73 |
| `product-guidelines/reading.md` | 9 | 6 |
| `task-cycle/change/SKILL.md` | 11 | 7 |
| `task-cycle/change/slice.md` | 5 | 0 |
| `task-cycle/handoff_rows_check.py` | 69 | 18 |
| `task-cycle/plan/SKILL.md` | 4 | 3 |
| `task-cycle/record_template.md` | 1 | 1 |
| `task-cycle/review/SKILL.md` | 18 | 8 |
| `task-cycle/review/whole_change.md` | 6 | 0 |
| `task-cycle/skill/SKILL.md` | 22 | 11 |
| `task-cycle/skill/long_checks.md` | 13 | 12 |
| `task-cycle/skill/planning.md` | 10 | 2 |
| `task-cycle/skill/request_template.md` | 7 | 5 |
| `task-cycle/test_handoff_rows_check.py` | 74 | 0 |

## Checks

All commands run from the worktree's root.

| Command | Exit | Result |
|---|---|---|
| `python -B task-cycle/test_handoff_rows_check.py`, new tests before the code | 1 | 67 tests, 12 failures of the new tests |
| `python -B task-cycle/test_handoff_rows_check.py`, after the code | 0 | 67 tests OK |
| `ruff.exe check` and `ruff.exe format --check` on the script and its test (Ruff of the main checkout's `.runs/quality-venv`) | 0, 0 | passed |
| `python -B gate/run_tests.py task-cycle` | 0 | 655 tests, 2 skipped by their own Windows conditions, 152 s |
| `python -B gate/run_tests.py agent-instructions` (linter, layout and size invariants) | 0 | 53 tests, 11 s |
| `python -B gate/run_tests.py elements/common` | 0 | 329 tests, 150 s |
| `python -B gate/run_tests.py product-guidelines` | 0 | 14 tests |
| `python -B elements/common/foundation_check.py`, at head | 0 | 0 errors |
| `git diff --cached -U0 41f4444b` filtered for em and en dashes | - | the added dashes are forms, test literals, the decision heading and old sentences broken into lines anew |

Not run: the full gate (the cycle's). No check ran longer than 15 minutes and none was stopped.

No invariant test changed. No existing test changed; the tests were only added. One of my own new cases (a numbered list after `row 9.`) I removed together with a full-stop exclusion that the task's text does not allow (see choices).

## Own-work check (WAY-164)

Requirement most likely unmet: item 2, that the script reads the forms plans really write and that its warning is not noise. Check: the old and the new reading over the 31 `plan.md` blobs of the git history, 763 references. Probe: `reports/author-probe-row-readings.py`.

- 7 references read differently, all of them `rows N to M` ranges of which the old script took the first number only (for example `rows 3 to 10` was read as `rows 3`).
- 2 distinct passages warned: `Row 2 — 110` and `row 25 (10`, both false alarms of the rule as the task words it; the warning changes no exit code.
- The three phrases the task quotes (`rows 1 and 3 to 8`, `rows 1 to 7`, `rows 1, 2, and 3`) give every row and no warning.

## Walk

The-way has no walk (WAY-437). The script reads records of cycles: run once on a real record (handoff of slice 10, plan and task of `the-way-coding-and-testing-guidelines` at `a0ffa807`), exit 0, no output.

## Foundation entries

| Entry | Mark | Meaning (English) | Znaczenie (polski) |
|---|---|---|---|
| WAY-255 (changed) | row 1 | The 30 minutes start with the command; a handoff may lengthen them for a named command to at most twice an earlier run, and a stopped run counts only where its output shows progress to the end. | 30 minut liczy się od startu polecenia; zlecenie może je wydłużyć dla nazwanego polecenia najwyżej do dwukrotności wcześniejszego przebiegu, a przebieg przerwany liczy się tylko, gdy do końca posuwał się naprzód. |
| WAY-429 (changed) | row 2, row 3 | The script reads row ranges written in words and warns of a number it passes over; a slice's executor or reviewer runs it itself where a row has no words. | Skrypt czyta zakresy zapisane słowami i ostrzega o pominiętej liczbie; wykonawca i recenzent kawałka sami go uruchamiają, gdy wiersz nie ma treści. |
| WAY-213 (changed) | row 4 | The orchestrator reads the headers of the guidelines and the kind index, and a file whole only where a judgment or question turns on it. | Prowadzący czyta nagłówki wytycznych i indeks rodzajów, a cały plik tylko, gdy zależy od niego osąd albo pytanie. |
| WAY-439 (new, section "Review of a change") | the cycle's (row 5 plus an added pair) | Where a change touches code or tests, the whole-change reviewer lists each check the product gives it, and a report without the list returns. | Gdy zmiana dotyka kodu albo testów, recenzent całej zmiany wypisuje sprawdzenia od produktu, a raport bez listy wraca. |
| WAY-421 (changed) | the cycle's | A stopped check counts as long where it was stopped at the limit that held for it. | Przerwane sprawdzenie jest długie, gdy przerwano je na limicie, który dla niego obowiązywał. |

Row 6 goes to `task-cycle/skill/planning.md` and writes no entry.

Added pair of WAY-439, word for word, for the description:

> complies: the testing guidelines give the reviewer of the whole change a mutation run, and its report lists the run with its result, or as not run with the reason; a report on a change of code without the list returns to the reviewer; in a product with no testing guidelines the report says so and stands; a change of texts alone gets no list;
> violates: the report of a change of code says nothing of a mutation run the guidelines give the reviewer, and the cycle goes on; the orchestrator returns a report for a list on a change that touches no code and no test.

Also in the entries: WAY-429 lost the clause `tests:` of its *Verification*; WAY-213, WAY-255 and WAY-421 gained the sentence that no invariant and no test checks them. *Rejected* of WAY-213 and WAY-421 says `unknown` for what was added.

## Choices

- WAY-439 conditions both the listing and the return on "code or tests". The first clause of row 5 can also be read as listing always. Chosen because the accepted text of `whole_change.md` conditions the listing and the source of the row speaks of "a list nobody asked for". Rejected: listing always in the decision. Cost if wrong: one sentence of WAY-439.
- WAY-421 marked the cycle's: its change follows from row 1, which does not carry it whole. Cost if wrong: one more or one fewer item at the merge.
- The warning counts any sign, a full stop included, as the task words it. Rejected: excluding a full stop that ends a sentence (not in the task; on the 31 plans it changed nothing).
- No warning after `Coverage` or `Choices`, whose rows the script does not read; a passage in a cell `From` is warned of as well, with the plan and its row. Rejected: warning of the section alone, which would lose a row through a `From` cell with no signal.
- Spaced `-` and `–` make a range, as the task asks. A prose dash before a number (`row 2 – 110 lines`) would now be read as a range up to 110; only numbers the task's table holds count. An em dash makes no range.
- `, or` joins a list as `, and` does.
- In `request_template.md` item 4 the two em dashes of the sentence I altered became hyphens (prose guidelines).

## Other places that state what changed

Searched the whole repository (records of cycles left out) for `30 minutes`, `half of that limit`, `unfinished after`, `stopped after`, the orchestrator's reading of guidelines (`reads the guidelines`, `by this procedure`, `own reading of step`, `header of every`, `kind index`), the range forms (`range after`, `with no space`, `handoff_rows_check`), the lists of what a whole-change report holds (`Parts neither`), and entries of the foundation deriving from WAY-213, 255, 429 and 421.

- Changed: `task-cycle/skill/SKILL.md` (stopped run in Events; Long checks; step 2), `task-cycle/skill/long_checks.md` (three places), `task-cycle/skill/request_template.md` (stopped command), `task-cycle/change/SKILL.md` and `task-cycle/review/SKILL.md` (report lists), `task-cycle/record_template.md` ("stopped after 30"), WAY-421 (body, *Verification*, *Rationale*), WAY-255 (*Rationale*, *Rejected*).
- Left: every 30 minutes of the CI answer (`agent-instructions/README.md`, `skill/SKILL.md`, `record_template.md`, `request_template.md`, WAY-160), which stays by the task; the sentence "A run that has not ended 30 minutes after it started" in both methods, which the accepted text follows; the example of WAY-255's *Verification* of an executor stopping after 30 minutes, which holds where no handoff names a longer limit; `README.md` on `product-guidelines/`, which does not say how the orchestrator reads.
- Code taken over: none.

## Reaches beyond the dispatch

- WAY-253, WAY-419, WAY-10: to check that no entry already states row 5, and to place the new one.
- `elements/decisions/template.md`, `elements/decisions/skill/` (`SKILL.md`, `read.md`, `decide_entry.md`) and `elements/common/way_of_working.md`: for writing the entries.
- `task-cycle/change/walkthrough.md`, its paragraph on the-way: a script that reads records changed.

## Working copies

`.runs/author/` of the worktree: edit scripts, test outputs, copies of the script for comparison and copies of a recorded handoff, plan and task. Removed. The probe kept is `reports/author-probe-row-readings.py`.

## Unread material

The dispatch's guideline files and foundation entries: all read whole. Of the files I changed, these were not read whole before I changed them: `task-cycle/review/SKILL.md`, `task-cycle/skill/request_template.md`, `task-cycle/skill/long_checks.md`, `task-cycle/plan/SKILL.md` and `task-cycle/record_template.md` (read by passages around each place found by search). `task-cycle/skill/SKILL.md` and `task-cycle/skill/planning.md` were read whole only after the change.

## Searches not found or unclear

- Row 5 of *Settlements to record* reads two ways on whether the list is asked also of a change that touches neither code nor tests (see the first choice).
