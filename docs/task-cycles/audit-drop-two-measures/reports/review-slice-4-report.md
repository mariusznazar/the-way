FAIL afdeb67bb02504d419a6872028344ac1d90d7c6e

# Review of slice 4: the audit reads no mark of contradiction and no reason of a discarded attempt

Range: `42b6b2c1..afdeb67b` (two commits, `1447912d` and `afdeb67b`). `git rev-parse HEAD` of the worktree equals the head.

The code change does what the slice goal says. One blocking finding lies in the removed tests.

## Important

### I1. Removed tests held behaviour the task keeps: how `item_texts` cuts an item

- **Place:** `process-audit/test_record_items.py`, the removed class `DiscardedAttemptReason`, among it `test_an_item_in_a_code_fence_is_not_read` and `test_a_line_at_the_margin_ends_the_item_and_a_continuation_written_there_is_not_read`. The code they held is `process-audit/record_items.py`, `item_texts`.
- **What is wrong:** these tests read through `read_contradiction`, but they also held two rules of `item_texts`. An item in a code fence is not read. A line at the left margin, after a bare CR too, ends the item. `item_texts` stays, and `record_reading.py` reads the items *Plan* and *Slices returned too large* through it, which give the answer Q2. No test holds either rule now.
- **Why it matters:** `record_items.py` is a named trust boundary and reads untrusted text from git history. A later change can make a quoted, fenced `- Plan:` line double the item, or let an item swallow lines past the margin, and every test stays green. The cause the author gives for the deletions, item 2 of *To do*, does not reach these two rules (`guidelines/testing.md`, `### Changing an existing test`).
- **Evidence:** `reports/review-slice-4-probe.py` applies each mutation. `m2` makes `item_texts` read fenced items. `m3` replaces `break` with `continue` at the margin. On the head, each of the two passes `test_record_items.py`, `test_record_reading.py`, `test_audit_count.py` (183 tests) and `test_process_versions.py` (51 tests). On the base `42b6b2c1`, each of the two makes `test_record_items.py` exit 1.
- **Fix direction:** a short test for each rule, on `item_texts` itself or through `read_plan` or `read_too_large`.

Contradiction: no

## Minor

### M1. A `decision:` line quotes a sentence the test does not check

`process-audit/test_record_items.py`, `test_a_findings_sub_item_is_a_fix_round_with_or_without_its_old_mark`. The line quotes from WAY-337 "A round whose sub-item opens with the file `reports/correction-<n>-remarks.md` is a correction after the human's remarks". The test uses no such file and makes no difference between the two kinds of round. A review that looks for the test of that sentence by its `decision:` line would find this one and take the sentence as held (WAY-419). The line should go, or quote a sentence that the test checks.

### M2. The unit case of a findings path outside `reports/` went with the mark

`process-audit/test_record_items.py`, `SUB_ITEMS_IN_NEITHER_FORM` lost ``findings `notes/a.md`, contradiction yes: x``. The path check of the findings form stays. It is still held by `test_audit_count.py`: with the check removed, 2 tests fail. So nothing is unprotected, but the removal has no cause. The case can stay without its mark.

## Declined to judge

- `process-audit/SKILL.md` still describes Q1, the reading of *Discarded attempt* and WAY-404: outside this slice's *Change*.
- `task-cycle/record_template.md`, `task-cycle/review/SKILL.md`, `task-cycle/skill/` still write the marks or name WAY-404 and WAY-405, and `foundation_check.py` fails on them: the slice goal gives this to Slice 5.
- The record template on the head has no split of fix rounds into two shares, although WAY-337 gives one: a later item of the task.

## Checked and found as claimed

- Goal: no code of Q1 is left in `process-audit/*.py` (`git grep` for `contradiction`, `Discarded`, `read_contradiction`, `discarded_`, `Q1`, `WAY-404`, `WAY-405`); only `SKILL.md` names the two withdrawn decisions.
- The findings form takes the path alone, as before the change for any suffix. A `spec` sub-item with a mark stays in no form. The regular expressions stay bounded.
- The WAY-337 sentences quoted by the other `decision:` lines of the range stand in the entry word for word.
- `DiscardedAttemptNotRead`: `record()` holds the line it replaces and no item of its own, so the four cases differ as written.
- Removed gate helpers: only `gate_row` had no user left.
- Own-work check of the author: it names the two places where the change is weakest for behaviour, and misses the removed tests (I1).
- Walk: none is due (WAY-437). The author's run on real records agrees with mine, below.
- Prose: the added lines hold no dash.

## Checks run

All in detached worktrees of the head or the base under `.runs/review-slice-4/`.

| Check | Result |
|---|---|
| `python -B process-audit/test_record_items.py` (head) | exit 0 |
| `python -B process-audit/test_record_reading.py` (head) | exit 0 |
| `python -B process-audit/test_audit_count.py` (head, background) | exit 0, 183 tests, 388 s with four mutant runs beside it |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py` (head, background) | exit 0, 51 tests, 246 s |
| `python -B agent-instructions/test_size_invariant.py` | exit 0 |
| `python -B agent-instructions/test_linter_invariant.py` | exit 0, 5 tests |
| `ruff check process-audit`, `ruff format --check process-audit` (venv from `requirements-quality.txt`) | exit 0, exit 0 |
| `python -B elements/common/foundation_check.py` | exit 1, 8 errors, all `WAY-404` or `WAY-405` withdrawn, in the files of Slice 5 |
| `audit_count.py --locations <copy> --today 2026-12-23`, base and head | exit 0 each, 314 cycles in 2 of 2 repositories; `count-latest.md` differs in 4 lines only, rows of *Unknown values* for `Discarded attempt` that the head no longer prints |

Mutants of `record_items.py` on the head, each against `test_record_items.py`, `test_record_reading.py` and `test_audit_count.py`:

| Mutant | `test_audit_count.py` | The other two |
|---|---|---|
| m1: the findings form accepts any path | 2 failures | exit 0 |
| m2: `item_texts` reads fenced items | exit 0 | exit 0 |
| m3: `item_texts` reads past the margin | exit 0 | exit 0 |
| m4: a sub-item in no form is skipped after a good one | 1 failure | exit 0 |

No check command ran longer than 15 minutes.

## Reach beyond the dispatch

- `process-audit/record_reading.py`, the calls of `item_texts`: to see which answers the removed tests protected.
- `process-audit/audit_count.py` lines 100-160: the head comment around the changed paragraphs.
- `git grep` over `process-audit`, `elements`, `task-cycle`, `gate`, `agent-instructions` and the invariants and part map for the removed names.

## Working copies

Worktrees `head`, `base`, `m1`, `m2`, `m3`, `m4`, `m2b` and `m3b`, a venv, two locations copies, two results directories and logs stood in `.runs/review-slice-4/`. The worktrees were removed with `git worktree remove --force` and pruned, and the directory was removed. No remainder. The author's own audit results directory was not written.

## Unread material

`process-audit/test_audit_count.py`: of the ranges of *Read* I read lines 77-117, 1420-1535, the changed hunks and search hits, not the whole of 1-346, 430-499 and 1095-1510. `plan.md` *Choices* was not read, since the slice cites none. The rest of the dispatch was read.

## Searches not found or unclear

none
