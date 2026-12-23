FAIL a7bf1e8c127f9cf506450bfcafcedbc0d25a8bac

# Review of slice 6

Range `e9bf0dcc..a7bf1e8c` (`e8d8ffe4`, `a7bf1e8c`). `HEAD` of the worktree was `a7bf1e8c`.

The three rules do what WAY-438 and the slice's *Goal* say, on the inputs probed, and the run on real records changes no known share. One thing blocks: a test that the slice's *Checks* ask for does not hold the restriction it stands for.

## Critical

none

## Important

### F1. No test holds that the handoff rule leaves a round with two turns alone while another round lacks a turn

- Place: `process-audit/test_audit_count.py:2141` (`test_a_round_that_two_turns_point_to_gains_none_by_a_handoff_or_a_report`); the code it should hold is `process-audit/record_reading.py:787` (`named = handoff_names(handoff) & wanted`).
- Wrong: in that test every round has two turns, so `wanted` is empty, `tie_by_handoff` returns at line 779 and no handoff is read. The other handoff tests have no handoff that names only the file of a full round. With `& wanted` replaced by the findings files of all rounds, `python -B process-audit/test_audit_count.py -k Cost.` ends with exit code 0. The handoff rule then adds turns to a full round in each cycle where some other round lacks a turn.
- Why it matters: the *Checks* of the slice ask for tests that show that the second rule changes nothing where two turns already point to the round. WAY-438 gives "the handoff rule adds a turn to a round that two turns already point to" as a violation, and the task's measurement gives 8 known shares, up to 7 points, as the price of that break.
- Evidence: `reports/review-slice-6-probe.txt`, F1: the head gives serving turns `[0, 1, 2]`, the broken code `[0, 1, 2, 3]`, and the tests pass on both. The code of the head is right.
- Fix direction: a case with one round that lacks a turn and one full round, where a handoff names only the full round's file and its turn has no other tie; the share must not count that turn.

## Minor

### F2. The third rule's "names no review's findings file" has no test

- Place: `process-audit/test_audit_count.py:2114` (`test_a_later_turn_is_not_tied_by_a_report_where_the_rule_does_not_reach_it`); code `process-audit/record_reading.py:816`.
- Wrong: the cases are the human's remarks, a handoff and no pointing turn. With `is_findings_file(path)` taken out of the condition, the `Cost` tests end with exit code 0. A turn that names a round's report and another round's findings file that only that round's text names then gives the first round its second turn, so an unknown share becomes a number.
- Why it matters: the test carries the `decision:` line of the whole sentence of WAY-438, and the return step takes from *Verification* what the tests hold. This half of the sentence is not held.
- Evidence: `reports/review-slice-6-probe.txt`, F2.

### F3. A git failure on a handoff leaves no reason that names it

- Place: `process-audit/record_reading.py:861-871` (`handoff_reader`).
- Wrong: `GitError` is caught and dropped, and so is the reason `read_file` returns. Where the round stays short, the reason reads only "tied to 1 subagent turn(s)". Where another tie fills the round, the share is given with that turn left out and nothing says so. The other files of the copy give "git could not read the copy: ..." (`guarded_optional`).
- Why it matters: the *Goal* asks that a git failure give a reason. The session of the audit cannot tell a passing git failure from a record that lacks a turn. Choice 5 settles that an unreadable handoff names no file, not that the failure is unsaid.
- Evidence: the code; `test_a_git_failure_on_a_handoff_...` (line 2178) asserts only "tied to 1 subagent turn(s)".

### F4. Smaller branches of the ties have no test

- Place: `process-audit/record_reading.py:779` (`if not wanted`), `:792` (`indexes[:2]`), `:816` (`path in openings`).
- Each of these mutations leaves the `Cost` tests at exit code 0: no early return (a handoff is then read where no round lacks a turn, against "only where a rule needs it"), `indexes[:1]` (a handoff given to two turns then fills a round with one of them only), and the openings no longer excluded in the third rule (matters for a round that opens with a file without `findings`). No test counts the reads of a handoff either, against "at most once for a cycle".
- Evidence: the mutation run, "Checks" below. Broader coverage; the code of the head is right.

## Declined to judge

- `process-audit/audit_report.py:404` still states the old tie in the printed result: the dispatch says Slice 7 changes it.
- `task-cycle/cycle_stages.py:68` states the old tie: the task keeps that file out of scope.
- The *Verification* of WAY-438 still reads that no test checks any part of it, beside the new `decision:` lines: `elements/decisions/skill/SKILL.md` leaves that removal to the return step. F2 bears on what it may remove.

## Judged and accepted

- "A file of that round" in the second rule read as its findings files, the opening file included: it agrees with the *Verification* of WAY-438 ("names its findings file").
- Trust boundary: a handoff is read only as a regular blob of the copy, at most `MAX_BYTES`, UTF-8; its path comes through `is_report_file`; the names in its text are matched in one pass. A tie of 50,000 rounds and 50,000 handoffs took 1.08 s with a stub reader. Each handoff present in the copy costs one `git cat-file`, which grows with the files committed.
- The changed existing tests ("named by" to "tied to", the `round_paths` helper, the added copied file) weaken no assertion; their cause stands in the author's report.
- No reserved choice, no new invariant, no changed invariant test; one new test carries `audit-count-refuses-record-links`.
- Walk: the-way has none (WAY-437); the author ran the command on real records and reported it.

## Checks

| Check | Result |
|---|---|
| `python -B process-audit/test_audit_count.py` on the head, background | exit 0, 192 tests, 293 s |
| `python -B process-audit/test_record_items.py` | OK, 18 tests |
| `python -B process-audit/test_record_reading.py` | OK, 6 tests |
| `python -B agent-instructions/test_size_invariant.py` | OK, 4 tests |
| `python -B agent-instructions/test_linter_invariant.py` | OK, 5 tests |
| `python -B elements/common/foundation_check.py` | 0 errors |
| `ruff check` and `ruff format --check` on `process-audit`, venv of `requirements-quality.txt` | passed, 15 files formatted |
| Dash check of `guidelines/prose.md` on `e9bf0dcc..HEAD` | 0 lines |
| `audit_count.py --locations <copy>` on `e9bf0dcc` and on the head, both together, 05:36-05:42 | exit 0 both; 315 cycles; known shares 112 and 121; no known share, cost or number of rounds differs; the 9 gained shares are those of the author's report |
| 8 mutations of `record_reading.py`, each with `test_audit_count.py -k Cost.` | survived (exit 0): handoff names not limited to lacking rounds (F1), findings files not excluded in the third rule (F2), openings not excluded, `indexes[:1]`, no early return (F4). Caught (exit 1): report ties not counted for the round, report ties not in the share, handoff ties not in the share |

No check ran longer than 15 minutes. The product's gate was not run, as the dispatch gives.

## Reach beyond the dispatch

- `task-cycle/stage_transcripts.py:100-150` and `task-cycle/cycle_stages.py:50-100`: how a message names a file, which the change imports.
- `elements/decisions/template.md` "Verification" and `elements/decisions/skill/SKILL.md` step 3: whether the unchanged *Verification* of WAY-438 is a fault.
- `process-audit/audit_shared.py`, class `Git`, and `ruff.toml`: the errors of a git run; the `except A, B:` form of the target Python.
- `process-audit/SKILL.md:200-230` and a `git grep` for other places that state the tie: none beside those above states it wrongly.
- `~/.the-way/locations.json`: key names printed; copied with `audit_results` in the review's directory.

## Working copies

Under `.runs/review-slice-6/` of the worktree: `head/`, `mut/`, `base/` (worktrees), `venv/`, the scripts, logs, copies of the locations file and the results. The worktrees were removed with `git worktree remove --force` and `git worktree prune`, then the directory by its full path. No remainder. Kept in `reports/`: `review-slice-6-probe.txt`.

## Unread material

none

## Searches not found or unclear

none
