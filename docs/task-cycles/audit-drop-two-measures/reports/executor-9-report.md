# Executor of slice 9

**Status:** done with concerns

The concern: nine earlier cycles gain a share where the task counted eight (`sciany-drabiny` is the
ninth, see *Comparison*), and three *Verification* fields of the foundation outside my *Change* now
read wrong (see *Other places that state what changed*).

## Commit and files

`229ac336` Leave incomplete costs out of the medians and count them beside each median

| File | Added | Removed |
|---|---|---|
| `process-audit/series_summary.py` | 18 | 9 |
| `process-audit/version_analysis.py` | 7 | 5 |
| `process-audit/audit_report.py` | 14 | 2 |
| `process-audit/audit_count.py` | 7 | 3 |
| `process-audit/SKILL.md` | 12 | 3 |
| `process-audit/test_series_summary.py` | 56 | 15 |
| `process-audit/test_process_versions.py` | 112 | 46 |

## Changed expected values

Cause on the side of the requirement: Choice 3 of the plan and WAY-337 ("beside a median it shows the
number of cycles left out as incomplete"). Each expected row of a table of the cost gained one cell,
`0`, after the median. With it: the image header and width (4 to 5, `len(row)` 4 to 5), the version
rows' width (7 to 8), the index of Q3 in two tests (`row[6]` to `row[7]`) and the comparison header.
No assertion was removed or loosened.

## Checks

Failing runs first, before the code:

- `python -B process-audit/test_series_summary.py`: 46 tests, 3 failures, the three new tests of
  `IncompleteCost` (the incomplete cost entered the median).
- `python -B -m unittest test_process_versions.SeriesComparisons.test_an_incomplete_cost_enters_no_median_no_q3_and_neither_side_of_a_fix`
  (in `process-audit/`): 1 failure, no column `Cycles left out, cost incomplete`.

After the code:

| Command | Result |
|---|---|
| `python -B process-audit/test_series_summary.py` | exit 0, 46 tests |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py` | exit 0, 52 tests, on the committed content, about 150 s |
| `python -B process-audit/test_audit_count.py` | exit 0, 210 tests, 516 s; run before the later edits of comments and of one docstring in other files |
| `python -B agent-instructions/test_size_invariant.py` | exit 0 |
| `python -B elements/common/foundation_check.py` | 0 errors |
| `ruff check` and `ruff format --check` on `process-audit` (venv from `requirements-quality.txt`, ruff 0.17.1) | exit 0 |
| `git diff --quiet d4770acb -- task-cycle/cycle_stages.py task-cycle/stage_transcripts.py` | exit 0 |

Runs that failed and passed after a correction:

- The first run of `test_process_versions.py` after the code had 23 failures (old rows without the new
  cell) and 1 error (`SeriesComparisons` had no `cost_series`).
- The next had 4 failures: my bulk edit of the expected rows had also added a cell to rows of the
  mechanism measures. I restored the class `MeasureVersions` to its committed text.
- `foundation_check.py` showed 1 error: my `decision:` line quoted WAY-339 from the middle of a
  sentence. It now quotes the start of the sentence.

## Comparison on real records

The-way has no walk. The run on real records is this comparison (WAY-437).

How: `executor-9-compare.py` (beside this report) runs `audit_count.main` of one checkout with
`--locations` and `--prices` and writes each cycle's values unrounded. `executor-9-analyse.py` sets
the two files side by side. Its output is `executor-9-analysis.txt`. The base was a worktree of
`d4770acb`. Both runs took the price list `process-audit/price_list.md` of this branch (it differs
from the base's in wording only). Each locations file was a copy of the author's with the key
`the-way` / `audit_results` pointed at its own directory in `.runs/executor-9/`. Both runs ended with
exit 0 and read 317 cycles of 2 of 2 repositories. No result went to the author's directory of
results. No cost differs between the two runs.

Cycles whose record came after 2026-12-22, reported apart (6):

| Repository | Cycle | Share at base | Share after a review | After the human's remarks | Incomplete |
|---|---|---|---|---|---|
| loop2 | `drobne-usterki-ekranow` | known | known | known | no |
| loop2 | `zapis-po-zgubionej-odpowiedzi` | known | known | known | no |
| loop2 | `zapisy-miedzy-wersjami` | unknown | unknown | unknown | no |
| the-way | `cycle-rules-after-review` | known | known | known | no |
| the-way | `misleading-sentences` | known | known | known | no |
| the-way | `project-closing-fixes` | known | known | known | no |

Earlier cycles (311):

- **Sums:** 109 cycles have a share at the base, the number the task counted. In each, the sum of the
  two shares, or the share after a review alone (18 cycles), equals the base share. No known share was
  lost. Over all 114 known shares, the later cycles included, 108 are exactly equal and 6 differ by at
  most 1E-26, the last digit of the 28-digit division.
- **Marked incomplete:** exactly `wiedza` and `odrzucony-zapis-bez-utraty`.
- **Gains:** nine cycles gain a share. Eight are the task's: `mapy`, `przyciecie-komentarzy`,
  `siedziba-i-postac`, `testy-karty-i-python`, `ci-przy-pr`, `przywrocic-decyzje-drogi-agenta`,
  `spotkanie-rzemieslnika` (after a review alone) and `installer-preview-ignores-line-endings`.
- **The ninth** is `sciany-drabiny` (loop2, record of 2026-12-06), after a review alone. At the base
  the round `reports/review-correction-1-report.md` was tied to 1 subagent turn: only the message of
  the fix (stage 157) names that file. The second rule of WAY-438 now adds the turns whose handoff
  names it: `review-correction-1-handoff.md` (the review that wrote it, stage 155) and
  `fix-review-correction-1-handoff.md` (the review of its fix, stage 159). The round opens with a file
  that has no `findings` in its name, which the rule covers as "a file of that round". The share after
  the human's remarks stays unknown because no round opens with `correction-1-remarks.md`. The record's
  last copy is from 2026-12-06, so a later record does not explain the difference. Why the task's
  measurement of 2026-12-22 did not count it I did not establish; a guess: its prototype applied the
  second rule to files named `findings` alone. No code names a cycle.
- **Observed, not asked:** the task's *Context* speaks of 19 cycles with a known share and a file of
  the human's remarks that no round names. I find 18 with an unknown share after the remarks among the
  109. A search of the other 91 for such a file that no round opens with found none. Cause not
  established.

In the result of the run on this branch, the column `Cycles left out, cost incomplete` reads `2` in
rows of loop2 and `0` elsewhere.

## Own-work check

The requirement most likely unmet: an incomplete cost enters neither side of a comparison and decides
no Q3, on the path through the command and not in the functions alone. The check is the test
`test_an_incomplete_cost_enters_no_median_no_q3_and_neither_side_of_a_fix`: with the marked 1 dollar
taken in, the median after the fix would be 2 and Q3 `yes`; it shows `3.000000`, `1` left out and
`no`, in the image, the comparison and the version rows. It passes.

## Choices

- The column stands right after `Median cost (USD)`, before Q3. Rejected: last in the row. Cost if
  wrong: a column moves and the expected rows change.
- `known_costs` became `whole_costs`, with `left_out` beside it. Rejected: keeping the name, which
  would say "known" for costs that leave known ones out.
- The session says beside a quoted amount that it is incomplete, and how many cycles a median does not
  cover (`SKILL.md`). Rejected: describing the mark alone. Cost if wrong: two sentences to remove.

## Adaptations

`test_process_versions.py`: the new comparison test needed `cost_series` in `SeriesComparisons`,
borrowed from `ProcessVersions` as its other helpers are.

## Other places that state what changed

Searched the tracked files outside `docs/task-cycles` for "known cost", "median cost" and "incomplete
cost" (with any whitespace between the words), and `foundations/decisions.md` for "No invariant and no
test checks" beside "incomplete". Changed: the head of `audit_count.py`, the text of the result in
`audit_report.py`, the docstrings in `series_summary.py` and `version_analysis.py`, and `SKILL.md`.

Named only, outside my *Change*, in `foundations/decisions.md`:

- line 9983, *Verification* of WAY-417: "No invariant and no test checks that a median of the cost
  leaves out an incomplete cost." Tests now check it.
- line 9752, *Verification* of WAY-339: "... or that an incomplete cost enters neither group of a
  comparison." Tests now check it.
- line 9650, *Verification* of WAY-337: "No invariant and no test checks any part of this decision but
  the sub-item of a review ..." Tests of slices 6-9 carry `decision:` lines for sentences of WAY-337.

## Reaches beyond the dispatch

- `task-cycle/change/slice.md`: the method file sends a slice there.
- `process-audit/record_reading.py`, the parts on the mark, the shares and the tying of turns: to see
  that a marked cycle always has a cost, and to diagnose `sciany-drabiny`.
- `audit_count.py`, `main`: to write the comparison script.
- In loop2, read only: the record, `stages.md` and handoffs of `sciany-drabiny`, and the records of
  the known cycles for the files of remarks.

## Working copies

All stood in `.runs/executor-9/` of the worktree: the venv for Ruff, the worktree `base` of
`d4770acb`, two copies of the locations file, two directories of results, the edit and probe scripts
and logs. The worktree was removed with `git worktree remove --force` and `git worktree prune`, then
the directory. Nothing remains.

## Unread material

None of the files named in *Read* that bear on the change. Read in part:
`process-audit/test_process_versions.py` (the helpers, `CostFalls`, `SeriesImages`,
`SeriesComparisons` and, by search, the rows of the tables of the cost in the other classes).
`audit_count.py` was changed by search, with its head read around each place (lines 1-200, part of
them), not whole.

## Searches not found or unclear

- The method of the task's measurement of eight gains is not recorded, so the ninth could not be set
  against it.
