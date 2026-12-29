PASS a31f5f5ab4c662755641e61079788015dd48b867

Review of the fix, range
`c84f8cfd0c913863addfd73259a4a9fdf9337984..a31f5f5ab4c662755641e61079788015dd48b867`, against
`reports/review-whole-findings.md` and `reports/fix-report.md`. The author contests no finding.

## Findings of the findings file

- **I1: fixed.** "The branch of a run" in `task-cycle/skill/ordered_runs.md` forbids a push of the task
  branch for a run or a measurement and has its head pushed to `<task branch>-run-<n>`. The three
  places that spoke of a push of the task branch now speak of that branch. The remote task branch so
  never holds a commit that a recovery discards, on the route of an open design choice, on the
  reserved route and in a correction. The ground in "After a correction" of
  `task-cycle/skill/reserved_return.md` is true again. My probe repeated both resets, to the base and
  to the head of an open request: each later push of the task branch ended with exit code 0, without
  force, and the remote task branch held no discarded commit.
- **M1: fixed.** The look for a late result opens step 12 of `task-cycle/skill/SKILL.md`, and its fix is
  made and reviewed before the fetch. The sentence of step 12 that runs the local gate again on a
  changed tree, and the count of the two measures, now come after it. `ordered_runs.md` gives the same
  moment, and for a correction the moment before its gate and its measures.
- **M2: fixed.** The list in `task-cycle/change/SKILL.md` holds "a test that failed in a run of CI or of
  the gate and that you are to fix".

## New findings in the fix

### Critical

None.

### Important

None.

### Minor

**F1. The rule for deleting the branch of a run can be read as deleting it while its result is still
wanted.** Within the task. Place: `task-cycle/skill/ordered_runs.md`, lines 18-22. The branch goes
"once you have read the result, or no longer wait for it". A run after a merge between slices is
started "without waiting", and after the limit of a measurement the orchestrator stops waiting but
looks for the result once more at the start of step 12. In both cases the words "no longer wait"
already hold while the run may still stand in a queue. A run that then fetches the branch by its name
could fail, and a wanted result would be lost. The cost is limited: the final gate runs the same
tests, and the description names a measurement with no result as not run. "Once you have read the
result, or will not look for it again" would settle it. Evidence: the text of the section read against
"All the tests in CI" and "No result". How a CI host treats a run whose branch is deleted was not
checked.

## Declined to judge

none

## Checks

| Check | Result |
|---|---|
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B instruction-files/check_instructions.py` | exit 0, 0 error, 0 warn, 7 info |
| `git diff --check` on the fix range | exit 0 |
| search of the added lines for an em dash or an en dash | none |
| search of `task-cycle` and `foundations/decisions.md` for pushes of the branch and for the look for a result | no place still states the old rule |
| probe of both resets with the branch of a run | every push and the deletion of both run branches exit 0; the remote task branch held `base`, `record copy`, `record copy 2` |
| `git rev-parse HEAD` | the head given |

The probe, in a scratch repository with a bare remote `origin`: commit `base` on `main`; branch
`task/x` with commit `slice1`; `git push origin HEAD:refs/heads/task/x-run-1`; reset to `base`; commit
`record copy`; `git push origin task/x`; commit `correction`;
`git push origin HEAD:refs/heads/task/x-run-2`; reset to `record copy`; commit `record copy 2`;
`git push origin task/x`; `git push origin --delete task/x-run-1 task/x-run-2`.

Not run: the tests of the-way. The fix changes text alone, and I had no particular suspicion that a
test would settle. I did not verify the runs the fix report gives. No check ran longer than 15 minutes.

The changed example of WAY-441 agrees with its binding sentences, which the fix leaves unchanged.

## Reaches beyond the dispatch

none

## Working copies

`.runs/review-fix/` held the scratch repositories of the probe. It was removed. No worktree was made.

## Unread material:

none

## Searches not found or unclear:

none
