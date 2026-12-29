# Report: fix of the review's findings

**Status:** done

Commit `a31f5f5ab4c662755641e61079788015dd48b867`, on the reviewed head
`c84f8cfd0c913863addfd73259a4a9fdf9337984`. Not pushed.

| File | Added | Removed |
|---|---|---|
| `foundations/decisions.md` | 2 | 2 |
| `task-cycle/change/SKILL.md` | 1 | 1 |
| `task-cycle/skill/SKILL.md` | 4 | 4 |
| `task-cycle/skill/ordered_runs.md` | 34 | 19 |
| `task-cycle/skill/reserved_return.md` | 2 | 2 |

Part of the lines of `ordered_runs.md` are only broken anew.

## Findings

- **I1: fixed.** The task branch itself is no longer pushed for a run or a measurement. The new section
  "The branch of a run" of `ordered_runs.md` has the orchestrator push its head to
  `<task branch>-run-<n>`, start the run there and delete that branch afterwards. The remote task
  branch so never holds commits that a recovery discards. This covers all three places: the open
  design choice, the reserved choice and "After a correction", whose ground stays true and now reads
  "pushed to the request's branch yet". The reviewer's probe with this rule, run in a scratch repository:

  ```
  git init -q --bare r.git; git init -q -b main p; cd p; git commit -q --allow-empty -m base
  B=$(git rev-parse HEAD); git remote add origin ../r.git
  git checkout -q -b task/x; git commit -q --allow-empty -m slice1
  git push -q origin HEAD:refs/heads/task/x-run-1      # exit 0
  git reset -q --hard $B; git commit -q --allow-empty -m "record copy"
  git push -q origin task/x                            # exit 0
  git push -q origin --delete task/x-run-1             # exit 0
  git log --format=%s origin/task/x                    # record copy, base: no slice1
  ```
- **M1: fixed.** The last look for a measurement now opens step 12, before the fetch, the merge, the
  sentence on the local gate and the two measures. `ordered_runs.md` names the same moment, and for a
  correction the moment before its gate and its measures.
- **M2: fixed.** The list in `task-cycle/change/SKILL.md` reads "a test that failed in a run of CI or
  of the gate and that you are to fix".

## Checks

| Command | Exit code and result |
|---|---|
| `python -B elements/common/foundation_check.py`, on the commit | 0, 0 errors |
| `python -B instruction-files/check_instructions.py` | 0, 0 error, 0 warn |
| `python -B gate/run_tests.py task-cycle` | 0 |
| `python -B gate/run_tests.py elements/common` | 0 |
| `python -B gate/run_tests.py product-guidelines` | OK, read from its last line |
| `python -B gate/run_tests.py agent-instructions` | OK, read from its last line |

The first two directories ran while I still broke lines of `ordered_runs.md` anew. The tests of
`process-audit`, `gate`, `instruction-files` and `installation` were not run again: they passed on the
reviewed head and the fix changes only texts of `task-cycle/` and one example of a decision. The full
gate was not run, as the handoff says. No check ran longer than 15 minutes.

**Own-work check:** the requirement most likely unmet was that the rule reaches all three recoveries.
The probe above covers the reset to the base. For "After a correction" I read the text against the
rule: the request's branch gets no commit of the correction before the record's pair of commits.

The-way has no walk through a running product (WAY-437).

## Foundation entry

WAY-441 keeps its binding sentences. Its example `complies` no longer says that the orchestrator
pushes the branch. The passage now reads, word for word: "after a merge of the target branch between
two slices the orchestrator starts the run of all the tests in CI and dispatches the next slice at
once". This replaces that passage of the pair quoted in `reports/author-report.md`.

## Choices

- The task says "wypycha gałąź" (pushes the branch). The fix pushes the head of the task branch under
  another name, so the same commit runs in CI. Rejected: a new name for the task branch after a
  discard, because an open request cannot change its branch; a commit on top that restores the old
  tree, because it would undo what a merge of the target branch brought in and the request would then
  revert the work of others. Cost if wrong: one section of `ordered_runs.md`.
- The orchestrator deletes the branch of a run itself, by its full name. Rejected: leaving it to the
  human, which leaves one branch for each run. Cost if wrong: one sentence.

## Other places that state what changed

- Searched `push`, `reset`, `force-push`, `forced push`, `rejected push` over the Markdown files of
  the repository. Changed: `task-cycle/skill/reserved_return.md`. The other places speak of the push
  of the request and stay true.
- Repeats of code: none.

**Defects left uncorrected:** none

## Reaches beyond the dispatch

- `task-cycle/skill/reserved_return.md`, whole, and WAY-269: the recovery the finding names.

## Working copies

`.runs/author/` held the scripts of the edits, the logs and the scratch repositories of the probe. It
was removed.

**Unread material:** none

**Searches not found or unclear:** none
