# Runs and measurements the orchestrator orders

Read by the orchestrator of `implement-task` where step 9 of its skill names this file: on a plan of
more than one slice, for the runs of all the product's tests in CI; on either route, for a long
measurement that a report leaves to the orchestrator. The other agents run only tests named by their
file and do not wait for such a measurement (WAY-441). No run and no measurement ordered here
replaces the final gate of step 10 (WAY-160).

## The branch of a run

Never push the task branch itself for a run or a measurement. Push its head to a branch of its own
on the remote, `git push origin HEAD:refs/heads/<task branch>-run-<n>`, where `<n>` counts the runs
and measurements of the cycle from 1, and start the run or the measurement on that branch. A
recovery may still reset the task branch, back to its base or, in a correction, to the head the
request held. The remote task branch then holds none of the discarded commits, so the next push of
the task branch needs no force and brings no discarded code into the request.

Delete that branch only once its run or measurement has ended or been cancelled, since one that
still goes may need the branch. Delete it by its full name:
`git push origin --delete <task branch>-run-<n>`. Where you stop waiting for a run that has not
ended, leave the branch until you have read the result. At the latest, delete it before the request
opens, before you edit the description in a correction, or in a stop in a blocked request. Where the
run has still not ended there, cancel it first, as its host gives it (on GitHub,
`gh run cancel <run id>`), and delete the branch once the run has stopped. A run that you cannot
cancel keeps its branch. Neither that nor a deletion that fails stops the cycle: write the name of
the branch into *Events* and into *Checks* of the description.

## All the tests in CI

Order these runs only where the product lets all its tests be started in CI by hand on a branch and
says how. In any other product order none: its agents still run only named files, and the final gate
is the first run of all the tests.

- **After each merge of the target branch between slices:** push the branch of the run, start the
  run and dispatch the next slice at once. Whoever makes the merge runs only the test files that
  section 3 of `task-cycle/change/SKILL.md` gives for a merge.
- **After the last slice of a plan of more than one slice:** push the branch of the run, start the
  run and wait for its result before the review of the whole change, for at most 30 minutes from the
  push. Where there is no result by then, start the review and write into the record that there was
  no run. That is no unrun check of the request, since the final gate runs the same tests.

Give the reviewer of the whole change, in its handoff, the link, the commit and the result of the run
after the last slice, so that it repeats no test that the run gave on the same commit.

## A red run

A test here is any check of the run, the linter and the check of the foundation included. Take up a
red result once the slice under way has passed through its sub-steps of step 9, and before you
dispatch the next one. After the last slice, take it up before the review of the whole change. Go
through the failing tests in this order:

1. A test that the *Goal* of a slice announces as failing until a later slice is no error while that
   later slice is not made.
2. Run every other failing test on the last commit of the target branch that the task branch already
   holds, as step 10 gives for the final gate. A test that fails there too is not fixed.
3. Run again a test that lies outside the task's scope. Where it passes, no agent is dispatched for
   it, and the red result stays in the record (WAY-261).
4. One agent fixes all the others.

Dispatch that agent with `make-change`, in its variant "the fix of a review's findings", on the class
that "The end of a code review" gives for the fix of findings on the planned route. Its handoff
gives, in place of a findings file, each failing test with the words of the run's log. The fix has no
review of its own: the review of the whole change judges it, and the handoff of that review gives the
range and the report of the fix. Order no new run because of the fix. Its agent runs the test that
failed, and the final gate checks the rest.

Record the fix in *Events* and not under *Review rounds*, and give no file of it a name that holds
`findings`. The audit of the process looks for two turns in each fix round, the fix and its review,
and this fix has one (WAY-438).

A result that comes after the review of the whole change has started goes into the record alone.

## A long measurement

Where the product gives no place in which you can order the measurement, resume the agent that listed
it to run it and wait for it.

- **Order.** Order the measurement after the last slice that changes what it measures, or, without a
  plan, after the author returns. Push its branch and start the measurement where the product says.
  Join the measurements that several reports list into one where the command allows it.
- **Wait.** Wait for the result before the review of the whole change. For a measurement that a fix
  or a correction made after that review lists, wait before the review of that fix or correction.
  Wait at most twice as long as an earlier such measurement ran, or 30 minutes where you do not know
  that time, counted from the start of the measurement.
- **No result.** Start the review. Look for the result once more at the start of step 12, or, in a
  correction, before its gate and its measures of the cycle are run. Where there is still none, the
  description names the measurement as a check that did not run.
- **A result that does not meet a requirement of the task.** Give it to one agent to fix, as "A red
  run" gives for a failing test; without a plan that agent is the author, resumed. The agent tunes
  numbers, so it repeats the measurement itself and waits for it.
- **The same result, read after the review has started.** The review no longer judges the fix, so
  the fix gets a review of its own, as "The end of a code review" gives, with a findings file that
  holds the result. Where the return step has already run, it compares the range of this fix too.

## The record

Write each run and each measurement you order into *Verification* of the record: its link, the commit
it ran on, its result and its time.
