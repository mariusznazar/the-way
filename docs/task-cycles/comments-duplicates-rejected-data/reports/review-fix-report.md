PASS 0267145c7132d731589e23e8bfee14187cfed832

# Review of the fix — comments-duplicates-rejected-data

Fix range `27cb527f..0267145c` (one commit, `0267145c`). `git rev-parse HEAD` in the reviewed
worktree gives `0267145c7132d731589e23e8bfee14187cfed832`, the head of the dispatch; the worktree is
clean.

Counts: 0 blocking, 1 new Minor (in the fix diff), 0 out of scope.

## The findings of the findings file

| Finding | Verdict | Evidence |
|---|---|---|
| I-1 | fixed | `task-cycle/gate_times.py:41-43` now reads "Such a file counts for nothing, also where it cannot be deleted, so that one damaged or hand-made file cannot count as another run for ever." This agrees with `count_others` (it skips a malformed file whatever `prepare` managed to delete), with the invariant `gate-times-refuses-impossible-entry` ("... and counts that file as no other run"), with WAY-350 ("deleted and counted for nothing") and with `test_gate_times.py::...test_a_malformed_file_that_cannot_be_deleted_still_counts_for_nothing`, which passes. |
| I-2 | fixed | `task-cycle/remove_merged_worktrees.py:31-32` now reads "its branch begins with `task/`, or it stands on another branch and holds `.runs/task-cycles/`, or it is a detached copy of a base ...". This agrees with `Cleanup.describe_owner`, which reads the cycle record only where `entry.branch is not None`, and with WAY-375 ("standing on a branch whose name begins with `task/` or whose directory holds the record of a cycle"). |
| I-3 | fixed | `product-guidelines/coding/settle.md:103-105` has the human told that the task that adopts the rule brings the comments of each exemplar to it; `product-guidelines/coding/task_document.md:26-28` puts that work into *To do* of the adopting task; the weak point at `settle.md:161-162` now says only "the older comments outside the exemplars stay". A product that adopts the rule therefore ends with exemplars that meet it, as WAY-423 requires. The author did not take my second way (recording exemplars that do not yet meet the rule), on the ground that WAY-423 admits no such exception; that reading is right, and I keep no part of the finding for it. The narrower case of an exemplar designated later on the route of one kind is the new Minor N-1 below, not a remainder of I-3: its consequence is one file at a later designation, not every exemplar of a product at adoption. |
| M-1 | fixed | `settle.md:103`: "gets no doc comment", as the template's rule gives. |
| M-2 | fixed | `guidelines/testing.md:144-145`: "The registry of running gates is such data, and WAY-350 settles what becomes of a file of it that is refused." No restatement of the decision and no state of the code. |
| M-3 | fixed | The three label comments `# Codex`, `# The measures`, `# Finding sessions` are gone from `task-cycle/cycle_measures.py`; the AST is unchanged. |
| M-4 | fixed | `task-cycle/cycle_measures.py:12`: "Name every session of the run, in any order; sessions of both tools may be named together." |

No finding was contested.

## The fix diff

Changes are to docstrings, comments and Markdown only. The ASTs of the three changed Python files,
with docstrings removed, are equal at `27cb527f` and at `0267145c`, and all seven Python files of the
task stay equal to the base `58f27efd`. No removed or added line is a directive (`noqa`, `type:`,
`fmt:`). The `--help` text of `cycle_measures.py` (first paragraph of its description) did not change.

Trust boundaries (start answer yes): `cycle_measures.py` and `gate_times.py` changed in their
descriptions only; their crafted-input invariants (`cycle-measures-refuses-nested-line`,
`gate-times-refuses-impossible-entry`) pass in the `task-cycle` run. Irreversible operation: none;
`remove_merged_worktrees.py` changed in its description only.

Other places that state what the fix altered (WAY-420), searched again: "comments it brings",
"comment above it", "of both tools together", "whose directory holds" and "holds
`.runs/task-cycles`" over the tracked files; the template's Comments bullet, `hand_back.md`,
`recognize.md` and `SKILL.md` of the coding skill read for what an adopting task does. None states the
old text; WAY-350, WAY-375 and the invariant already agree with the restored wording.

### Minor (new, in the fix diff)

**N-1. `product-guidelines/coding/task_document.md:27-28` — within the task.** The clause "an exemplar
the task designates under that rule is brought to it too" stands inside the item "where the task
settles the rule of comments". On the route of one kind, a task takes from these items only "what
concerns that kind" (`task_document.md:3-7`), and a later task that designates a new exemplar in a
product that has already adopted the rule settles no rule of comments, so it may not take the clause;
`product-guidelines/coding/kinds.md`, which leads that designation, has no word on comments. The
consequence is narrow — the comments of one newly designated exemplar go unchecked until the review
of a change that touches them — and the fix of WAY-423's main case does not depend on it. A clause in
`kinds.md` (or the clause moved out of the conditional item) would close it. Blocks nothing.

## Declined to judge

none

## Checks run

| Command or method | Exit / result |
|---|---|
| `git rev-parse HEAD`, `git log` / `git diff 27cb527f..0267145c` (whole diff read) | 0 |
| `python -B .runs/review-whole/ast_eq.py 58f27efd 0267145c` (AST of each changed `.py`, docstrings removed, from `git show`) | 0; seven files EQUAL |
| `python -B .runs/review-whole/ast_eq.py 27cb527f 0267145c` | 0; three files EQUAL |
| search of the fix diff for `noqa`, `type: ignore`, `fmt:` | no hit |
| `python -B instruction-files/check_instructions.py` (head, reviewed worktree) | 0; 0 error, 0 warn |
| `python -B elements/common/foundation_check.py` | 0; 0 errors |
| `git diff --check 27cb527f..0267145c` | 0 |
| `python -B gate/run_tests.py agent-instructions` | 0; 53 tests (linter, formatter and size invariants among them) |
| `python -B gate/run_tests.py product-guidelines` | 0; 14 tests |
| `python -B gate/run_tests.py task-cycle` | 0; 642 tests, 2 skipped |
| manual: the fixed descriptions read against `count_others`/`prepare` and `describe_owner`, WAY-350, WAY-375, the invariant | agree |

The three test runs ran one after another from 22:01:16 to 22:03:39; no command ran longer than 15
minutes. Not run: the other test directories — no file of theirs changed and the code is AST-equal.

## Reaches beyond the dispatch

- `product-guidelines/coding/kinds.md` (searched for "exemplar" and "comment") and
  `product-guidelines/coding/task_document.md:1-28` — for N-1.

## Working copies

`.runs/review-whole/` in the reviewed worktree
(`.runs/review-whole`) held the AST
check script and the test logs; nothing of it is needed for a finding, so nothing is kept in
`reports/`. Removed by its full path before returning.

## Unread material

Of the decisions the handoff names, those that bear on the fix were read whole: WAY-350, WAY-375,
WAY-394. WAY-02, WAY-13 and WAY-392 do not bear on the fix and stayed unread whole.

## Searches not found or unclear

none
