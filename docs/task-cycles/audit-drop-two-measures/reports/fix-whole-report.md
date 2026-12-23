# Report: fix of the Minor findings of the review of the whole change

**Status:** done

Commits, on `3e4e803e`:

- `b389989f` Fix the Minor findings of the review of the whole change
- `9cb5f728` Name only the failed handoff in the test of a git failure on a handoff

## Findings

All fourteen are fixed. I hold none of them wrong.

1. Fixed. `tie_by_report` no longer leaves out a turn that names the file another round opens with.
   New test `Cost.test_a_later_turn_is_tied_by_a_report_also_where_it_names_what_opens_another_round`.
   The review's probe now prints `[2, 3]` in both cases.
2. Fixed. New case "it names a review's findings file" in
   `test_a_later_turn_is_not_tied_by_a_report_where_the_rule_does_not_reach_it`. The remarks half
   was already held by the case "it names the human's remarks". The `openings` half is gone, and
   the test of finding 1 holds that it stays gone.
3. Fixed. A marked cycle whose rounds cannot be read has a row `Fix rounds` in *Unknown values*
   with the reason of the record.
4. Fixed. The reason of a round that lacks a turn now ends with "the handoff file `...` could not
   be read" (with "and N more" where there are several). It covers every unreadable handoff, not
   the git failure alone.
5. Fixed in `process-audit/SKILL.md`.
6. Fixed in `process-audit/SKILL.md`, the text of *Cost* and the head of `audit_count.py`, which
   said the same.
7. Fixed by removing the line `decision:`. I did not put the sentence on the contradiction in its
   place: code that goes against "the audit does not ask" would not turn this test red.
8. Fixed: `(WAY-350)`.
9. Fixed: "for the mechanism measures".
10. Fixed in the three instruction files. `task-cycle/cycle_stages.py` is unchanged.
11. Fixed.
12. Fixed: the comment on `MAX_DIRECTORIES` now gives its reason.
13. Fixed. Wrapping only, no word changed by it.
14. Fixed. Two new tests:
    `test_the_reason_of_two_missing_corrections_names_the_first_and_counts_the_other` and
    `test_a_record_that_cannot_be_read_still_has_its_cost_marked_and_says_why_no_rounds`.

## Effect of finding 1 on the real records

I ran the audit on `3e4e803e` and on `9cb5f728`, each with its own copy of the locations file whose
`audit_results` lay in my directory. Both exit 0 with 318 cycles. No row of any table differs, so
no cycle has a different value. The two marked costs, the gained shares and the sums therefore
stand as the review measured them on `3e4e803e`.

## Changed `decision:` lines and invariant tests

- Removed: the line quoting WAY-337 on
  `RoundSubItems.test_a_findings_sub_item_is_a_fix_round_with_or_without_its_old_mark`.
- Added: one for WAY-438 on the test of finding 1, one for WAY-337 on the unreadable-record test.
- `test_a_handoff_that_cannot_be_read_ties_no_turn_and_ends_the_run_in_no_error` (invariant
  `audit-count-refuses-record-links`) gained an assertion on the reason. None was weakened.
- `test_audit_series_scripts.py` (invariant `audit-series-script-paths`): the dash of its
  docstring only.
- `test_a_git_failure_on_a_handoff_ties_no_turn_and_the_count_goes_on`: gained an assertion, and
  its copy now holds `review_handoff.md`, so that the git failure is the only unreadable handoff.
- `test_a_later_turn_is_not_tied_by_a_report_where_the_rule_does_not_reach_it`: each case now
  gives its number of fix rounds. No earlier expected value changed.

## Checks

Failing runs, before the code of findings 1, 3 and 4:

- `python -B -m unittest test_audit_count.Cost -k later_turn -k handoff -k correction -k record_that`
  (from `process-audit/`): exit 1, 7 failures and 1 error, each on the new assertion. The test of
  "and N more" passed there, since it holds an existing branch.

Mutations of `record_reading.py`, each restored afterwards, each run on the one test that holds it:

| Mutation | Result |
|---|---|
| `is_findings_file(path)` removed from `tie_by_report` | exit 1, case "it names a review's findings file" |
| `is_remarks_file(path)` removed there | exit 1, case "it names the human's remarks" |
| "and N more" removed from `first_of` | exit 1 |
| guard `if record_lines is not None` of `refreshed` removed | exit 1, `TypeError` |

One run failed after my first commit: `test_audit_count.Cost` with `test_record_items`, exit 1,
one failure, the assertion of the git-failure test described above (the reason rightly said "and 1
more"). `9cb5f728` corrects the test. The whole suite below ran after that commit.

After the last edit, on `9cb5f728`:

| Command | Exit |
|---|---|
| `python -B -m unittest discover -s process-audit -p 'test_*.py'` (342 tests, 13 min 28 s) | 0 |
| `python -B -m unittest discover -s agent-instructions -p 'test_*.py'` (53 tests) | 0 |
| `python -B process-audit/audit_count.py --locations <copy>` (about 7 min 30 s) | 0 |

Before the second commit, which changed only `test_audit_count.py`:

| Command | Exit |
|---|---|
| `python -B elements/common/foundation_check.py` (0 errors) | 0 |
| `python -B agent-instructions/test_size_invariant.py` | 0 |
| `ruff check` and `ruff format --check` (ruff 0.17.1) on the changed `.py` files | 0 |
| the same two on `test_audit_count.py` after the second commit | 0 |
| `git diff --quiet d4770acb -- task-cycle/cycle_stages.py task-cycle/stage_transcripts.py` | 0 |

The gate whole was not run, as the handoff says.

## Own-work check

The requirement most at risk was "If you drop the condition ... report every cycle whose value
differs", with the acceptance criteria still holding. Check: a comparison of every table row of
the two real runs. It showed no difference.

The-way has no walk (WAY-437). The script reads records, and its run on the real records is given
above.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| The unread handoffs are noted by a wrapper in `fix_rounds_shares` | a further value returned by `tied_turns` and `tie_by_handoff` | a signature change |
| The note names every handoff that could not be read | only git failures, which `handoff_reader` would then have to tell apart | a reason names a handoff missing from the copy |

## Left for the return step

*Verification* of WAY-438: a test now holds "names neither a review's findings file nor the human's
remarks" (both halves), and one holds that a turn naming another round's opening file is tied.

## Other places that state what changed

Searched over the files git lists, with any whitespace between words: "names a findings file",
"names no findings file", "no findings file and", "neither a findings", "round opens with",
"ties a turn", "ties their turns", "WAY-337) ties", "at most once", "no file of the copy".

- Changed: `process-audit/SKILL.md`, the text of *Cost* in `audit_report.py`, the head of
  `audit_count.py` (the tie by the remarks file, and the reason on an unread handoff),
  `task-cycle/skill/SKILL.md`, `correction.md`, `spec_review.md`.
- Only named: `task-cycle/cycle_stages.py:68-69`, which cites WAY-337 for the tie and must not
  change (WAY-339).
- No repeat of code was added.

**Defects left uncorrected:**

- `process-audit/audit_report.py:415` and `process-audit/audit_count.py:88` say that *Fix rounds*
  is the number of findings files that *Review rounds* names. A correction opens with the human's
  remarks, which is no findings file by WAY-438, and it is counted.
- The same wording stands in `record_reading.py`, in the reason "the round of the findings file
  `...`" of `fix_rounds_shares`, which also names a remarks file, and in the head of
  `audit_count.py`, "names a round otherwise than by its findings file".
- `process-audit/record_reading.py`: `unseen_corrections` and `tie_by_handoff` each read the
  handoffs, so one can be read twice for a cycle. The plan's slice 6 says at most once. The
  reader keeps nothing on purpose (WAY-48), and no value is affected.

**Unread material:**

- The handoff names no foundation entry. I read `task.md`, `plan.md`, the review's report, the
  findings and the probe whole, and the coding, testing and prose guidelines whole. The
  `coding-<kind>.md` files were not read.

**Searches not found or unclear:**

none

## Reaches beyond the dispatch

- WAY-337 and WAY-438 in `foundations/decisions.md`, for the wording of the tie and the quotes of
  the `decision:` lines.
- The locations file in the user's home directory, read by a script to make the two copies for the
  real runs. It printed key names and no values.

## Working copies

All stood under `.runs/fix-whole/` of the task's worktree: the git worktree `base` of `3e4e803e`,
a virtual environment, two copies of the locations file, the results of the two real runs and my
edit, test and comparison scripts. All removed, and `git worktree prune` run.
