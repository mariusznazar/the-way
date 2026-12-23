# Slice 4 report: the audit reads no mark of contradiction and no discarded attempt

**Status:** `done`

**Commits** (branch `task/audit-drop-two-measures`, on top of `42b6b2c1`):
- `1447912d` Stop the audit from reading the contradiction marks and the discarded attempt
- `afdeb67b` Remove the gate row helper that no test uses any more

## Files changed

| File | Added | Removed |
|---|---|---|
| `process-audit/audit_count.py` | 5 | 36 |
| `process-audit/record_items.py` | 29 | 170 |
| `process-audit/record_reading.py` | 3 | 10 |
| `process-audit/test_audit_count.py` | 26 | 1 (plus the gate row helper, 3 lines, in the second commit) |
| `process-audit/test_record_items.py` | 50 | 684 |

What changed:
- `record_items.py`: the reading of Q1 is gone (`read_contradiction`, the reasons of the item *Discarded attempt*, their markers and `ITEM_DISCARDED`). `Round` no longer has a contradiction field. The findings form matches the path alone, so an old `, contradiction yes` or `no` after the path is ignored and the round counts the same. The spec form and the review form are read as before. WAY-404 is no longer named here; the spec round is named by WAY-337.
- `record_reading.py`: `Cycle.contradiction` is gone; `process_questions` no longer reads the item *Discarded attempt*, so no record gives an unknown value for it.
- `audit_count.py`: the head comment loses the description of Q1 and of the answer of a cycle to it. The series of the count of remarks now compares Q2 only. The fix-round paragraph names WAY-337 instead of WAY-404.
- Tests: `DiscardedAttemptNotRead` is new. `test_a_record_that_lacks_every_line_and_item...` no longer expects an unknown row for *Discarded attempt*. `test_record_items.py` keeps only the reading of `Review rounds` (42 tests before, 13 after). The marked and unmarked forms are compared in the existing test `test_a_review_that_passed_with_no_fix_is_no_fix_round_and_a_mark_changes_no_share` and in the new `test_a_findings_sub_item_is_a_fix_round_with_or_without_its_old_mark`.
- Cause of the deleted tests (the guideline on changing an existing test asks for it): the requirement is item 2 of *To do* in `.runs/task-cycles/audit-drop-two-measures/task.md` (the passage at lines 35-42 of that file, which I read), with the sentence of WAY-337 "A reviewer marks no finding as a contradiction with the settlements, and the audit of the process does not ask whether such a contradiction came out only after the code was written."

## Checks (command and exit code)

1. Failing first: `python -B process-audit/test_audit_count.py DiscardedAttemptNotRead` on the base, before the code change: exit 1. The new test fails on the expected row: `the record holds no item Discarded attempt`, for 4 cycles. After the change: exit 0.
2. `python -B process-audit/test_record_items.py`: exit 0 after the change, 13 tests (42 tests before, exit 0).
3. `python -B process-audit/test_record_reading.py`: exit 0 before and after, 6 tests.
4. `python -B process-audit/test_audit_count.py` (background):
   - On the slice base, from an archive of `42b6b2c1` in `.runs/executor-4/base_src`: exit 0, 182 tests, 235 s.
   - After the change, the first time: exit 0, 183 tests, 306 s. After the second commit, a final run: exit 0, 183 tests, 180 s.
   - An earlier run on the base in the worktree itself showed 24 failures, all in `StagesForms` and `Times.test_a_changed_stage_module...`. That run overlapped with a second run of the same file that I had started in the same directory. The clean run from the archive has 0 failures, and no test fails after the change, so no failing test needed the base measure. Cause of the 24: not verified; a guess is that the overlapping runs shared some temporary state.
5. `python -B -m unittest discover -s process-audit -p test_process_versions.py` (background): base exit 0, 51 tests, 192 s; after the change exit 0, 51 tests, 183 s.
6. `python -B agent-instructions/test_size_invariant.py`: exit 0, 4 tests.
7. `python -B elements/common/foundation_check.py`: base exit 1 with 8 errors; after the change exit 1 with the same 8 errors. None of them is in a file of my change. They are in `process-audit/SKILL.md:230,305`, `task-cycle/review/SKILL.md:201`, `task-cycle/skill/SKILL.md:211,385,392`, `task-cycle/skill/correction.md:57` and `task-cycle/skill/reserved_return.md:36`, all of them `WAY-404` or `WAY-405` withdrawn, which Slice 5 changes. An earlier error in my test file (the quotation of a Rationale sentence, then one that does not begin a sentence) is fixed.
8. Ruff in the venv `.runs/executor-4/venv`, from `requirements-quality.txt`: `ruff check` on the five files and on `process-audit/`: exit 0, all checks passed. `ruff format --check` on the five files: all formatted. I ran `ruff format` once on the two test files; the base `test_audit_count.py` was already formatted, so only my lines changed.
9. No WAY-404 or WAY-405 in `process-audit/` except `process-audit/SKILL.md` (`git ls-files -- process-audit | xargs rg WAY-40[45]`).
10. No em dash or en dash in the added lines (the command of the prose guideline).

## Run on real records (WAY-437)

The-way has no walk (WAY-437), so the run on real records is the check of the script that reads the records. Command, for each run: `python -B <script> --locations <copy> --today 2026-12-23`. The copy of the author's locations file keeps every key but `audit_results`, which points at `.runs/executor-4/wyniki_base` (base) or `.runs/executor-4/wyniki_after` (after). The author's own results directory was not written.
- Base (`base_src`, the archive of `42b6b2c1`): exit 0, empty stderr, `Wrote count-2026-12-23.md and count-latest.md: 314 cycles in 2 of 2 repositories`.
- After the change (the worktree): exit 0, empty stderr, the same line.
- The two outputs differ in four lines only, all rows of *Unknown values* with the field `Discarded attempt`, which the after run no longer prints. Their counts: 18 (no item), 153 (*Review rounds* without sub-items), 4 (no marker), 49 (sub-item without a contradiction mark). The *Cycles* table is identical, so *Fix rounds* and the share of each cycle are equal to the base's.
- Time: each run about 5 minutes, run in the background next to the test runs.

## Own-work check (section 3)

- Requirement most likely missed: a record with the old marks must give the same fix rounds and the same share as the same record without them; and the command must read nothing from *Discarded attempt*.
- Checks: the existing subtests on the marked form (`test_a_review_that_passed...`), the new `test_a_findings_sub_item_is_a_fix_round_with_or_without_its_old_mark`, `DiscardedAttemptNotRead`, and the real-record diff above.
- Result: all pass; the real-record outputs agree on *Fix rounds* and the shares.

## Other places that state what changed

Searched the tracked files for `contradiction yes|no`, `Q1`, `WAY-404`, `WAY-405` and `Discarded attempt`. Changed: the five files of my *Change*. Named, not changed (outside my *Change*):
- `process-audit/SKILL.md:57, 210, 230, 261, 281, 285, 294-315` still describe Q1, the discarded-attempt reading and the WAY-404 and WAY-405 marks.
- `task-cycle/record_template.md:43-47` still writes the item *Discarded attempt* into the record. The audit no longer reads it.
- `process-audit/test_process_versions.py:41-50, 595, 725, 1376-1383`: fixtures that carry a `- Discarded attempt:` line. They test other things and still pass.
- `project-level/lead/conversation_template.md` uses `Q1` as its own identifier; it is unrelated to the audit's Q1.
- The eight foundation-check errors listed in check 7.

## Repeats of code

None taken over. `GATE`, `GATE_HEADING`, `GATE_TABLE` and `gate_file` stay in `test_audit_count.py`, because `GateTimesNotRead` still uses them. `gate_row` had no user left and went in the second commit.

## Unread material

- `.runs/task-cycles/audit-drop-two-measures/task.md`: read lines 30-60 only, which include item 2; the rest not read.
- `foundations/decisions.md` WAY-337 (9607-9708): read whole.
- `foundations/decisions.md` WAY-416 (9885-9963): read the first lines only, to 9895. The row 13 of the plan's foundation entries (the item *Discarded attempt* goes) is not checked against it.
- `foundations/decisions.md` WAY-437 (8160-8195): not read; the rule it carries is the one `task-cycle/change/walkthrough.md` states, and I followed that file.
- `foundations/part_map.md` 131-145: not read.
- `task-cycle/record_template.md` 68-99: not read.
- `process-audit/test_audit_count.py`: read 200-347 for the helper names only, 425-500, 1180-1214 and 1395-1470. Not read: the rest of the fix-round tests in 1095-1510.
- `task-cycle/change/walkthrough.md`: read lines 1-60 of 129. The rest is for products.
- Guidelines `coding.md`, `testing.md`, `prose.md`, `coding-measuring-report.md` and `coding-shared-module.md`: I read them after the code change, not before it. I checked the change against them: the prose guideline (no dash added, sentences as they stand), the coding guideline (comments say why, no history; formatter run), the testing guideline (the deletions are named above with their cause). No conflict found.
- `plan.md` *Choices*: not read; slice 4 names no choice.

## Searches not found or unclear

- Whether the record template should still write the item *Discarded attempt* now that nothing reads it: unclear; it is outside this slice.
- The cause of the 24 failures in the first base run: not verified (see check 4).

## Choices and their cost

- The findings form matches the path prefix only, so any text after the path is ignored, not only the old marks. This is the same as before the change. Cost: a typo in the mark (`, contradiction maybe`) still counts the round, as it did before.
- The helper `gate_row` went; the other gate fixtures stayed for `GateTimesNotRead`. Cost if wrong: none for the tests; the orchestrator can decide whether to move those fixtures.

## Questions

None.

## Working copies

- `.runs/executor-4/` held the venv, the archive of the base (`base_src`), the two locations copies, the two results directories and the logs. It was not a git worktree. Removed with `rm -rf` by its full path; the path no longer exists. Nothing remains of it, and no worktree was created or left behind.
