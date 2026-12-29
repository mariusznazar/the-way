# Findings of the review of the whole change

In the reviewer's words: the blocking finding, then the Minor findings within the task.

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

