PASS 82df83c27084efae4cd3408a7394dcf5781b8c7e

Range `76a0803e..82df83c2`, one commit, one author, no spec and no plan.

## Findings

### Critical

none

### Important

none

### Minor

1. `process-audit/SKILL.md`, step 3, point 4, the `awk` command (`key = series`) - within the task,
   mandated by its item 2. The key of a comparison holds the number of the series. The number is a
   position (`enumerate` in `process-audit/audit_report.py:228` and `:292`), and `split_series` in
   `process-audit/version_analysis.py` cuts the versions in the order of their dates, so a cycle that
   is counted later but ran on an older version can add a series before others and renumber them.
   Each old comparison of a renumbered series is then listed as new. The replaced sentence looked
   for "the series of the same kind that begins at the same version", which does not move.
   Evidence: `reports/review-whole-probe.md`; on a copy of the count of 2026-12-26 with only the
   number of one cost series changed, the command printed 13 rows where nothing was new.
   Why Minor: across all the saved counts no series changed its start under its number, and no
   comparison stands in two series of one kind, so today the fault can only add rows, whose heading
   names the series, and cannot hide a new one.
2. `task-cycle/change/walkthrough.md:21`, `process-audit/record_reading.py:7` and
   `process-audit/SKILL.md`, step 3, point 4 ("Name the other series in one") - within the task. The
   inserted text leaves short lines in the middle of paragraphs ("report." stands alone on its line).
   The rendered text is right. Item 3 of the same task mends the wrapping of another paragraph.
   Evidence: the diff.
3. `process-audit/SKILL.md`, step 3, point 4, the `awk` command - within the task, mandated by its
   item 2 and row 2 of *Settlements to record*. WAY-38 has every script of the-way run on Python, and
   its *Rejected* turns down shell scripts, since they run differently on Windows and on Linux. The
   command is a program of twelve lines with a rule of its own, and no test covers it, so a change of
   the form of the count's tables can break it with no sign. The task weighed a separate script and
   refused it, without naming WAY-38. Why Minor: the command stands in a skill and is no script file,
   so the invariant `script-language` ("Every script git tracks is a Python file") holds; the skill
   names the shell; and the output is right on the real counts. Evidence: WAY-38; the runs below.

## Declined to judge

- `task-cycle/cycle_stages.py`, about line 68, a stale description: the task puts it out of scope,
  since a change of that file starts a new series of the cost.

## Parts neither checked nor named:

none. The altered binding sentences of WAY-436 have no invariant and no test. Its *Verification* has
an agent compare a change with pairs of examples. They cover the new cycle, the new comparison, the
answer turned from `unknown` to `no` and to `yes`, and the one sentence for the other series.

## Checks the product gives this review:

From `guidelines/testing.md`:

- The level of each new test - run: the path of a round is a unit test, the handoff given to two
  turns needs a git repository and stands beside its like. Both at the lowest level that shows the
  break.
- The source of each expected value - run: `task-cycle/record_template.md` for the first; WAY-438 and
  the sum 3250 of 11250 written in a comment for the second.
- Inputs and expected values written out - run, met.
- Changed existing tests - run: only comments and docstrings changed, no assertion.
- Behaviour, not implementation - run: met; the first test also looks for the words "names no
  findings file" in the reason, as its neighbours in the file do.
- Trust boundaries - run: no code changed at the boundary (syntax trees below).

From `guidelines/coding.md`:

- Linter, formatter and size - run, through `gate/run_tests.py agent-instructions`, exit 0. No
  comment that turns off a rule or the formatter was added.
- Comments - run: the changed descriptions agree with `unseen_corrections`, `tie_by_handoff`,
  `process_versions` and `split_series`.
- How a script starts and ends, a missing field - run: the change touches neither.

From `guidelines/prose.md`: the new and altered sentences compared with each rule - run, no finding.
The search for dashes gives one line, in the `awk` command itself.

## Against the task

Items 1-7 and rows 1-4 of *Settlements to record* are met. The command in the skill gives what the
acceptance criterion asks. The text of item 6 stands word for word. Item 3 changes no word of the old
*Rejected*; the added "For a comparison whose answer was `unknown`: unknown." is true to the task,
whose question on that point keeps no way not chosen. The list of item 4 is done and no other stale
place was changed. No invariant test was changed and no reserved choice taken.

The author's own-work check fits: its second case covers the change from `unknown` to a known answer,
which the real counts do not hold. I repeated it on inputs of my own.

## Structure

No file crosses a threshold: `audit_count.py` 885 to 886 lines, `record_reading.py` 1099 to 1100,
`version_analysis.py` 1044 to 1044, of 1200. No function grew in code. No code was moved because of a
threshold.

## Checks run

| Check | Result |
|---|---|
| `git rev-parse HEAD` | the head given |
| The command cut out of `SKILL.md`, on the counts of 2026-12-22 and 2026-12-26 (read only) | exit 0, 214 rows: 13 of cost series 8, 6 of count series 66, 195 of mechanism series 8 |
| The same on 2026-12-19 and 2026-12-22 | 0 rows |
| The same on a copy with one `unknown` turned to `yes` in each of the three kinds | exactly those 3 rows; the reverse direction gives 0, as do identical files |
| `git diff --quiet 76a0803e 82df83c2 -- task-cycle/cycle_stages.py task-cycle/stage_transcripts.py` | exit 0 |
| Syntax trees of the three changed scripts without docstrings, base against head | equal, so no behaviour changed at the trust boundary |
| `python -B -m unittest` in `process-audit/`: `test_record_items`, `test_audit_count.Cost`, and the two other tests with changed comments, `test_a_changed_stage_script_...` and `test_the_count_of_remarks_...` | 108 tests, OK, 105 s |
| New unit test with `is_report_file` taken out of `round_of` | fails (3 subtests) |
| New cost test with `indexes[:2]` made `indexes[:1]` | fails |
| `python -B gate/run_tests.py agent-instructions` | 53 tests, OK |
| `python -B gate/run_tests.py elements/common` | 329 tests, OK |
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B instruction-files/check_instructions.py` | exit 0, 0 errors, 0 warnings |
| `python -B task-cycle/change_file_sizes.py 76a0803e 82df83c2` | exit 0 |
| Search for other places by the old phrases ("three questions", "four kinds", "other two groups", "two other files", "last 30", "earlier count", "new comparison", "on a real record") | no stale place left |

Not run:

- The whole gate, by the handoff.
- The rest of the `process-audit` tests: the syntax trees show no change of code. The author reports
  all 344 as passed.
- `audit_count.py` on real records, for the same reason. The author's run is taken from its report
  and not verified.

No check ran longer than 15 minutes.

## Reaches beyond the dispatch

The dispatch names no foundation; the selection is mine. Outside it I read the binding sentences and
*Verification* of WAY-428, to judge the line added to *Rejected*, and the whole of WAY-38, to judge the
`awk` command (Minor 3).

## Working copies

`.runs/review-whole/` held a worktree of the head (`head`), the index, the probe scripts and changed
copies of a count. The worktree was removed with `git worktree remove --force` and pruned, and the
directory was removed. `reports/review-whole-probe.md` stays, with prepared input only.

## Unread material:

Of the 40 decisions the index lists in full I read 10 whole: WAY-337, WAY-339, WAY-350, WAY-416,
WAY-417, WAY-424, WAY-435, WAY-436, WAY-437, WAY-438. Decisions that bear on the change and stayed
unread: none. WAY-38, listed there by heading alone, was read whole besides these 10. Of the
invariants I read whole those that name `process-audit`, and the sentences of those whose *Part* is
`every`; a filter cut the end of `skill-entry-points` and the sentence of `cross-part-imports`, and
the change touches no description of a skill and no import. Of the part map I read the entries
`decisions`, `task-cycle` and `process-audit`, and of the glossary `files test` and `git test`.
Guideline files not read whole: none of `coding.md`, `coding-measuring-report.md`,
`coding-shared-module.md`, `testing.md` and `prose.md`.

## Searches not found or unclear:

none
