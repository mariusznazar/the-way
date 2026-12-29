FAIL c84f8cfd0c913863addfd73259a4a9fdf9337984

Review of the whole change, range
`f540a6a2b6bb3e739558151fedd8574eeee5d622..c84f8cfd0c913863addfd73259a4a9fdf9337984`. The change was
made by one author, so no finding names a slice.

## Findings

### Critical

None.

### Important

**I1. A push during the work leaves the cycle unable to publish its branch after a discarded attempt.**
Within the task.

- Place: `task-cycle/skill/ordered_runs.md`, lines 15-21 and 59-61 (each "push the task branch");
  the recovery it collides with stands in `task-cycle/skill/SKILL.md`, "Design and execution choice",
  and in `task-cycle/skill/reserved_return.md`, "Discard the attempt", "Open the request" and "After a
  correction".
- What is wrong: before this change the task branch reached the remote only when the request opened.
  The change makes the orchestrator push it earlier: after a merge between slices, after the last
  slice, and, on either route, before a long measurement. Two existing recoveries reset the branch to
  the base recorded at the start of the cycle, with "the slices already made": the one for an open
  design choice and the one for a reserved choice. After such a reset the remote branch holds commits
  that the local branch lacks, so the next push is rejected. Step 12 says "Never force-push: a
  rejected push is investigated", and no text says what to do then.
  "After a correction" in `reserved_return.md` states as its ground that none of the commits it
  resets is pushed yet. A measurement ordered for a correction makes that false.
- Why it matters: the reserved route has to push at once to open its blocked draft request, so the
  cycle cannot reach the end that WAY-269 gives it. An orchestrator without a rule either forces the
  push, which is forbidden, or merges the remote branch as git's hint proposes, which brings the
  discarded code back into the request. An agent of a later slice, or the agent of a fix after the
  review of the whole change, can trigger it.
- The task's *Context* says that a push does not collide with taking a slice back, since the branch
  goes back at most to the start of the slice. That covers a retry and a slice returned too large. It
  does not cover these recoveries. The author's report names the design-choice case under *Problems
  observed* and leaves it. It does not name the reserved route or the sentence in "After a correction".
- Evidence: a probe in a scratch repository, input and commands below. The push after the reset ended
  with exit code 1 and `! [rejected] task/x -> task/x (non-fast-forward)`.

  ```
  git init -q --bare probe-remote.git && git init -q -b main probe && cd probe
  git commit -q --allow-empty -m base; B=$(git rev-parse HEAD)
  git remote add origin ../probe-remote.git
  git checkout -q -b task/x && git commit -q --allow-empty -m slice1 && git push -q origin task/x
  git reset -q --hard $B; git commit -q --allow-empty -m "record copy"
  git push origin task/x
  ```

- What a fix has to give: one rule for a discard of commits that are already pushed, which needs no
  forced push and brings no discarded code back, and which the three places above reach.

### Minor

**M1. The last look for a measurement stands after the steps that its fix would undo.** Within the
task. Place: `task-cycle/skill/SKILL.md`, step 12, lines 732-734. The look stands after the merge with
the target branch, after the sentence that decides whether the local gate runs again, and after
`stages.md` and `mechanism_measures.md` are written. Where the result misses a requirement,
`ordered_runs.md` has code changed, a fix reviewed and the return step compare the range. It does not
say that the local gate runs again in a product whose CI does not run on the request, nor that the
two measures are counted again. An orchestrator that goes through the step in order can open the
request on a tree that the gate did not check, against WAY-160, with a record that lacks the agents of
that fix. Moving the look to the start of step 12, or before step 10's local run, settles both.
Evidence: the order of the sentences of step 12.

**M2. The list of tests an agent may run leaves out a test that failed in a gate on the cycle's own
system.** Within the task. Place: `task-cycle/change/SKILL.md`, lines 191-198. The text says "only
those named by their file" and lists "a test that failed in a run of CI and that you are to fix".
Step 10 also has a local gate, where no CI runs on the request or CI gives no result, and its failures
go to an agent to fix. Where the failing test is no test file of the code the agent changes, the list
does not hold it, though WAY-441 itself allows any test named by its file. The words come from item 1
of the task, which names CI alone. "A test that failed in a run of CI or of the gate" would close the
gap. Evidence: the list read against step 10 of `task-cycle/skill/SKILL.md`.

## Coverage of the task

- Item 1: met in `task-cycle/change/SKILL.md`, section 3, the merge and the state before the change
  included. M2 concerns its list.
- Item 2: met in `task-cycle/review/SKILL.md`, section 2.
- Item 3: met in step 9 and `ordered_runs.md`, with the two moments, the 30 minutes from the push and
  the line in the record. I1 concerns its pushes.
- Item 4: met in "A red run", in the order the task gives, with a late result going into the record
  alone.
- Item 5: met in both skills, the report item, the limits of the wait, the case of a product with no
  place for a measurement, and item 4 of `request_template.md`. M1 concerns the last look.
- Item 6: met in `record_template.md`, *Verification*, and in the opening of `ordered_runs.md`.
- Item 7: met in WAY-441 and in "All the tests in CI".
- Item 8 and row 1 of *Settlements to record*: met by WAY-441, whose number each place gives. WAY-160,
  WAY-255, WAY-136 and WAY-148 are unchanged. The ways not chosen in questions 3 and 4 stand in
  *Rejected*, and the measured figures agree with the tables in *Context*.
- *Out of scope*: `task-cycle/plan/`, `planning.md` and *Rejected* of WAY-136 are untouched, as the
  task asks.
- No reserved choice is taken. No invariant test is changed.
- The author's choices 1 to 7 fit the task and the foundation. Choice 2, a review for a fix made after
  the review of the whole change, follows from WAY-13.
- The author's own-work check names a fitting requirement, and the place it corrected, step 9,
  sub-step 3, holds the correction. The report says that the-way has no walk (WAY-437), and no script
  that reads records changed.
- Prose rules: the new and altered sentences were compared with each rule of `guidelines/prose.md`. No
  finding. The one added dash belongs to the form of a decision's heading.
- Structure: no function is touched. The growth is +17 lines in `task-cycle/skill/SKILL.md` (946 to
  963) and +22 in `task-cycle/change/SKILL.md` (306 to 328). The new file of 79 lines follows WAY-256
  and WAY-265. The change touches Markdown files alone, which the rule of size does not cover, so its
  test was not run.

## Declined to judge

- WAY-403, *Rationale*: "a task branch reaches the remote only when its request opens" stops being
  true on some routes. Outside the task: WAY-420 leaves a *Rationale* as it is, and the rule of
  WAY-403 still holds.
- `task-cycle/skill/SKILL.md`, "The renumbering of the task's decisions", lists the merges it is read
  at and does not list a merge between slices. Outside the task: the list was so before the change.
- `task-cycle/plan/SKILL.md`, *Checks*, does not tell the planner to name tests by file. Outside the
  task: its *Context* keeps `task-cycle/plan/` for another task.

## Parts neither checked nor named:

none. *Verification* of WAY-441 says that no invariant and no test checks any part of the decision, and
it carries a pair of examples.

## Checks the product gives this review:

The change touches neither code nor tests, so the list is not due.

## Checks

| Check | Result |
|---|---|
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B instruction-files/check_instructions.py` | exit 0, 0 error, 0 warn, 7 info |
| `python -B agent-instructions/skill_entry_points.py` | exit 0, entry points are current |
| `python -B task-cycle/change_file_sizes.py f540a6a2b6bb3e739558151fedd8574eeee5d622 c84f8cfd0c913863addfd73259a4a9fdf9337984` | exit 0, 7 files, +185 lines |
| `git diff --check` on the range | exit 0 |
| the search of `guidelines/prose.md` for dashes, on the range | one line, the heading of WAY-441 |
| the probe of I1 | the last push ended with exit 1, rejected as non-fast-forward |
| search of `task-cycle` for `push`, `force-push`, `full suite`, `focused checks`, `focused tests`, `whole suite`, and merges between slices | the places named in I1 and in *Declined to judge*; no other place that contradicts the rule |
| `git rev-parse HEAD` | the head given |

Not run: the tests of the-way. The change is text, the author's report gives the runs of eight
directories with exit code 0, and I had no particular suspicion that a test would settle. I did not
verify those runs. No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `task-cycle/skill/reserved_return.md`, `blocked_stop.md`, `correction.md`, `planning.md`,
  `long_checks.md`, `return_step.md`, `task-cycle/change/fix.md`, `task-cycle/change/slice.md`,
  `task-cycle/review/fix.md` and parts of `record_template.md`, `request_template.md` and
  `task-cycle/plan/SKILL.md`: to find the routes that the new pushes and waits meet.
- `agent-instructions/README.md` in part and the opening of `.github/workflows/tests.yml`: the smallest
  selection of tests in the-way.

## Working copies

`.runs/review-whole/` held the index of decisions, extracts of the log, the output of the foundation
check and the two scratch repositories of the probe. It was removed. No worktree was made.

## Unread material:

14 decisions were read whole: WAY-05, WAY-16, WAY-136, WAY-148, WAY-160, WAY-243, WAY-255, WAY-256,
WAY-261, WAY-265, WAY-403, WAY-419, WAY-438 and WAY-441. The index of the selection listed 60
decisions in full and 117 by heading.
Decisions that bear on the change and were read only in their binding sentences: WAY-13, WAY-135,
WAY-420 and WAY-437. By heading alone: WAY-269, whose route was read in `reserved_return.md`.
`guidelines/prose.md` was read whole. `guidelines/coding.md` and `guidelines/testing.md` were not
read, since no code and no test changed.

## Searches not found or unclear:

- A rule for a rejected push after a reset of the task branch: searched in `task-cycle`, not found
  beyond "a rejected push is investigated" in step 12 of `task-cycle/skill/SKILL.md`.
