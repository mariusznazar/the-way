PASS d05080ce89c5ca640166c9ded8622f32e790aa74

Review of the fix of the findings of the whole change, range `1bdc014d..d05080ce`. All six findings are fixed. The author contests none.

## Findings of the findings file

1. **Fixed** (Important). `row 5 to 2`, `row 5 - 2`, `rows 8-3` and `Foundation entries, row 4 to 2` keep their first row and draw a warning that quotes the passage. A dash that opens a line joins no numbers, also in a file with CRLF line ends: `row 5`, then `- 2 tests`, keeps row 5 and warns. `reports/review-whole-probe-rows.py` shows no row of the base lost. Three mutants of the fix - the first number lost, no warning, the dash joined over the end of a line - each fail the new tests. The unchanged sentence of WAY-429 on the warning covers these passages.
2. **Fixed.** `rows 3 To 8` and `Rows 3 TO 8` give rows 3 to 8. Without the flag the new test fails.
3. **Fixed.** In `task-cycle/skill/planning.md` "That holds for both blocks" again follows the sentence on the identifier, and the sentence on the warning keeps its words.
4. **Fixed.** The sentence of WAY-213 parses and keeps its meaning. It agrees with `product-guidelines/reading.md`.
5. **Fixed.** With `or` taken out of the comma joiner, the tests fail.
6. **Fixed.** With `ENTRIES_TABLE` taken out of the condition in `passed_over`, the tests fail.

## New findings in the fix

none, of any grade. I looked for code made to pass a test, for places that still state what the fix altered and for a changed existing test, and found none. The head of the script states both new rules, and the expected values of the new tests come from it and from WAY-429.

## Declined to judge

none

## Checks run

| Command or method | Exit | Result |
|---|---|---|
| `python -B task-cycle/test_handoff_rows_check.py` | not read, output piped | 73 tests OK |
| `python -B .runs/task-cycles/cycle-small-fixes/reports/review-whole-probe-rows.py` | 0 | no row of the base lost |
| `python -B .runs/task-cycles/cycle-small-fixes/reports/author-probe-row-readings.py` | 0 | 31 plans, 763 references, 7 read differently, 2 warned, as before the fix |
| Six mutants of the script, each against the 73 tests | - | each fails |
| Nine further passages read by `row_references`: CRLF, lists with a smaller number, a dash with a space on one side, a line break after the sign, `Choices` | - | each as the head of the script gives |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `python -B gate/run_tests.py agent-instructions` | 0 | passed, linter, layout and size among them |
| `python -B instruction-files/check_instructions.py` | not read, output piped | 0 error, 0 warn |

Not run: the full gate, which is the cycle's, and the tests of the whole directories `task-cycle` and `elements/common`, whose results I take from the fix report as unverified.

No check ran longer than 15 minutes, and none was stopped.

## Reaches beyond the dispatch

none

## Working copies

`.runs/review-whole/` of the worktree: scripts and a copy of the script with its test for the mutants. Removed.

**Unread material:** none

**Searches not found or unclear:** none
