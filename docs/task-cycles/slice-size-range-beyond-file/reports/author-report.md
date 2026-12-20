# Author report — slice-size-range-beyond-file

**Status:** `done`

## Files changed and commits

- Commit `6aae64d2` on `task/slice-size-range-beyond-file` (base `fad4c659`), message "Report a range beyond its file as unchecked at the first measure".
- `task-cycle/slice_size.py`: 14 lines added, 7 removed.
- `task-cycle/test_slice_size.py`: 69 lines added, 0 removed.
- Commit author shows `mariusznn@gmail.com`, the private address that `.ai/rules/git.md` gives repositories on the `mariusznazar` account. I did not check the remote; the orchestrator may want to confirm it.

## Change made

1. `measure` in `task-cycle/slice_size.py`: a range in *Read* is checked against the file's lines for every file, including a file of *Change* outside the foundation and a file *Read* also names whole. Before, the loop skipped such a file with `continue` before the bounds check, so the range was passed over. The lines are counted only where the file does not count whole.
2. `fitted_by_ranges`: a trial by ranges with problems is skipped before its size is compared. Before, `trial.characters` was `None` and the comparison raised `TypeError`. Under the current code the trial's problems equal the first measure's, so this is a guard against a later change.
3. The description at the head of `task-cycle/slice_size.py` now states that a range beyond its file leaves the slice unchecked also where the file counts whole, that the range is named at the first measure, and that a slice over the file limit stays `too large` with the range among its reasons. The phrases "whatever ranges of it *Read* names" were narrowed to "within its lines". This carries the settlements 1 and 2 of the task.
4. Tests added in `task-cycle/test_slice_size.py` (level: files test, since they run `slice_size.main` on files they write):
   - `test_range_beyond_a_changed_file_too_large_by_reading_is_unchecked`: case (a), verdict `unchecked` with the range named, exit 1.
   - `test_range_beyond_a_changed_file_that_fits_is_unchecked`: case (b).
   - `test_changed_file_read_whole_and_beyond_is_unchecked`: the third case of the task's *Questions to settle* (file read whole and beyond).
   - `test_range_beyond_a_file_over_the_limit_of_files_is_too_large`: a slice over the file limit keeps `too large`, with the range among its reasons (To do 1).
   - `test_a_trial_by_ranges_with_problems_is_skipped_not_compared`: the guard of To do 3. The `Size` is set by hand, 400 005 characters (4 + 400 000 + 1), and the function must return it unchanged. Without the guard it raises `TypeError`.

## Checks

- Before the fix, with the new tests only: `python -B gate/run_tests.py task-cycle` piped to `tail`, so its exit code was not captured. Output: `Ran 647 tests`, `FAILED (failures=3, errors=2, skipped=2)`. The three failures are the whole-and-beyond test, the fits-beyond test and the over-the-limit test. The two errors are `TypeError: '<' not supported between instances of 'NoneType' and 'int'` from `fitted_by_ranges`, raised by the reading-too-large test and by the guard test. These are the defect the task names; the guard test errors with that exception, not with an assertion, because the defect is an exception.
- After the fix, focused: `python -B task-cycle/test_slice_size.py` — `Ran 30 tests`, `OK`, exit code 0.
- After the fix, the handoff's command: `python -B gate/run_tests.py task-cycle` — exit code 0 (run in the background, output ended with `GATE_EXIT=0`).
- Not run: the formatter and the linter. `ruff` is not installed in this environment (`No module named ruff`), so the `formatter-layout` and `ruff-blocking-rules` invariants were not checked by me; I kept lines under 100 characters by hand. The function-size threshold (110 lines per function, 1200 per file, WAY-385) is not reached by `measure` or by the file.
- Own-work check. Requirement: a range beyond its file leaves the slice unchecked at the first measure, also where the file counts whole, and the existing verdicts and numbers for slices that fit are unchanged. Check: the five new tests above, plus the 25 existing tests, which keep the numbers of fitting slices (`test_changed_file_that_read_names_whole_and_by_ranges_counts_whole`, `test_changed_file_that_read_names_by_ranges_counts_only_those_lines` and others). Mutation thought-check: removing the `path not in whole` condition would be caught by `test_changed_file_that_read_names_whole_and_by_ranges_counts_whole`; removing the bounds check for whole files is caught by the new whole-and-beyond and fits-beyond tests; removing the guard is caught by the guard test.

## Working copies

None made. I attempted to create `.runs/author/` for the focused output and the write failed, so I piped the output instead. The test code creates its own temporary directories under the system temp directory, as before; that is the test's own behaviour, not a working copy of mine.

## Decisions and their costs

- Fix placed in `measure` (bounds check for every file), not only in `fitted_by_ranges`. The task's *Not chosen* rejects the guard-only fix, which would leave the slice `too large` without naming the range. Cost if wrong: one line moved back and the tests for (a) and (b) would fail.
- The guard in `fitted_by_ranges` is dead under the current code by construction; it is kept as the task's To do 3 asks. Cost if the trial's problems ever diverge from the first measure's: the comparison is skipped and the slice stays `too large` or `fits`, with the first measure's problems reported.
- Test level: files test, because each test writes files and runs the script. The guideline's `Choosing the level` allows this and no unit-level split was needed.
- The task's test expectations come from the description at the head of the script (WAY-394), e.g. "goes beyond the file's N lines" and the verdict names; the line counts (2, 3) and character counts (400 005, 160 002 tokens) were computed by hand from the file contents written in each test.

## Unread material

- `foundations/decisions.md` WAY-136 (from line 6639): read to the first line of *Verification* (line 6683); the entry continues below that line, and the rest was not read.
- `foundations/decisions.md` WAY-424 (from line 12724): read to line 12753; the entry may continue below that line, not read.
- `foundations/decisions.md` WAY-385 (from line 12277): read to line 12307 for the thresholds; the rest of the entry, its *Rationale* tail and its *Verification* was not read.
- WAY-394 (from line 12510): read whole.
- `guidelines/coding.md`, `guidelines/coding-measuring-report.md`, `guidelines/testing.md`: read whole.
- `task-cycle/change/SKILL.md`: read whole.
- `task.md`: read whole.
- Not read: `task-cycle/plan/SKILL.md` (the plan skill reads `unchecked`; I left its verdicts unchanged, so its text needs no change), `cycle.md` and other agents' files in the record directory (excluded by the handoff).

## Reaches beyond the dispatch

- `the author's own rules file for git`: read whole, because the commit hook required it (what: the commit rules; why: the hook on the first `git commit` attempt).
- `foundations/decisions.md` WAY-385 at lines 12277–12307: partial, for the size thresholds, to confirm that no move is needed (why: the coding guidelines of the-way name the rule of size).

## Other places that state what changed

Search: `git ls-files -z -- ':!.the-way' | xargs -0 rg -U` over the phrases `range\s+beyond`, `beyond\s+its\s+file`, `goes\s+beyond`, `whatever\s+ranges`, `TypeError`, `fitted_by_ranges`.

- Found and changed: `task-cycle/slice_size.py` (the description and the code) and `task-cycle/test_slice_size.py` (tests), both in my *Change*.
- Found and unrelated: `process-audit/audit_count.py` and `gate/run_tests.py` (the substring `ArgumentTypeError`); `task-cycle/review/SKILL.md` (the words "beyond the task"); `foundations/environment_facts.md:333` (a quoted ruff source line). None states the range rule; none changed.
- No other place states the rule of ranges beyond a file.

## Searches not found or unclear

- `ruff` is not installed in this environment, so the formatter and the linter could not be run by me. Nothing was found for this in the repository's own docs.
- The first `gate/run_tests.py task-cycle` run's exit code was not captured (piped to `tail`); its failure is shown by the output (`FAILED`).

## Defects left uncorrected

None seen in the code I read.
