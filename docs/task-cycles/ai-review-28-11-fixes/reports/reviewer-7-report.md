PASS 6b0588ef3fdb32c4ad51c76e622f3826a4d1dc5e

# Review of slice 7 — the cost of a series stands apart for each repository

Range `b2434c4c..6b0588ef` (one commit, `6b0588ef`); `git rev-parse HEAD` in the worktree is
`6b0588ef3fdb32c4ad51c76e622f3826a4d1dc5e`, the head the handoff gives. Reviewed against the
slice's section, the copied passages of the task (*To do* 6, the question on the cost of two
products, the lines on case 6, *Settlements to record* row 5) and of the plan (*Choices*, the rows of
the cost by repository), the foundation entries the *Read* names and the four guideline files.

## Findings

### Critical

none

### Important

none

### Minor

1. **`foundations/decisions.md:8976-8997` (WAY-339, *Verification*, `tests:` clause) — the clause
   names no test of the sentence at `foundations/decisions.md:8959-8960`** ("Only the cost and the
   total time of a run of the gate stand apart for each repository wherever the audit shows them, so
   that no median joins two products' cycles."). **Out of the slice's scope:** `foundations/decisions.md`
   is not in the slice's *Change*, and the sentence also covers the total time of the gate, which
   slice 8 makes; the clause is for the return step (or the end of slice 8) to complete.
   - What is wrong: WAY-12 (`foundations/decisions.md:768-770`) has a decision name "the tests that
     hold its sentences, by a clause that gives the parts of the sentences they hold in words". After
     this slice, six tests hold the sentence by a line `decision: WAY-339 "Only the cost and the total
     time of a run of the gate stand apart"` (`process-audit/test_series_summary.py:101`, `:392`,
     `:422`; `process-audit/test_process_versions.py:1003`, `:1036`, `:2187`), and the clause still
     ends with the comparisons before and after a fix and the issues that give none, and then hands
     "the rest" to the pair of examples, which do not mention the split by repository.
   - Why Minor: the sentence is held — by tests with lines `decision:`, which WAY-12's second
     paragraph counts as holding a decision, and `python -B elements/common/foundation_check.py`
     reports `0 errors`. WAY-419 does not apply: neither the base nor the foundation step gave this
     part a test clause or a pair of examples that the change removed. What remains is that the
     entry's *Verification* does not list everything its tests hold, a departure of the entry's form
     from WAY-12 whose content does not contradict the code; WAY-364 grades it Minor, and I found no
     sentence a reader would read wrongly through it: a reader of "For the rest, an agent compares a
     change with the decision" still has the sentence itself to compare with.
   - Same kind as the gap the review of slice 4 found in WAY-404's *Verification*, as the handoff says.
   - Suggested words, to add once slice 8 lands: "that the image of a series of the cost, its
     comparison before and after a fix and its rows per version, and the total time of a run of the
     gate, stand apart for each repository, while the series of the count of remarks and the measures
     of context and cache use stay common".

## Declined to judge

- `process-audit/test_audit_count.py:4102`, `RegisterCount.test_a_table_of_weights_that_lacks_a_level_names_the_level`
  (subtest "a level missing") failed once in my first run of `python -B gate/run_tests.py process-audit`
  at the head (`Problems by cycle` came back empty), while a test run of the base ran beside it on the
  same machine. It passes alone at the head and alone at the base, and the slice touches neither the
  register, nor the table *Problems by cycle*, nor the reading of records. I set it aside as outside
  the slice: the second run of the directory, alone, passed all 363 tests.

## What I checked, and how

- **Against the task and the plan's section.** Image: `series_summary.cost_image`
  (`process-audit/series_summary.py:162-170`) gives one row `[repository, cycles, known, median]` for
  each repository with cycles, through `by_repository` (`:148-154`), which sorts the keys with
  `sorted()` as `repositories()` sorts the keys of the section *Repositories*
  (`process-audit/audit_count.py:582`); `Cycle.repository` is the key itself (`audit_count.py:794-795`).
  Comparison: `cost_comparison` (`series_summary.py:268-285`) makes, for each issue (the loop of
  `compare_series`, `version_analysis.py:950-954`), a pair for each key in both sides, in key order,
  each side its own cycles and Q3 against its own side before; a key on one side only gives no pair
  and no unknown value. Rows per version: `cost_rows` and `cost_falls`
  (`version_analysis.py:1044-1090`) give a row for each repository with cycles on each version, Q3
  against the dictionary of the medians of the version just before (not the last version that held
  the repository, as the plan's *Choices* settle), with the three reasons in *Unknown values*. Every
  version of a series holds at least one cycle (`process_versions` builds versions only from groups
  of cycles, `version_analysis.py:978-1003`), so `previous` is never an empty dictionary that would
  give a wrong reason. The headers of the three tables start with `Repository`
  (`audit_report.py:46-58`, `:89-94`); the series of the count of remarks, the mechanism measures and
  the gate times are untouched (their headers and functions are unchanged in the diff). The texts of
  `audit_count.py` (docstring `:149-164`, `:202-205`), `audit_report.py` (`versions_lines`) and
  `process-audit/SKILL.md` step 3 point 4 (`:231-257`) say what the code does.
- **Against WAY-339 row 5 and WAY-417.** The sentence at `foundations/decisions.md:8959` is what the
  cost tables now do for the cost (the gate total is slice 8). WAY-417's "a version against the
  previous version of its series" is read as the plan's *Choices* read it; the sentence is not
  restated differently anywhere in the change.
- **Lines `decision:`.** Each quotes the start of a sentence: "Only the cost and the total time of a
  run of the gate stand apart" begins `foundations/decisions.md:8959`, "The answer Q3, whether the
  median cost of a group is lower" begins `:9364`.
- **Changed existing tests.** Each changed expected table carries a comment naming its cause ("the
  task's To do 6, WAY-339"); no assertion was loosened. The one widened assertion,
  `assertIn("Version (commit)", versions[0][:2])` in `SeriesImages`, is followed by two exact
  assertions on the first header cell of the cost and of the count tables, so nothing is lost.
- **Tests fail for the behaviour.** The new tests read the costs written out by hand and say in a
  comment what a joint median would have given (60 against 80 and 15; one `no` for both), so they
  turn red when the split breaks. On the base they fail on the rows themselves (e.g.
  `['loop2', 'loop2'] != ['slow', 'slow']`, `[ ['loop2', …], ['the-way', …]] != [ ['6', '5', '60.000000']]`).
- **Trust boundary (`process-audit/audit_count.py`).** The only new text that reaches the result is
  the repository key, from the user's locations file, written through `table`/`cell`
  (`audit_report.py:316-340`), which writes a bar as `\x7c` and folds whitespace and control
  characters; `test_a_repository_key_with_a_bar_breaks_no_cell_of_the_tables_of_the_cost` checks it.
  A key that contains `version ` cannot break `unknown_field`: `VERSION_SUFFIX` (`version_analysis.py:105`)
  is anchored at the end and takes only the commit; a backtick in a key cannot reach `FIX_ISSUE`,
  which matches the backticked issue name before it. An empty key or a repository with no cycle gives
  no row (a repository in the locations file with no cycle — `the-way` in the integration tests — is
  absent from the exact expected tables). A series of one repository is every existing test. A
  repository whose costs are all unknown gives `unknown` and no division (`median_of` of an empty
  list is `None`; `test_a_repository_with_no_known_cost_has_a_row_with_no_median`). No line of a
  record reaches code of this slice.
- **Size.** `process-audit/version_analysis.py` 1090 lines (rule 1200); `cost_rows` 29 lines; the size
  and linter invariants pass in the `agent-instructions` run.
- **Own-work check of the executor.** It names Q3 against the same repository's row of the previous
  version as the requirement most likely missed, which is where the change is weakest, and its test
  (`test_each_repository_of_a_version_has_its_q3_against_its_own_row_of_the_previous_one`) would
  catch both wrong readings: v4's `product` row is `unknown` where a comparison with v2 would read
  `yes`, and v2's `product` row is `no` where a joint median would read `yes`. The four `CostFalls`
  tests were written after the code (on the base they stop on the import, which I confirmed); they are
  unit tests of a new function, and the integration tests that do fail on the base cover the same rule.
- **Walk.** The executor's judgment that the change alters the tables the count writes agrees with the
  diff; its rendered section (`reports/executor-7-walk-cost-section.txt`) shows the three tables as a
  reader sees them; the real data of case 6 is not reproduced, with its reason (private files).

## Checks run

| Check | Command | Exit | Result |
|---|---|---|---|
| tests of the summary, head | `python -B -m unittest discover -s process-audit -p "test_series_summary.py"` | 0 | 55 tests OK |
| tests of the summary, base with the head's test files | the same command in a worktree of `b2434c4c` | 1 | 15 failures, all on the rows of the cost (`.runs/reviewer-7/base-summary.txt`) |
| tests of the versions, base with the head's test files | `python -B -m unittest discover -s process-audit -p "test_process_versions.py"` in that worktree | 1 | 65 tests, 25 failures, 9 errors: 7 `ImportError` of `cost_falls` (the four `CostFalls` tests, one with four subtests), 2 `IndexError` on the missing seventh cell; the three new integration tests and the bar test fail on assertions (`.runs/reviewer-7/base-versions.txt`) |
| process-audit directory, head, first run | `python -B gate/run_tests.py process-audit` | 1 | 363 tests, 1 failure: `RegisterCount.test_a_table_of_weights_that_lacks_a_level_names_the_level` [a level missing], run beside the base run above (see *Declined to judge*) |
| that test alone, head | `python -B -m unittest test_audit_count.RegisterCount.test_a_table_of_weights_that_lacks_a_level_names_the_level` in `process-audit/` | 0 | OK |
| that test alone, base | the same in the base worktree | 0 | OK |
| process-audit directory, head, second run alone | `python -B gate/run_tests.py process-audit` | 0 | 363 tests OK (`.runs/reviewer-7/head-process-audit-2.txt`) |
| agent-instructions directory, head | `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests OK (linter, formatter, size) |
| foundation check, head | `python -B elements/common/foundation_check.py` | 0 | `0 errors` |

The tests of the versions at the head ran inside the process-audit directory runs.

## Reaches beyond the dispatch

- `process-audit/version_analysis.py:551-575` (`unknown_field`, `unknown_rows`) and `:102-105` (the
  patterns): to check that the value `cost falls, repository <key>, version <commit>` keeps one pair
  for each repository and reason and that an odd key cannot break the stripping.
- `process-audit/version_analysis.py:900-1019` (`fix_sides`, `compare_series`, `process_versions`):
  to check that the comparison is made for each issue and that a version always holds a cycle.
- `process-audit/audit_count.py:557-582` (`repositories`) and `:794-795` (the key of a cycle): the
  order of the keys.
- `process-audit/audit_report.py:110-145`, `:316-340`, `:437-467`: how the tables are written and
  whether another place shows a median of the cost joined over repositories (none: *Cost* is per cycle).
- `process-audit/series_summary.py:231-265` (`Comparison`, `falls_between`, `side_rows`).
- `process-audit/test_audit_count.py:4070-4105`: the test that failed once.
- A search of the whole tree for the headers of the cost tables, to find another reader of them
  (only `audit_report.py` and `test_process_versions.py`).

## Working copies

- A worktree of the base `b2434c4c` at
  `.runs/reviewer-7/base`, with the head's two test
  files copied in, to run the new tests on the base: removed with `git worktree remove --force` and
  `git worktree prune`.
- The outputs of the runs stay in `.runs/reviewer-7/`
  (`base-summary.txt`, `base-versions.txt`, `head-process-audit.txt`, `head-process-audit-2.txt`,
  `head-agent-instructions.txt`, `head-foundation.txt`): logs, not copies of code. The three the
  report relies on are kept beside it in `reports/`: `reviewer-7-base-run-summary.txt`,
  `reviewer-7-base-run-versions.txt` and `reviewer-7-head-process-audit-run-1.txt` (the run with the
  one failure).

## Unread material

- `process-audit/test_process_versions.py` and `process-audit/test_series_summary.py`: read in the
  diff and in the passages named above, not whole.
- `process-audit/version_analysis.py`, `series_summary.py`, `audit_report.py`, `SKILL.md`: read in the
  diff and the passages named above, not whole.
- `task.md` and `plan.md`: their passages read from the handoff's word-for-word copies, as the
  handoff directs.
- Everything else the handoff names was read whole: `record_reading.py:175-229`,
  `audit_count.py:100-219`, WAY-339, WAY-417, WAY-12, WAY-48, WAY-385, WAY-387, WAY-391, WAY-394 (at
  the current ranges), the three invariant ranges, `part_map.md:129-144`, `guidelines/coding.md`,
  `guidelines/coding-measuring-report.md`, `guidelines/coding-shared-module.md`, `guidelines/testing.md`.

## Searches not found or unclear

- Why `RegisterCount.test_a_table_of_weights_that_lacks_a_level_names_the_level` came back with an
  empty *Problems by cycle* once under load: not found; it does not reproduce alone.
- none other.
