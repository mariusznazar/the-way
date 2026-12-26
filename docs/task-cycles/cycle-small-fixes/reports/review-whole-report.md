FAIL 1bdc014da86788bf58e4b85ae45f0245f5efcf81

Range `41f4444b..1bdc014d`. One blocking finding, five Minor within the task, none out of scope. One author without a plan made the change, so no finding comes from a slice.

## Critical

none

## Important

1. **`task-cycle/handoff_rows_check.py:109-116` and `:281` - a row that the base script read is now dropped with no warning, where a smaller number follows it after `to`, `through` or a spaced dash.** The new `RANGE_SIGN` takes `row 5 to 2` and `row 5 - 2` for a range. `range(5, 3)` is empty, so row 5 itself is lost.
   - Evidence (`reports/review-whole-probe-rows.py`): `carry row 5 to 2 files`, `row 5 - 2 tests hold it` and `Foundation entries, row 4 to 2 files` give row 5, row 5 and entry row 4 at the base. At the head each gives no row, no warning and exit code 0.
   - The sign also reaches over the end of a line, so a Markdown list item is read as the rest of a range. `row 5`, then a new line `- 2 tests hold it`, loses row 5 the same way. A copied section is a list of fields, so this form can occur there.
   - Why it matters: the task exists so that no row is lost without a signal (item 2, *Need*). The head of the script says that the first number after the word counts, and WAY-429 says that the script warns of what it does not read. The new step of the slice's agent (item 3) does not repair the loss, since it runs the same script and gets exit code 0.
   - Reach: I found no such passage in the 1380 plan and handoff blobs of the git history, so the loss is possible and not yet seen. I grade it Important because it is a silent wrong result that the base did not give, in a check whose purpose is to prevent exactly that.
   - A way to fix it: count the first number, and warn of the passage, where the second number is smaller than the first; do not let a hyphen or dash that opens a line join two numbers; add a test of each. `rows 8-3` with no spaces gave no row at the base too, and the same fix covers it.

## Minor

2. **`task-cycle/handoff_rows_check.py:112-116` - the two patterns differ in the case of letters.** `ROW_NAMES` reads `to` and `through` in any case, since the group `(?i:...)` holds them; `NUMBER` does not. `rows 3 To 8` and `Rows 3 TO 8` therefore give rows 3 and 8, lose 4 to 7 and draw no warning (same probe). The base gave row 3 alone, so this is a gap of the new reading and no regression.
3. **`task-cycle/skill/planning.md:64-67` - the inserted sentence takes the antecedent of the next one.** "That holds for both blocks: a line of a row of *Foundation entries* ... gets its identifier" pointed to "you add only the identifier to each line". It now follows the sentence on the warning, so "That" points to writing a missed line by hand. Moving the new sentence behind the one on both blocks repairs it.
4. **`foundations/decisions.md`, WAY-213, second binding sentence - the list of verbs does not parse.** "selects from them the files of the task's parts, and of a part the spec or plan adds when it adds it, opens a file whole only where ..." can be read as if the opening whole concerned the added part. `product-guidelines/reading.md` says the same clearly in two sentences. The content agrees, so this is form alone (WAY-364).
5. **`task-cycle/test_handoff_rows_check.py:826-829` - no test holds the comma before `or`.** The head of the script names it ("a comma before `and` or `or` included"). With `or` taken out of that joiner, all 67 tests pass.
6. **`task-cycle/test_handoff_rows_check.py:830-884` - no test holds the warning for a passage right after `Foundation entries`.** With `ENTRIES_TABLE` taken out of the condition in `passed_over`, all 67 tests pass. The code itself is right.

## Coverage of the task

- *To do* 1 to 6: made in every file the task names. A script compared each of the eight accepted blocks with the files, whitespace apart: each stands word for word in each place the task gives.
- *Settlements to record*: row 1 in WAY-255, rows 2 and 3 in WAY-429, row 4 in WAY-213, row 5 in the new WAY-439, row 6 in `task-cycle/skill/planning.md`. Each keeps its meaning. *Rejected* takes the ways that each row's source keeps, and the variant the task names is gone from WAY-255.
- WAY-439 asks for the list only where the change touches code or tests. This agrees with the accepted text of `whole_change.md` and with the answer on a change of texts alone, so I hold the author's choice right.
- WAY-429 lost the clause that described its tests, as WAY-12 asks. The parts it described are held by tests with a line `decision: WAY-429`.
- No invariant test changed, and no existing test changed.
- Reserved choice, trust boundary, irreversible operation: none.
- Code that exists to make a test pass: none found.
- The author's own-work check names the right requirement. It looked at ranges that plans really hold, so it could not show finding 1. I ran its probe again and got the same result: 31 plans, 763 references, 7 read differently, 2 passages warned.
- Walk: the report says that the-way has none, and gives the run on a real record (WAY-437).

## Structure of the code

`task-cycle/handoff_rows_check.py` grew from 443 to 494 lines, against a limit of 1200 for a file. The test of size passed inside `gate/run_tests.py agent-instructions` on the head, so no function or file stands over a threshold and no run on the base was needed. `row_references`, `own_rows`, `passed_over`, `named_in`, `passages` and `main` read: no unused code, no repeat, no comment against `### Comments`.

## Declined to judge

- A descriptive dash before a larger number, such as `row 2 - 7 tests hold it`, now names rows 2 to 7. The task asks for the spaced form, and the extra rows show in the handoff. Where that dash opens a line, finding 1 covers it.
- A number that two or more words separate from the list, such as `rows 1, 2 and also 4`, draws no warning. The task sets the limit at one word or sign.

**Parts neither checked nor named:** none

**Checks the product gives this review:** `guidelines/testing.md` read whole. It names no check for the reviewer of the whole change by that name. It gives these to the review of each change:

- The level of each new test - run: files tests, each starting the script as a process on files in a temporary directory; right level.
- The source of each expected value - run: written out in the test, from WAY-429 and the head of the script.
- The input and expected value written out - run: they are.
- A change to an existing test - run: none was made.
- Behaviour and not implementation in each assertion - run: the warning is checked by the passage, the words `by hand` and `--fix`, which the task requires.
- Mutation testing - not run as a tool: `none - WAY-402`. I made eleven mutants of the new code by hand; three survived (findings 5 and 6, and the removal of repeated warnings, which protects no required behaviour).

## Checks run

| Command or method | Exit | Result |
|---|---|---|
| `python -B task-cycle/test_handoff_rows_check.py` | 0 | 67 tests |
| `python -B .runs/task-cycles/cycle-small-fixes/reports/review-whole-probe-rows.py` | 0 | findings 1 and 2 |
| `python -B gate/run_tests.py agent-instructions` (16.6 GB free before it) | 0 | 53 tests OK, linter, layout and size among them |
| `python -B gate/run_tests.py product-guidelines` | 0 | 14 tests OK |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `python -B instruction-files/check_instructions.py` | 0 | 0 error, 0 warn |
| `python -B task-cycle/change_file_sizes.py 41f4444b 1bdc014d` | not read | 14 files, +238 lines |
| `python -B .runs/task-cycles/cycle-small-fixes/reports/author-probe-row-readings.py` | not read | as the author reports |
| Eleven mutants of the script, each against the 67 tests | - | eight fail the tests, three survive |
| Scan of 1380 plan and handoff blobs for a range whose second number is not larger | - | 0 found |
| Search of the repository for the other places: `30 minutes`, `half of that limit`, `unfinished after`, `stopped after`, the reading of guidelines, `handoff_rows_check` | - | no place left that states the old rule |
| `git diff -U0` filtered for em and en dashes | - | only forms, literals and old sentences broken into lines anew |

Not run: the full gate, which is the cycle's, and the tests of the whole directories `task-cycle` and `elements/common`, whose results I take from the author's report as unverified.

No check ran longer than 15 minutes, and none was stopped.

## Reaches beyond the dispatch

none beyond my own selection

## Working copies

`.runs/review-whole/` of the worktree: indexes, copies of entries, scripts, the base script and a copy of the script with its test for the mutants. Removed. Kept: `reports/review-whole-probe-rows.py`.

**Unread material:** the index of my selection lists 96 decisions in full; I read 19 of them whole, and 4 more from those it lists by heading (WAY-07, WAY-134, WAY-150, WAY-253). Decisions that bear on the change and stayed unread: none. Guideline files not read whole: none (`coding.md`, `coding-check.md`, `testing.md`, `prose.md` and `product-guidelines/reading.md` read whole).

**Searches not found or unclear:** none
