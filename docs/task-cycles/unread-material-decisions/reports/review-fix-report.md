PASS fd2bc352e125212720fce4b34d786f94f1fcbfe5

# Review of the fix

Range `b2ca6b4e..fd2bc352`, one commit. `git rev-parse HEAD` is the head given.

## Findings of the findings file

- **M1: fixed.** `task-cycle/skill/SKILL.md:747` and `task-cycle/skill/request_template.md:47` now
  speak of "the runs of the checks on the record" with no count, so the fourth check is covered. A
  search of `task-cycle/`, `process-audit/`, `agent-instructions/`, `guidelines/` and the decision log
  finds no other place that counts these checks but `SKILL.md:978`, which speaks of the copy alone and
  is right.
- **M2: fixed.** The comment that named the task document is now a line `decision: WAY-442` with the
  sentence the value follows from. The foundation check accepts the quotation.
- **M3: fixed.** Each of the two rules has a test, with its source in the description of the script.
  Each test fails, alone, when its rule is broken (below).

None is contested.

## New findings in the fix

none. The script is unchanged, and no assertion is weakened or removed.

## Declined to judge

none

## Checks run

In a worktree of the head, with 15.5 GB of memory free:

| Command | Exit |
|---|---|
| `python -B -m unittest task-cycle/test_unread_material_check.py` | 0, 19 tests |
| the same with `end = first` replaced by `continue` in `task-cycle/unread_material_check.py` | 1, only the new test of the lines above the first label |
| the same with `if bare and not remarks_check.opens_paragraph(lines, fenced, index):` replaced by `if False:` | 1, only the new test of the bare bold label |
| `python -B elements/common/foundation_check.py` | 0, 0 errors |
| `python -B -m unittest agent-instructions/test_linter_invariant.py` (linter and formatter) | 0 |

Not run: `python -B gate/run_tests.py`, the whole gate, held back by the handoff; CI runs it on the
request. `task-cycle/test_request_check.py` was not run again: the fix touches neither it nor its
script.

No check ran longer than 15 minutes.

## Reaches beyond the dispatch

none

## Working copies

`.runs/review-fix/` of the reviewed worktree held a worktree of the head and the probe script. The
worktree was removed with `git worktree remove --force` and `git worktree prune`, and the directory
was deleted.

**Unread material:** none

**Searches not found or unclear:** none
