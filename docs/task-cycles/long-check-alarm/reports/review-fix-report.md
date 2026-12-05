PASS 704a25f81454e4f88662715a4a55939bb75b2777

# Review of the fix of the whole-change review's findings — task cycle `long-check-alarm`

Fix range: `30811e6d0455da8b9935ca15000e8bbfa06081ea..704a25f8` (one commit, `704a25f8`).
`git rev-parse HEAD` in the reviewed worktree gave `704a25f81454e4f88662715a4a55939bb75b2777`, the
head of the dispatch. The findings file holds five Minor findings and no blocking finding, so only a
new Critical or Important finding could fail this review (WAY-162). The fix diff holds none.

## Findings of the findings file

1. **The list of reasons for "no result" in step 12 left out a started check — fixed.**
   `task-cycle/skill/SKILL.md:770-772` now reads "no check starts, a check stands in a queue, a
   check that started has not ended, or the host does not answer". That is the clause I proposed.
   One part of what the finding described stays, and I do not reopen it: *Checks* still says "CI did
   not answer" for such a check (`SKILL.md:774-775`). The fix report says so. Item 4 gives the time
   the check ran, so the human still has the correct facts. See the Minor note below.

2. **No example covered WAY-421's paragraph on groups — fixed.** `foundations/decisions.md:8690-8703`:
   the complying example now puts the proposal "under *Fix or let through*" and the line "in *How to
   merge* … asks nothing". The violating example adds "the line that points to an open task stands
   under *Fix or let through* with a question". So the placement of both forms is now covered.

3. **Item 19 kept the human's section from reading `none` — fixed as recommended.** Kind 19 is
   removed (`request_template.md`, former lines 378-381, and "What an item carries"). The line now
   stands in *How to merge* (`request_template.md:114` skeleton, `request_template.md:481-484`),
   before the review reminder of WAY-300, and it is repeated in the block written in the task's
   language. WAY-421's second paragraph (`decisions.md:8681-8684`) and its rationale
   (`decisions.md:8713-8714`) say the same. Item 18 and item 4 still carry the proposal or the line
   as before. `git grep` for `item 19`, `kind 19`, `18 or 19`, `18 and 19` and `**19.**`, outside
   the records of earlier cycles, finds no stale reference. The form check reads `## How to merge`
   only for its block (`request_check.py:24`, `:553`), so a line added there breaks nothing, and its
   74 tests pass. WAY-287 no longer gains a kind, so the decision's link "derives from WAY-287" now
   rests only on the proposal under *Fix or let through*, which still holds.

4. **The count of other gate runs is given only for local gate runs — kept as a matter for the
   request, not a defect of the files.** The finding called this a narrowing of *To do* 3 that the
   request should show the human as a choice of the cycle (item 5). It did not ask for a change to a
   file, so the fix rightly changed none. The fix report gives plain wording for the orchestrator.
   Whether that item 5 appears is for the review of the request, not this fix.

5. **One test suite could raise up to three items — fixed.** `task-cycle/skill/long_checks.md:10-18`
   now groups as one check the product's gate on the orchestrator's system and each CI check that
   runs the gate's declared command, as the CI configuration shows. Each of those with a long run
   keeps its own longest run, the longest first. A CI check whose command cannot be told stays a
   check of its own. In the-way, `.github/workflows/tests.yml:51` and `:78` both run
   `python -B gate/run_tests.py`, so `tests`, `tests-windows` and the local gate now ask the human
   once. "A check that did not run" (`long_checks.md:58-65`) now says "no later run of that command
   or of that check of CI". So the local run of the gate that replaces a CI check that did not finish
   does not count as finishing that check, and item 4 keeps the proposal. That is consistent with
   step 12, where that local run is the replacement and the CI check stays one that did not run.

## New findings in the fix diff

### Critical

none

### Important

none

### Minor

- **`task-cycle/skill/SKILL.md:774-775` — "CI did not answer" also covers a check that started and
  has not ended (within the task).** This was left from finding 1. For such a check, *Checks* says
  that CI did not answer, while item 4 says how long the check had run. The human reads two accounts
  of one check, and the first is not accurate: CI answered, and the check was still running. The
  cycle's actions stay correct. Rewording it to "CI gave no result in 30 minutes" would fix it. It
  blocks nothing.

## Declined to judge

- Whether the request will show finding 4's narrowing as item 5: this is the orchestrator's
  description, outside the fix range.

## Checks

- `python -B elements/common/foundation_check.py` — exit 0, 0 errors.
- `python -B instruction-files/check_instructions.py` in the reviewed worktree, on `704a25f8` —
  exit 0, 0 errors, 0 warnings, 5 info.
- `python -B -m unittest task-cycle/test_request_check.py` — exit 0, 74 tests.
- `git diff --check 30811e6d 704a25f8` — exit 0.
- `git grep -n -E "item 19|kind 19|18 or 19|18 and 19|\*\*19\.\*\*|item 18" -- . ':!docs/task-cycles'`
  — only the four expected references to item 18 remain, none to item 19.
- A manual check of the CI configuration: `.github/workflows/tests.yml` runs
  `python -B gate/run_tests.py` in both jobs. The new grouping rule therefore applies in the-way.
- `git status --short` after the runs: empty.

I did not rerun the `task-cycle` suite myself. The fix report gives `gate/run_tests.py task-cycle`
exit 0 (620 tests). The only test that reads the changed template is `test_request_check.py`, and I
ran it. No check command of mine ran longer than 15 minutes.

## Reaches beyond the dispatch

- `.github/workflows/tests.yml`: which command each CI job runs, to judge finding 5's grouping rule.
- `task-cycle/request_check.py` by search: how the form check reads `## How to merge`.

## Working copies

None made. `.runs/review-whole/` was not created for this review.

**Unread material:** I read 10 decisions of the index of my earlier selection whole, as my report
of the whole change gives (WAY-160, WAY-255, WAY-287, WAY-289, WAY-300, WAY-350, WAY-421, WAY-12,
WAY-17, WAY-256). For this fix I read the changed text of WAY-421 whole again. No decision bearing on
the fix stayed unread. The frozen task was read at the review of the whole change and not again,
since the fix changes none of what it requires.

**Searches not found or unclear:** none.
