FAIL 5df5b7a8ebf2c26e3daa36722e4d5b061347a156

# Review of slice 8, range 80f90dc2..5df5b7a8 (one commit)

The probe of findings 1-3 is `reports/review-slice-8-probe.txt` (a Python script; run it with `python -B <path>` from the worktree's root).

## Critical

none

## Important

### 1. The new cache of handoffs keeps every handoff's whole set of names: memory grows with handoffs times names (trust boundary)

- Place: `process-audit/record_reading.py`, `handoff_reader`, the `@cache` on `names`, read by `unseen_corrections` for each handoff that a turn names.
- What is wrong: before this slice each set was freed after `tie_by_handoff` intersected it with the few wanted paths. Now each whole set stays until the cycle is read. A crafted copy can hold thousands of paths `reports/handoff-<i>.md` that point to one blob of up to `MAX_BYTES` (4 MiB), with a `stages.md` that names them all. A cycle with one unnamed file of remarks then reads and keeps them all.
- Why it matters: the records are untrusted input (WAY-48; the comment above `tied_turns` states that no crafted record may make the count grow with the product of the two). A `MemoryError` is not caught, so one record ends the whole audit, not one cycle.
- Evidence: the probe calls `handoff_reader` with one 1.07 MB blob under many paths. It retains 56 MB for 10 handoffs and 223 MB for 40 (about 5.6 MB each). By extrapolation, not measured: about 22 MB each at 4 MiB, so about 22 GB for 1000 handoffs.
- Direction: keep no whole set, for example drop the cache, or cache only what is asked for (the names intersected with the wanted paths).

### 2. A cost is marked although `stages.md` does not give all the files a turn was given (list cut at 20)

- Place: `process-audit/record_reading.py`, `unseen_corrections`.
- What is wrong: `task-cycle/stage_transcripts.py` `files_named` keeps at most 20 files of a message in *Files named*, and the stage report then warns "the rest are left out of *Files named*". A file of remarks named 21st or later, and in no readable handoff, gives a mark.
- Why it matters: WAY-337, written by this task, says "nothing is marked where that report does not give the files that the turns were given", and its *violates* list names exactly that mark. The new text in `audit_count.py` ("Nothing is marked where the files the turns were given are not all known") is also false for this case. To do 5 asks the same.
- Evidence: the probe's `test_probe_truncated_cell` (20 other files, then the remarks, cut by the real `files_named`) gives `0.009000 (incomplete)`. No stage report in the history of the-way or loop2 holds the warning today (`git log --all -G"name more than 20 files"` over `docs/task-cycles/*/stages.md`: nothing), so the case has not happened yet.
- Direction: treat a cell of 20 files, or a report with that warning, as not giving all the files. Add a test.

## Minor

### 3. `Fix rounds` reads `unknown` with no reason anywhere for an incomplete cycle whose rounds cannot be read

- Place: `add_cost`, `rounds, _ = review_rounds(...)` in the `if unseen:` branch.
- Before, the record's reason stood under the two shares. Now both shares carry the reason of the mark (as choice 2 asks), and the reason of the rounds is dropped. The report's own new sentence says that `unknown` has its reason in *Unknown values*.
- Evidence: `test_probe_prose_rounds_reason`: the row reads `0.011250 (incomplete)`, `unknown` rounds, and no row of *Unknown values* mentions `Review rounds`. The case "rounds in prose" of the new test expects the count `unknown` and checks no reason for it.

### 4. No test holds the executor's first choice

- A cycle whose `cycle.md` cannot be read, with an unnamed file of remarks, is marked. No new test covers it, and none covers "and N more" in the reason of the mark (broader coverage).

## The executor's choices and the changed test

- Choice 1 (unreadable `cycle.md`: marked): accepted. WAY-337 and To do 5 exempt a correction that is *given* as `target-branch · none`; an unreadable record gives none. The mark is about the turns, which were read.
- Choice 2 (only subagent turns count): accepted. The stage report leaves *Files named* empty on the orchestrator's rows, so counting them would add nothing on a real report, and WAY-337 speaks of the message or handoff that sets a turn working.
- Changed test `test_a_file_of_remarks_that_no_round_opens_with_leaves_the_share_after_them_unknown`, case "a second correction beside a recorded one": justified by To do 5. It still holds what it held (the share after a review stays given, the share after the remarks is unknown where record and stages disagree). The old input's new outcome is held by `test_each_correction_is_checked_apart`. Nothing is weakened.
- Changed invariant test: `audit-count-refuses-record-links` gains `test_a_handoff_that_cannot_be_read_leaves_the_cost_unmarked` (an added test, none changed).

## Run on a real record (WAY-437)

The author's claim holds. My own run on the real records (exit 0, 316 cycles in 2 of 2 repositories) marks exactly two, both of loop2: `odrzucony-zapis-bez-utraty` (128.864292, 6 rounds) and `wiedza` (72.077782, 5 rounds), both for `reports/correction-1-remarks.md`. The author counted 315 cycles; the history has gained one since.

## Declined to judge

- The medians, Q3 and the comparisons still hold the incomplete amounts, and `process-audit/SKILL.md` does not describe the mark: Slice 9 by the plan.
- *Verification* of WAY-337 still says that no test checks any part but the sub-item of a passed review, while tests now carry `decision:` lines for other parts: an entry the return step writes or corrects, and earlier slices already added such lines.

## Checks

| Check | Exit or result |
|---|---|
| `python -B process-audit/test_audit_count.py` | 0, 208 tests OK (355 s) |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py` | 0, 51 tests OK (145 s) |
| `python -B agent-instructions/test_size_invariant.py` | 0, 4 tests OK |
| `python -B elements/common/foundation_check.py` | 0, 0 errors |
| `ruff check process-audit`, `ruff format --check process-audit` (venv from `requirements-quality.txt`) | 0, 0 |
| `python -B process-audit/audit_count.py --locations <copy with audit_results in .runs/review-slice-8/results>` | 0; the two marks above (07:05:18-07:13:39, beside the test runs) |
| the probe | findings 1-3 reproduced |

A first start of the real run found no locations file (the script that writes it had not run); the command refused with "the locations file does not exist" and wrote nothing. The product's gate was not run, as the handoff asks. No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `process-audit/record_items.py` (whole): the exception and `files_in`.
- `task-cycle/stage_transcripts.py` (`files_named`) and `task-cycle/cycle_stages.py` (the text and writing of *Files named*): what a real `stages.md` gives.
- `process-audit/version_analysis.py` (`withdraw_values`, `note_changed_tools`): the withdrawal of the mark.
- WAY-438 (given in the handoff's ranges) and the *Choices* of the plan.
- The git history of loop2, read only: the truncation warning and the names of the two marked cycles.

## Working copies

`.runs/review-slice-8/` of the worktree (a venv, the copy of the locations file, the results of the run, the probe, logs): removed. The probe is kept as `reports/review-slice-8-probe.txt`.

## Unread material

`process-audit/test_audit_count.py` was read in its diff and helpers, not whole; `audit_count.py`, `version_analysis.py`, `record_reading.py` in the passages the change reaches. The five guideline files, the part-map entry, the invariant and the record-template item were read whole; the added lines hold no dash (`grep` over the diff: 0). Against the guidelines I found no departure beyond the findings above.

## Searches not found or unclear

none
