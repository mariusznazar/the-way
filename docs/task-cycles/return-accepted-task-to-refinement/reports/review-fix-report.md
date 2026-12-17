PASS 8c797a677faeca41bfd3c7082ce7361358a62192

# Review of the fix of the Minor findings: return-accepted-task-to-refinement

- Range: `8315a4a55373e61d8cb6b0ef8a77e67227bc1392..8c797a677faeca41bfd3c7082ce7361358a62192`, one
  commit `8c797a67`; `git rev-parse HEAD` gives the head named in the handoff.
- Bounded by `reports/minor-findings.md` (M1, M3, M4; Minor alone, so only a new Critical or
  Important finding would fail this review).
- Counts: blocking 0; Minor 0 new; out of scope 0.

## Findings of the findings file

- **M1 — fixed.** `project-level/lead/skill/SKILL.md:13-14` now reads, after the rule of not
  rechecking, "Where you nevertheless see that a merge changed what a ready document stands on, step
  1 gives what to do." The rule of not rechecking stays; the added sentence sends a change seen by
  chance to step 1 (`SKILL.md` "Another return is supported…", which has the orchestrator ask the
  human), so the opening no longer reads as forbidding the route of WAY-425 and creates no duty to
  recheck. `git grep "recheck ready"` still finds the rule only here.
- **M3 — fixed.** The named lines are rewrapped: `foundations/decisions.md:5438-5440` (*Rejected* of
  WAY-153), `foundations/part_map.md:94-96`, `project-level/task/skill/draft.md:15-19`,
  `project-level/task_line.md:3-9`. `git diff --word-diff=porcelain` on these four files shows no
  word added or removed, so no meaning moved. One added line of `task_line.md:4` runs to 101
  characters and `task_line.md:9` is left short ("carried — is the rules of the task place, never
  the-way's and never text"); both are within what the finding asked and no rule sets a width.
- **M4 — fixed.** `project-level/plan/template.md:183-185` now gives the reason of the keyword: "so
  that one search of the plan finds the words not yet carried out with no reading of the growing
  log", which is the reason the source of the task's fourth question gives. `lead/skill/SKILL.md`
  points to the item the template gives, so one statement of the reason suffices (WAY-293's "one
  sentence of its reason" where the rule stands; the skill applies the template's rule).

No finding is contested.

## What the fix itself changed

Nothing outside the three findings: the diff is the one added sentence of M1 with the rewrap of its
paragraph, the one added clause of M4, and rewraps. No foundation entry's words change (the WAY-153
*Rejected* is rewrapped only), so no binding sentence, pair of examples or invariant is touched. No
other place states what the fix altered.

## Declined to judge

none

## Checks run

- `git rev-parse HEAD` — `8c797a677faeca41bfd3c7082ce7361358a62192`.
- `git diff 8315a4a5..8c797a67`, `git log --oneline 8315a4a5..8c797a67` — read whole.
- `git diff --word-diff=porcelain 8315a4a5..8c797a67 -- foundations/decisions.md foundations/part_map.md project-level/task/skill/draft.md project-level/task_line.md`
  — no word changed.
- `python -B elements/common/foundation_check.py` — exit 0, "0 errors".
- `python -B instruction-files/check_instructions.py` — exit 0, "0 error, 0 warn, 5 info".
- `python -B gate/run_tests.py product-guidelines` — exit 0, 14 tests (the test of pointers in the
  skills of project-level).
- Not rerun: `project-level` tests — the author ran them on `8c797a67` (exit 0, 302), and the fix
  changes only Markdown wording that no test of that directory reads beyond what the foundation
  check and the pointer test cover.
- `git status --short` after the runs — clean.

No check ran longer than 15 minutes.

## Reach beyond the dispatch

none

## Working copies

None made; `.runs/review-whole/` was
not created for this review.

## Unread material

none

## Searches not found or unclear

none
