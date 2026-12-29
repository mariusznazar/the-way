PASS 4b712168c6cd4705b6fb7d0cb9250d1f4b181bd2

Review of correction 1, range
`7ee877981bb1d4e6e3aac85a20efd48679d7b0e0..4b712168c6cd4705b6fb7d0cb9250d1f4b181bd2`, one commit,
against `reports/correction-1-remarks.md` and `reports/correction-1-report.md`.

## Remarks

- **Remark 1: made.** "The branch of a run" in `task-cycle/skill/ordered_runs.md`, lines 18-26, has the
  branch deleted only once its run or measurement has ended or been cancelled. Where the orchestrator
  stops waiting for a run that has not ended, the branch stays until the result is read. The three
  latest moments stay: before the request opens, before the description is edited in a correction, and
  a stop in a blocked request. There a run that still goes is cancelled first. The look for a late
  measurement at the start of step 12 comes before the request opens, so the cancelling takes no
  result that the cycle still looks for.
- **Remark 2: made.** The field *Checks* in `task-cycle/plan/SKILL.md`, lines 214-216, says that they
  name tests by their file, and a directory only where the product's own rules give no smaller
  selection. The check of the plan in `task-cycle/skill/planning.md`, lines 30-32, says the same. Both
  agree with WAY-441. The remark prevails over the frozen task, which left these files to another task
  that is now merged.
- Items 3-7 are accepted, and the diff changes nothing for them.

## Findings

### Critical

None.

### Important

None.

### Minor

None.

## Notes on the review

- The author's choice that a run which cannot be cancelled keeps its branch, with its name in *Events*
  and *Checks*, covers a case the remark leaves open, and it follows the remark's condition.
- The sentence on *Risk* in `planning.md` was split off from the sentence on *Checks*. Its meaning is
  unchanged.
- The correction writes no foundation entry, and WAY-441 says nothing that the new text contradicts.
- The own-work check names a fitting requirement: that no path deletes the branch of a run that still
  goes. I went through the same ends of a run in `ordered_runs.md` and found no such path.
- The-way has no walk (WAY-437). The report says so, and that no script that reads records changed.
- The new sentences were compared with each rule of `guidelines/prose.md`. No finding.

## Declined to judge

none

## Checks

| Check | Result |
|---|---|
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B instruction-files/check_instructions.py` | exit 0, 0 error, 0 warn, 7 info |
| `git diff --check` on the range | exit 0 |
| search of the added lines for an em dash or an en dash | none |
| search of the Markdown files for `run-<n>`, `gh run`, `delete that branch`, `delete the branch` | the deletion stands in `ordered_runs.md` alone |
| search of the Markdown files for examples of *Checks* that name a directory of tests | none that contradicts the rule |
| `gh run cancel --help` | the command takes a run id, as the text gives it |
| `git rev-parse HEAD` | the head given |

Not run: the tests of the-way. The correction changes text alone, and I had no particular suspicion
that a test would settle. I did not verify the runs the author's report gives. The cancelling of a
real run was not tried. No check ran longer than 15 minutes.

## Reaches beyond the dispatch

none

## Working copies

None made. The file `.runs/clean_record.py` stands in the worktree's ignored `.runs/`. It is not mine,
and I left it unread.

## Unread material:

none

## Searches not found or unclear:

none
