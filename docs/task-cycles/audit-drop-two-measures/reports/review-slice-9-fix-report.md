PASS e1504495845c6f657a6bb0cd42e5268e2ef1b641

Review of the fix of `reports/review-slice-9-findings.md`, range `229ac336..e1504495`, one commit.

## Findings of the file

**I-1: fixed.** `tie_by_handoff` (`process-audit/record_reading.py`) now looks in a handoff only for
the files of a lacking round that have `findings` in their name and for the human's remarks, as the
orchestrator decided.

- The record of `sciany-drabiny` now gives both shares as unknown, the round tied to 1 turn: all three
  lines of `reports/review-slice-9-probe-sciany.py`.
- `executor-9-analyse.py`'s output for the fixed head (`fix-slice-9-analysis.txt`) gives exactly the
  eight gains of the task, no difference in the sums, no loss, the two named cycles marked and no cost
  changed.
- On the real records the second rule adds a turn to 7 rounds, and none of those turns is the review
  that raised the round's findings, by the stage names: each is a fix, the author, or the review of a
  fix or of a correction. Evidence: `review-slice-9-fix-probe-handoffs.py` and its output
  `review-slice-9-fix-probe-handoffs.txt`.

One limit of the rule, which is no defect on today's records: a handoff that tells a reviewer to write
a file named `findings` would still tie that reviewer's turn to the round, where the round lacks a
turn.

## The fix diff

No new Critical, Important or Minor finding.

- Tests: the two new tests take written-out shares. Each failed before the fix with 73.3%, the value
  with the raising review counted (`fix-slice-9-red.log`). The first holds that a file that only
  opens a sub-item counts in no handoff, the second that a findings file in the text of such a round
  still does. The half on the human's remarks is held by the earlier test of a tie to a correction by
  its handoff; the fix report shows it red without that half. No existing test changed.
- WAY-438: the altered sentence agrees with the code. Its parts have the tests above (WAY-419). A
  round holds a file of remarks only where the sub-item opens with it (`record_items.py`,
  `fix_round`), so the words "that opens its sub-item" are true.
- Other places (WAY-420): I searched the tracked files outside `docs/task-cycles` for "handoff names",
  "handoff file names", "handoff rule", "by its handoff", "whose handoff" and "turn's handoff". Each
  place that states the second rule is changed: WAY-438, `audit_count.py` (head), `audit_report.py`,
  `process-audit/SKILL.md` and the docstring. The *Verification* example of WAY-438 and the rule of
  the incomplete cost stay true.

## Notes outside the fix diff

They block nothing.

- The *Verification* of WAY-438 still says that no test checks any part of it, and tests now carry its
  `decision:` lines. It joins the three fields of WAY-337, WAY-339 and WAY-417 that the return step
  corrects.
- The head of `audit_count.py` calls the file that opens a sub-item a findings file of the round, while
  WAY-438 calls a findings file only one with `findings` in its name. The sentence is older than this
  fix.

## Declined to judge

- The two notes above: outside the fix.

## Checks

All from the worktree root, on the head.

| Check | Result |
|---|---|
| `python -B process-audit/test_audit_count.py` | exit 0, 212 tests, 379 s |
| `python -B process-audit/test_series_summary.py` | exit 0, 46 tests |
| `python -B agent-instructions/test_size_invariant.py` | exit 0 |
| `python -B elements/common/foundation_check.py` | 0 errors |
| `ruff check` and `ruff format --check` on `process-audit` (venv from `requirements-quality.txt`) | exit 0 |
| Added lines with a dash in the range | none |
| `python -B reports/review-slice-9-probe-sciany.py` | exit 0, as above |
| `python -B reports/review-slice-9-fix-probe-handoffs.py`, with a locations copy whose `audit_results` lay in my directory | exit 0, 317 cycles in 2 of 2 repositories |

- Run on a real record (WAY-437): the fix agent's comparison and my two probes.
- Not run: `test_process_versions.py`, since the fix changes nothing it reads but one sentence of the
  result's text (the fix report gives exit 0, 52 tests); the run at the base of the comparison, which
  the fix cannot change.
- No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `process-audit/record_items.py`, `is_findings_file`, `is_remarks_file` and `fix_round`: what the new
  filter lets through.
- `process-audit/test_audit_count.py`, the helpers of `Cost` near the new tests: to check their
  expected values.
- The author's locations file `~/.the-way/locations.json`: copied for my probe. Nothing was written to
  the directory of the audit's results.

## Working copies

`.runs/review-slice-9/` in the worktree held a locations copy, a results directory, the Ruff venv, the
probe and logs. I removed it whole. The probe and its output are kept in `reports/`. The second probe
writes into `.runs/review-slice-9/` and reads its locations copy there, so a rerun needs that
directory and copy again.

## Unread material

None of the dispatch: the findings file, the fix report, `task-cycle/review/fix.md` and the fix diff.
`executor-9-compare.py` and `executor-9-analyse.py` I read in the first review.

## Searches not found or unclear

none
