# Report of the executor of slice 7 — the cost of a series stands apart for each repository

**Status:** done

**Commits:** `6b0588ef` "Show the cost of a series apart for each repository: its image, its comparison before and after a fix and its rows per version" (on the slice's base `b2434c4c`; one commit, no move of code before it, since the one function that grew past no threshold needed none).

**Check result, one line:** all of the slice's *Checks* ran and pass; nothing failed, nothing did not run.

## Files changed (added / removed lines, `git diff --numstat b2434c4c..HEAD`)

| File | Added | Removed |
|---|---|---|
| `process-audit/series_summary.py` | 48 | 22 |
| `process-audit/version_analysis.py` | 55 | 32 |
| `process-audit/audit_report.py` | 25 | 9 |
| `process-audit/audit_count.py` | 17 | 10 |
| `process-audit/SKILL.md` | 19 | 10 |
| `process-audit/test_process_versions.py` | 301 | 43 |
| `process-audit/test_series_summary.py` | 106 | 10 |

`process-audit/version_analysis.py` stands at 1090 lines (1200 allowed); the longest new function, `cost_rows`, is 29 lines.

## What was made

- `series_summary.py`: `by_repository` (cycles grouped by the key of their repository, the keys sorted as `repositories()` in `audit_count.py:575` sorts them, which is the order of the section *Repositories*), `known_costs`; `cost_image` gives one row `[repository, cycles, known, median]` for each repository with cycles; `cost_comparison` gives, for each repository with cycles on both sides (in key order), the pair `[repository, issue, fix, side, cycles, known, median, Q3]`, none for a repository with cycles on one side only; the unknown value of a comparison is ``cost falls after the fix of issue `<issue>`, repository <key>``.
- `version_analysis.py`: `cost_falls` (Q3 of one repository's row against the dict of the previous version's medians, `None` for the first version) and `cost_rows` (a row `[repository, version, day, cycles, known, median, Q3]` for each repository with cycles on each version; the unknown value is `cost falls, repository <key>, version <commit>`, so that `unknown_field` still strips the commit and the pairs of *Unknown values* stay one for each repository and reason). Reasons: `no previous version in the series`, `the previous version has no cycle of the repository`, `a median cost is not known`.
- `audit_report.py`: the three cost headers gain `Repository` first; the text of *Process versions* says that the cost stands apart for each repository, why, and how Q3 and the pair are made.
- `audit_count.py` docstring (the paragraph on the image, the comparison and the rows, and the sentence on Q3) and `process-audit/SKILL.md` step 3 point 4 (the image, the comparison and the rows of a series of the cost) say that each stands for each repository.
- The series of the count of remarks, the measures of mechanism and the gate times are untouched; `compare_series` and `fix_sides` needed no change, since `cost_comparison` takes the two lists of cycles and splits them by repository itself.

## Checks run (command, exit code)

| Check | Command | Exit | Result |
|---|---|---|---|
| tests of the versions | `python -B -m unittest discover -s process-audit -p "test_process_versions.py"` | 0 | 65 tests OK |
| tests of the summary | `python -B -m unittest discover -s process-audit -p "test_series_summary.py"` | 0 | 55 tests OK |
| process-audit directory | `python -B gate/run_tests.py process-audit` | 0 | 363 tests OK |
| agent-instructions directory | `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests OK (includes the linter, formatter and size invariants) |
| foundation check | `python -B elements/common/foundation_check.py` | 0 | `0 errors` (it accepts the lines `decision: WAY-339 "Only the cost and the total time of a run of the gate stand apart"`) |
| linter and formatter | `<main checkout>/.runs/quality-venv/Scripts/ruff.exe format --config ruff.toml …` and `ruff check --config ruff.toml --ignore-noqa process-audit/` | 0 | formatted, no report |

The tests of the versions and of the summary passed at the start (49 and 57 tests, base) and after the change; the full gate was not run.

## The new tests first fail on the base

Run on a working copy of the base `b2434c4c` (a worktree in `.runs/executor-7/base`, removed) with the changed test files copied into it:

- `python -B -m unittest discover -s process-audit -p "test_series_summary.py"`: exit 1, 15 failures (14 tests, one with two subtests), all assertions on the rows: the old rows lack the repository cell, the new tests for two repositories get one row, the order test gets `['3']`. The run is in `reports/executor-7-base-run-summary.txt`.
- `python -B -m unittest discover -s process-audit -p "test_process_versions.py"`: exit 1, 25 failures and 2 errors in 61 tests. The three new tests of the cost by repository fail on assertions (`test_cycles_of_two_repositories_in_one_series_give_a_row_and_a_median_for_each`, `test_each_repository_of_a_version_has_its_q3_against_its_own_row_of_the_previous_one`, `test_a_repository_with_cycles_on_both_sides_has_a_pair_and_one_with_cycles_on_one_has_none`) and so does `test_a_repository_key_with_a_bar_breaks_no_cell_of_the_tables_of_the_cost`; the other failures are the existing tests whose expected table I changed. The 2 errors are `IndexError` at the assertion line (`[row[6] for row in self.cost_series(1)]`: the base table has 6 cells), which is the expected reason, the table lacking the new column. The run is in `reports/executor-7-base-run-versions.txt`.
- The four tests of `CostFalls` (new, in `test_process_versions.py`) test the new function `cost_falls`, which the base lacks, so on the base they stop on the import and have not failed on an assertion. I wrote them after the code; I mutated `<` to `<=` in `cost_falls` and the test of equal medians failed (restored). Two more mutations of the code, no sorting in `by_repository` and no sorting of the repositories of the comparison, each failed 2 tests and 2 errors of `test_series_summary.py` (restored; `diff` against the saved copies empty).

No test fails after the change, so there is no failing test to measure on the base.

## Existing tests whose expected table changed

Each carries a comment naming its cause, "the task's To do 6, WAY-339": the table gains the repository as its first cell (or column), the Q3 column and the version column move one place right (`row[5]`→`row[6]`, `row[0]`→`row[1]`, `row[2]`→`row[3]` in the tests that read by index), and the unknown value of a comparison names the repository. No assertion was loosened, no test deleted or skipped. In `test_series_summary.py`: `CostImage` (5 tests, `4` cells instead of `3` in the test of no Q3) and `CostComparison` (5 tests). In `test_process_versions.py`: the tests of `ProcessVersions`, `MeasureVersions`, `SeriesImages` and `SeriesComparisons` that read a table of the cost. The helper `run_versions` gained `**others` (more repositories by key); `cost_series` reads the same table.

New tests with a line `decision: WAY-339 "Only the cost and the total time of a run of the gate stand apart"`: `test_each_repository_has_its_own_row_and_its_own_median`, `test_each_repository_with_cycles_on_both_sides_has_a_pair_set_against_its_own_side`, `test_a_repository_with_cycles_on_one_side_only_has_no_pair` (unit), and in the integration the image and rows test, the Q3 test, the comparison test. `test_each_repository_of_a_version_has_its_q3…` also carries a line for WAY-417's sentence on Q3.

## Own-work check

The requirement most likely not met: "its Q3 set against the row of the same repository of the previous version of the series, `unknown` with its reason in *Unknown values* where that version has no cycle of the repository". The easy mistake is to compare with the last version that holds the repository (which the plan's *Choices* rejects), or to compare the joint median. The check: `test_each_repository_of_a_version_has_its_q3_against_its_own_row_of_the_previous_one`, four versions where `product` has cycles on v1, v2 and v4 but not on v3, so v4's row is set against v3 and must be `unknown` (a comparison with v2 would give `yes`), and `beta` first appears on v3 (`unknown`); together the medians would read `yes` for both repositories on v2 where `product` gives `no`. It passes, and it asserts the values and the pairs of *Unknown values*. I also rendered that scenario and read the tables as a reader sees them (`reports/executor-7-walk-cost-section.txt`: image, one row per repository per version, the cost pairs of *Unknown values*).

Hostile input (the trust boundary of `audit_count.py` and its modules): the repository key is the only new text that reaches a cell, and it reaches it through `table`/`cell`; `test_a_repository_key_with_a_bar_breaks_no_cell_of_the_tables_of_the_cost` gives a key `a|b` and checks that the cell is written `a\x7cb` and every row has 7 cells. The key comes from the user's locations file, not from a record, and it is not cut to `TEXT_CAP` in the unknown values (as `cycle.repository` is not in the existing rows); a very long key would make a long cell and nothing more. No crafted line of a record of another repository reaches code of this slice.

## Walkthrough

The change alters data the audit command writes (the tables of a series of the cost in `count-latest.md`). The-way's foundation settles no running product with an interface or development data that a walk could use, so the walk of `walkthrough.md` is not performed in its form. What I did in its place: the three integration tests run `audit_count.py` as a process on git repositories built in a temporary directory and read the tables from the written file, and I rendered one scenario and read its Cost section whole (the evidence file above). Not checked: a run on the author's real locations file and repositories, which lie outside the repositories and are private; the real data of case 6 (loop2 and the-way) was therefore not reproduced.

## Reaches beyond the dispatch

None. (`task-cycle/change/walkthrough.md` was read as `SKILL.md` section 3 directs; `elements/decisions/template.md` "Verification" was searched for the form of the line `decision:`, a search, not a gap of the dispatch.)

## Choices, with the way rejected and the cost if wrong

- The rows per version stand in the order version first, then the repositories of the version in key order; rejected: repository first, then versions (a reader follows a repository down its versions). Cost if wrong: a change of the loop order in `cost_rows`, the tests of three tables.
- A repository on a version is set against the same repository on the previous version only (plan's *Choices*); Q3 reasons are three distinct texts (first version, previous version lacks the repository, a median unknown); the old single reason `a median cost is not known` is kept for either median unknown.
- The repository stands in the *value* of the unknown line (`cost falls, repository X, version C`), not in its record cell, since the values of `Comparison.unknown` carry no repository and the four kinds share the type; rejected: add a repository to `Comparison.unknown` (touches the other three kinds). Cost if wrong: a change in two functions and the tests of the unknown values.
- `by_repository` and `known_costs` stand in `series_summary.py` (which both `version_analysis.py` and `audit_report.py` already import) for the use of slice 8, which needs the same order.

## Problems and mismatches observed

- The plan lists "the comparison of the series in `process-audit/version_analysis.py`" among the functions that carry the change; none of it changed, because `compare_series` passes whole cycle lists to `cost_comparison`, which splits them by repository (a small mismatch, adapted).
- WAY-339's *Verification*, `tests:` clause, names no test that the cost and the total gate time stand apart for each repository (the foundation step wrote the binding sentence but left the clause as it was). The foundation check passes, and my tests carry the lines `decision:` for the sentence. Whether the clause should say so is for the foundation step or the return step; I did not edit `foundations/decisions.md`, which is outside this slice's *Change*.
- The reading of "the repositories stand in the order of their keys" as a plain sort of the key strings follows `repositories()`; it is my reading, the plan does not spell the comparison out.

## Unread material

- `foundations/decisions.md`: WAY-12, WAY-48, WAY-385, WAY-387, WAY-391, WAY-394 not read (the numbers of the size rule, 1200 lines and 110 lines for a function, were taken from the plan's section; the size test passed in the `agent-instructions` run).
- `foundations/invariants.md`: read 421-430 only; 561-570 and 451-480 not read (their tests ran in the `agent-instructions` and `process-audit` runs and pass).
- `process-audit/test_process_versions.py` and `process-audit/test_series_summary.py`: read in the parts that touch the cost tables and the fixtures; not read whole. The rest of `process-audit/test_audit_count.py` (fixtures) read only for `Repository`, `AuditCountCase` and its helpers.
- `foundations/part_map.md:129-144` read; the passages of the task and the plan were taken from the handoff's copies, not from their files.

## Searches not found or unclear

- WAY-339's *Verification* `tests:` clause does not name the repository-apart sentence (see above); unclear whether the clause is to be changed in this task.
- None other.

## Working copies

One: a worktree of the base `b2434c4c` at `.runs/executor-7/base`, made to run the new tests on the base; removed with `git worktree remove --force` and `git worktree prune`. Two copies of changed files for the mutations (`va.bak`, `ss.bak`) in `.runs/executor-7/`: removed. The run logs and the rendered result stay in `.runs/executor-7/` (not working copies of code); what the report needs is in `reports/` beside this file: `executor-7-base-run-versions.txt`, `executor-7-base-run-summary.txt`, `executor-7-walk-cost-section.txt`.
