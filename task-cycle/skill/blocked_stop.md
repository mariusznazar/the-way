# A stop in a blocked request

Read by the orchestrator of `implement-task` when the cycle stops for the human for one of the causes
under "What each cause changes". The steps are the same for every cause.

## The steps

1. Make nothing more on this code: no slice, no review, no return step, no reconciliation with the
   target branch. The request names each of these that has not run. Work done on code that waits for
   the human is done again once the answer changes the code. The branch stays as it stands, so the
   agent's commits stand in the request. No attempt is discarded, so *Discarded attempt* stays as it
   was.
2. Run the gate on the change on your own system at once, as step 10 gives its local run. It costs
   little, shows the human where the code stands and is the final gate of this request.
3. Set the record's status to `blocked`. Run `task-cycle/cycle_stages.py`, and beside it
   `task-cycle/cycle_measures.py` naming the same sessions, and set the models of the record's rows
   from `stages.md`, as step 12 gives.
4. Prepare the record's copy as "The record before it is committed" of `implement-task` gives. The
   request does not exist yet, so *Request URL and status* in the copy reads, word for word and alone
   on its line, `blocked draft, opened on this commit`. By this wording `project-level/plan_state.py`
   reports the task as blocked.
5. Commit the copy and its removal as step 12 gives.
6. Write the description as step 13 gives, in the variant of `task-cycle/skill/request_template.md`
   for the cause. It links the record by the SHA of the commit that adds it. Open the request from it
   as a draft marked `blocked`.
7. Do not wait for CI, since the code is unfinished (WAY-160). Where CI runs on the request, *Checks*
   says that the result of the run stands on the request's page and was not waited for.
8. Keep the worktree, take step 14 and end the cycle with the status `blocked`.

In a correction the request is already open. *Request URL and status* then keeps its address and
reads `blocked`. In step 6 return the request to a draft marked `blocked` and rewrite its
description.

## What each cause changes

- **A slice failed twice** (step 9, sub-step 4). Before step 2, record the last commit of the failed
  executor and reset the branch to the slice's base.
- **A question about a test that no source settles** (WAY-410). The question stands under *Needed
  from you*. No executor of a higher class tries again.
- **The question of a move where no part can be split off** (WAY-365). The same as for a question
  about a test.
- **A blocking finding that remains after the review of its fix**, in any code review of the cycle, a
  slice's included (WAY-162). This is no cause where the return step takes over every finding that
  remains, as "The end of a code review" of `implement-task` gives. Run no third round and do not
  rule on the finding. After the human's decision, the correction runs what has not run on the code
  that passed review or that the human accepted despite the finding.
- **The code is wrong at a finding that the return step took over** (WAY-162). The return step, its
  reviewer or the agent of its fix found it. Stop at once: run no fix, also where the same review has
  other blocking findings. The commits of the return step stay, and the request says what of them no
  review has judged. After the human's decision, the correction goes on as for the cause above.
- **A reserved choice** (WAY-269). `task-cycle/skill/reserved_return.md` gives what differs: the
  attempt is discarded, no gate runs, and the request opens before the record's removal.
