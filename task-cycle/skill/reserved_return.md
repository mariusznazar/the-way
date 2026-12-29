# A reserved choice

Read under "Design and execution choice" of `implement-task`, where an agent returned `reserved`,
or where the task at step 4, an agent's question or a report of `returned` needs a language, a
framework, a library, a store of data, a way of logging in or a place to run that the task, the
spec and the foundation do not settle.

No stage of the cycle settles a reserved choice, you included (WAY-268): the human settles it at
`settle-technology`, so the cycle ends in a blocked draft request and the task returns to refinement
(WAY-269).

## Check the choice

Read `project-level/technology/reserved_choices.md` of the pinned the-way and check the choice
against its rule before any answer: an agent's claim is no evidence, and no answer and no smallest
reversible reading settles a reserved choice.

- Where a source the rule names settles the choice, answer from it and resume the agent.
- Where the rule does not take the choice, go on by the route that fits: a choice of how to make the
  change is the agent's to make and yours to enter in the questions table, and an open design choice
  takes the recovery "Design and execution choice" gives.
- Otherwise stop, by the rest of this file: no spec is written (WAY-135), and a slice's executor
  gets no retry.

This check rules on no finding of a review. A finding that the change takes a reserved choice gets
its one fix as any other (WAY-162), and the agent of that fix returns `reserved` where it cannot
remove the choice from the change. Where you then find no reserved choice, answer the agent; the
finding stands, and the review of the fix judges it.

## Discard the attempt

Discard the attempt as "Design and execution choice" gives for an open design choice (WAY-135), its
foundation entries and the slices already made with it: the report kept, its last commit and files
recorded, the task branch reset to the recorded base — to the commit that moved the pin where step 2
moved it. Record the discard and its reason, the reserved choice, under *Discarded attempt* as
`task-cycle/record_template.md` gives it, and the choice under *Reserved choice*, and do not
continue at step 6.

A choice you find at step 4 has no agent report and leaves nothing to discard: the record holds it
under *Reserved choice*, and the rest of steps 4 and 5 sets up the branch, its base and the record.

## Open the request

Follow the steps of `task-cycle/skill/blocked_stop.md`, with these differences:

- The attempt is already discarded, as above, and no spec or plan is written either.
- Step 2 falls away: no gate runs, and none stands for the final gate. The tree equals the base, or
  the commit that moved the pin, whose gate step 2 of `implement-task` ran.
- The request opens on the commit that adds the record, before the commit that removes it. Commit the
  copy and push that commit, write and check the description, and open the draft while the record is
  its changed files. Then commit the removal of the copy and push it. The request therefore never
  rests on a host accepting a request with no changed files, and the branch still ends with only the
  pair of step 12. A host that closes the request when its diff empties changes nothing: the closed
  request keeps its description and its link.

## What the request states

The description takes the variant for a reserved choice of `task-cycle/skill/request_template.md`.
A remark on this request is no correction, and the cycle does not continue on it.

## After a correction

Where the agent of a correction returns `reserved` and the check above stops the work, the request's
code stands and only that correction's commits go: reset the branch to the head the request held
when the correction began, the correction's merge of the target branch included, none of them being
pushed to the request's branch yet, and record that reset base. The tree is then the one the request
already holds, so neither the gate nor a review runs on it.

Set *Reserved choice* in the record and repeat the record's pair of commits as `correction.md`
gives. Rewrite the description by the template's variant for a correction that met a reserved
choice, with the link to the record's new commit, check it, return the request to draft marked
`blocked` and edit its description from it. Its code stands until the human closes the request or
changes the remark, and `correction.md` takes a remark on it.
