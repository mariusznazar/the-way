PASS 611539ea293c4d2c18dee16bd9b273d6e2bdee3c

# Review of the fix of slice 8, range 5df5b7a8..611539ea (one commit)

## Findings of `reports/review-slice-8-findings.md`

### 1. The cache of handoffs keeps every set of names: fixed

- `handoff_reader` no longer has `@cache`. In `unseen_corrections` and `tie_by_handoff` one handoff's whole set is held at a time; only subsets of the wanted paths stay.
- Evidence: the same input as before (one 1.07 MB blob under 10 and 40 paths) retains 0.0 MB after the reads, against 56 MB and 223 MB before, with a peak of 7 MB for both.
- A handoff may now be read twice in a cycle that marks nothing. That costs time only, at most twice the reads.
- `test_the_reader_of_handoffs_keeps_no_set_of_names_it_gave` holds it.

### 2. A cost marked although the list of files is cut at 20: fixed

- `unseen_corrections` marks nothing where a subagent turn's cell holds `MAX_FILES_NAMED` files or more. The stage report writes a cut list at exactly 20, and nothing else in the writing of the cell shortens it.
- Evidence: `test_no_cost_is_marked_where_a_cell_holds_as_many_files_as_the_report_keeps` passes, with 20 files (no mark) and 19 (mark).
- The price, a turn given exactly 20 files leaves a missing correction unmarked, does not touch today's records: the largest cell in the stage reports of the history is 7 files in loop2 (261 reports) and 4 in the-way (225). So the two cycles the task expects to be marked stay unaffected by this condition (`reports/review-slice-8-fix-probe-cells.txt`; run with `python -B <path>` from the worktree's root).

The two Minor findings of the first review were not in the findings file and are not judged here.

## New in the fix diff

### Minor: one line of the description at the head of `audit_count.py` is 162 characters long

`process-audit/audit_count.py`, the exception added to *whether that cost is incomplete*: the sentence was not broken again, so one line runs far past the width of the lines around it. The formatter does not reflow docstrings, so ruff passes. Blocks nothing.

No new Critical or Important finding. No code made to pass a test. No existing test was changed. No other place states what the fix altered and was left unchanged (searched for `turns were given`, `Nothing is marked` and `read once` outside `docs/`); `process-audit/SKILL.md` does not describe the mark yet, which is Slice 9's by the plan.

## Declined to judge

none

## Checks

| Check | Exit or result |
|---|---|
| `python -B process-audit/test_audit_count.py` | 0, 210 tests OK (391 s) |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py` | 0, 51 tests OK (157 s) |
| `python -B agent-instructions/test_size_invariant.py` | 0, OK |
| `python -B elements/common/foundation_check.py` | 0, 0 errors |
| `ruff check process-audit`, `ruff format --check process-audit` (venv from `requirements-quality.txt`) | 0, 0 |
| dashes in added lines (`grep` over the diff) | 0 |
| memory probe of finding 1 (the input of the first review's probe) | 0.0 MB retained |
| largest cell *Files named* over the histories of loop2 and the-way | 7 and 4 |

No run of the audit on real records, as WAY-437 does not repeat it for a fix; the probe of the cells stands in for the one question the fix raises there. The product's gate was not run, as the handoff asks. No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `task-cycle/stage_transcripts.py` and `task-cycle/cycle_stages.py`: where and how the list of files is cut and written.
- The git history of loop2, read only: the size of the cells.

## Working copies

`.runs/review-slice-8/` of the worktree (a venv, two probe scripts, test logs): removed. The probe of the cells is kept as `reports/review-slice-8-fix-probe-cells.txt`.

## Unread material

`none` of the findings file and the fix report. `process-audit/test_audit_count.py` and `audit_count.py` were read in the diff, not whole.

## Searches not found or unclear

none
