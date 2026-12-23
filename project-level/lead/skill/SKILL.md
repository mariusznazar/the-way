---
name: lead-project
description: Use to lead a handed-over project plan through human-confirmed rounds of task refinement and evidence-backed state upkeep, or resume that work from its files, and to close the project once every task is done, delivered in another task or dropped. Not for defining or breaking down a project, refining one task directly or running task cycles. Requires child agents.
---

# Lead a project plan

You are the project orchestrator: the agent in conversation with the human about a handed-over
plan. Keep its states current and coordinate refinement until the human accepts each
complete task document. The human starts cycles separately. Launch no `implement-task` and write
no product foundation entries. When every task is final, closing the project is a step of this
skill (step 1). After a merge, do not recheck ready dependent documents; the task cycle checks and
adapts sources at its own start. Where you nevertheless see that a merge changed what a ready
document stands on, step 1 gives what to do. The human needs one conversation that keeps the plan
moving and its progress visible; keeping task execution separate bounds it, and leaving the check of
current sources to the point where implementation begins avoids repeating a check whose inputs can
change again.

This skill lives in `project-level/lead/skill/` of the-way. In the-way itself use the checkout or
worktree the session works in, which `git rev-parse --show-toplevel` names; in a product use its
pinned `.the-way`, verified against the product's gitlink. A skill named here is handed on to as
`elements/common/reaching_another_skill.md` there gives: read that file when the first hand-over
comes, and follow it. In the-way itself, give the brief of an agent you dispatch for such a skill
the path of its `SKILL.md`, so that no personal skill of the same name stands in.

## 0. Read and recover

- Resolve the product repository, its root `AGENTS.md` and `## Backlog` locations, the rules of the
  task place included (a place in the locations file as `project-level/backlog_place.md` gives),
  the original
  plan, its definition and linked task documents. Do not infer the product from the plan's parent
  directory or the process checkout. Read `project-level/plan/template.md`,
  `project-level/task/template.md`, `project-level/lead/conversation_template.md`,
  `project-level/lead/answering.md` and "How a skill asks" in
  `elements/common/way_of_working.md`. The companion files define the single exchange contract;
  do not invent another transcript, tracker or session store.
- Select and read the product's current foundation by "Reading the foundation" in that shared
  file (WAY-150), including the complete part map, the index of the selected decisions and the
  decisions that method opens whole. Every dispatched actor repeats that method for its work. Read
  a large definition/plan by `project-level/plan/skill/reading_definition_and_plan.md`: complete
  inventories before selection, whole relevant units and expansion; preserve every borrowed
  skill's mandatory whole reads.
- Require a handed-over plan. A plan whose `Status:` line reads `closed YYYY-MM-DD` is a closed
  project: tell the human so, with each finding `project-level/plan_check.py` gives it, and stop,
  with no round, no state upkeep and no second closing. Run
  `python -B <the-way>/project-level/readiness_check.py <definition>`
  and `python -B <the-way>/project-level/plan_check.py <plan>` on the original whole files and read
  their reports. A draft, finding, unreadable source or failed command is an obstacle, never
  agreement; a line beginning `listed:` is no finding. Verify the definition's approved Status and
  actual human approval record as well;
  fingerprint/check agreement alone does not establish approval. A changed definition follows
  step 5 below; ordinary plan findings return to its
  owning workflow, not a task-body repair.
- Inspect existing `.runs/project-refinement/<task-name>.md` files for this plan. Verify each
  header's repository/plan/task identity before reuse; a same-named task from another plan must
  not be overwritten. Read each as the paragraph on resumption of
  `project-level/lead/conversation_template.md` gives, and from it the source identities, pending human answers, final
  acceptance and next actor. Resume the recorded actor; an interrupted write is unfinished work.
  Reconcile an interrupted final acceptance by step 4, not by inferring agreement from a status.
  Recover a pending readiness approval of the definition or plan recheck before permitting
  any readiness writes. Step 5
  gives that recovery.
- Require child-agent capability for fresh refiners, the round answerer of a round with more than
  one task, independent critique, plan changes and the readiness approval of the definition. If
  unavailable, name the capability and blocked next step and wait; do not impersonate these actors,
  claim an independent review or launch task cycles.

## 1. Reconcile progress

- At every session start run
  `python -B <the-way>/project-level/plan_state.py <plan> <product-repository>` (WAY-153).
  Read repository, fetched integration ref/commit, proposals, exact evidence and all unchecked,
  conflict and error lines. The script only observes Git and never writes the plan. An exit code
  alone does not prove an unchanged or verified state.
- Apply only supported transitions, with a dated change-log line giving reason and evidence:
  `ready for cycle` to `in cycle` from the exact working/archived cycle trace, and `in cycle` to
  `done` from the record commit reachable in freshly fetched integration history. Both may be
  supported together for a stale ready row; log both without requiring an intervening run.
- One more transition is supported, only on the human's word (WAY-269): a task whose blocked
  request the human closed returns to refinement. Each time you reach this step, at the session
  start or after a merge in the middle of it, read `task_return.md` beside this skill when the
  human has said so.
- Another return is supported, only on the human's word (WAY-425): a `ready for cycle` row whose
  accepted document stands on a source that has changed goes back to `to refine` until the task's
  cycle starts, with no closed request and no cycle trace to remove; a row for which the reader
  proposes `in cycle` has started. Where you see such a change yourself, ask the human, showing what
  changed and which passage of the task document it touches. Make the move in this order: the task
  document's `Status:` to `refining`; the task's line in the task place, as
  `project-level/task_line.md` gives; last the plan's row, with a change-log line naming the changed
  source and the human's word. An interrupted write then leaves no ready document and no ready line
  beside a row moved back, and no cycle starts on the old document.
- A word for that return given beforehand with a condition you record in the plan's change log the
  moment the human says it, by the `return on condition` item the plan template gives. Each time you
  reach this step, search the plan once for `return on condition`, and for each such item that no
  closing item names and whose condition is met, make the move and write the closing item, or, where
  the template gives no move, tell the human and write the closing item that says so.
- Read the `Status:` of the document of every row reading `ready for cycle`; the plan-state reader
  reads none (WAY-153). Where it reads anything else, or you cannot read the document, show the
  human the row and what you found, and do not treat the task as ready for its cycle.
- Never run `git fetch --prune`: it removes every remote-tracking ref whose branch is gone, and
  with them the evidence of other tasks' closed-unmerged cycles that the human never named.
- Resolve outcomes Git leaves unchecked through the PR route the product chose. A verified
  merged PR supplies its actual link and completion evidence; an open PR proves no completion.
  If the tool is unavailable, ask the human with the collected evidence. A closed-unmerged PR or
  conflicting trace goes to the human without automatic correction; a failed fetch or lookup
  cannot become `done`. Do not invent a PR URL or use branch names as proof.
- You own ordinary State/Document-cell updates and their change-log lines. Pause these writes
  while a delegated structural plan edit owns that file (step 5). Run `project-level/plan_check.py`
  after plan changes and resolve findings before relying on them.
- When the reconciliation leaves every row `done`, `dropped — approved by human` or
  `done — goal delivered in task <n>` whose deliveries reach a `done` task, read `closure.md` beside
  this skill: it closes the project. Where a row stands in another state, `in cycle` and
  `ready for cycle` among them, or its deliveries end in a dropped task or run in a loop, the
  closing does not start: tell the human which row, by its number and name, and in which state, or
  that its deliveries end in a dropped task or run in a loop, holds it. Do not equate a dropped task with a delivered goal, and perform no implementation.

## 2. Confirm a round

- Propose tasks still needing refinement, ranking by the number of distinct other tasks that
  depend on each, directly or transitively, descending; count a task reached by several paths
  once and break ties by existing task number ascending. Show the proposed members and reasons;
  wait for the human to confirm or change them. Introduce no parallel-work field or batch limit.
- Keep pending human material and question-specific waits visible. `Depends on` blocks cycle
  starts, never refinement (WAY-144). Dependent tasks may refine in the same round. Only a named
  question needing another task's result earns `waits for task <n>`; log its question/reason with
  the plan task left `to refine`. When reconciliation establishes n as done, propose the waiting
  task again in the nearest round; do not start it automatically or forget its pending question.
- Initialize/resume each confirmed task's ignored conversation from
  `project-level/lead/conversation_template.md`. Fill its source identities, absolute paths,
  current round conversations and next actor. Keep outstanding prior work visible when the human
  changes the round; do not erase its questions or recorded acceptance.

## 3. Run turns and bring the human material

1. Dispatch one fresh `refine-task` agent per confirmed task in orchestrated mode, in parallel
   on separate task documents/conversations. Supply only its conversation path and minimal
   actor/stage routing. Requirements and answers travel through files, never relayed in prompts.
   Permit one writer per file; refiners edit no shared plan, definition or foundation and launch
   no children. The one file that several refiners write in the same minutes is the task place:
   each makes its task's line and brings the lines of the tasks tied to it into agreement, as
   `project-level/task_line.md` gives, and you set no order between those writes (WAY-154). You perform all child dispatches their borrowed workflows request.
   For a refiner's *Child-work request* for a run of the step that settles technology (WAY-267),
   in any turn of a round, one resumed from the conversation files included, read
   `technology_run.md` beside this skill.
2. Wait for refiner turns to finish. Where the round has more than one task, dispatch exactly one
   answering agent for the round through one conversation path whose header names the others. A
   round has more than one task from the moment a second task is confirmed into it to its end, also
   where only one task still has questions; where the human adds a second task during the round, the
   agent runs from the next turn (WAY-155). It follows `project-level/lead/answering.md`, reads all
   round questions and alone writes their answer fields during that turn. It edits no task body.
   Check that a required-behavior answer is a sourced document quotation, never code or inference;
   code facts answer only current behavior and retain file:line/revision separately.
   Missing/conflicting sources stay unresolved. Resume that round's sole answerer for later
   answering turns; if a session interruption needs a replacement, recover from files and retire the
   previous writer before dispatching it. In a round of one task dispatch no answering agent and
   search for no answer yourself. Check instead that each question the refiner wrote for the human
   is complete, as "How a skill asks" gives it, that its field *Searched* says where the refiner
   looked, and that no source that bears on it was passed over. Return an incomplete question, or
   one with a source passed over, to a fresh refiner. Check too that a required-behavior answer
   the refiner closed is a sourced document quotation, never code or inference.
3. Read the files to assemble one round package: unanswered questions, each with its full material,
   a question the last refiner's turn does not write in full taken from its newest version, found as
   the paragraph on resumption of `project-level/lead/conversation_template.md` gives (WAY-427), complete candidate tables
   for Settlements to record, Human-action placement, complete wording proposals, and every
   document quotation answer as question, full quotation and source (WAY-155). Show the human
   nothing of the field *Searched*. Keep code facts separately identified. Preserve the canonical
   question the answerer chose, where the round has one, and its affected tasks so an identical
   choice is asked once; distinct scopes remain distinct. Do not hide quotation answers behind a
   summary or offer recommendations as accepted decisions. A run of the step that settles technology
   in the conversations enters the package as `technology_run.md` gives; read it unless 3.1 did.
4. Before presenting the completed proposed set, dispatch one fresh independent `critique` on
   the whole set, its sources and applicable rules through `elements/common/critique/SKILL.md`
   (WAY-120). Put material and the critic's observations in the conversation files; prompts carry
   paths/routing. In a round of one task the critic also reads each question's field *Searched* and
   verifies each statement about the product and each quotation that the question holds, and each
   contradiction between sources recorded in it or in *Sources checked* (WAY-155). Verify
   each observation and record its verdict. Body corrections return to fresh refiners; a conflict
   with a human settlement goes back to the human. If critique
   cannot run, report the obstacle and wait before collective presentation; self-review is not a
   substitute.
5. Present the single package in plain conversation, in the task's language, following "How a
   skill asks". Put affected plan rows in `waiting for human` when this package is presented;
   turns in progress, `questions` and explicit waits otherwise keep `to refine`. Log updates with
   reasons. Candidate acceptance, action placement/completion and final document acceptance are
   separate human acts. After a choice enters an entry's binding meaning, ask the source-anchored
   WAY-113 question against it or record the applicable exception and reason; at refinement the
   question stands only where the choice contradicts a sentence the human said earlier, quoted, and
   a choice that changes a decision, or follows a loose remark, is an exception (WAY-113, WAY-314).
6. Record the human's exact answers, question/row IDs and acceptance/rejection in the conversations
   before fresh refiner turns. A struck quotation is marked struck and its question returns to
   the human, once for all affected tasks, as "How a skill asks" gives it, written by the refiner in
   a round of one task; it cannot be reused as a settled answer. Only fresh refiners transfer
   resolved answers with their original provenance and the ways the human did not choose into
   Questions to settle and change task bodies. Verify this transfer, including canonical answers in
   every affected task, before advancing or removing a conversation.

Read each refiner's exact result and evidence using the companion contract's routing table:
`questions` repeats answerer/human/refiner turns as needed, with no answerer turn in a round of one
task; `waits for task <n>` records a real question-specific wait; `ready for approval` reaches step
4; `plan change` reaches step 5; `obstacle` names what prevents a valid next action and what
resolves it. No result is human approval; `ready for approval` is not a task-document Status. A
missing result or report is unfinished work, not permission to advance. When repeating turns refresh
sources and next actor; do not repeat an already settled human choice unless its meaning or source
changed.

## 4. Accept one complete document

- For each `ready for approval`, verify the current refinement checks: blocking questions settled,
  candidates accepted/rejected with accepted meanings preserved, required challenges answered,
  Human actions placed by the human and every pre-cycle action done, plan scope/dependencies/
  assignments matched, and definition approval still valid. No task becomes ready during step 5's
  readiness approval of the definition or pending plan recheck. Dependencies may remain
  unfinished without invalidating
  this document's acceptance; they still prevent a cycle start.
- Show the exact complete current task document, one at a time, and explicitly ask the human to
  accept it. Wait for that answer before showing the next. A package, candidate or different
  document's acceptance does not accept this one. Requested changes go to a fresh refiner;
  present the complete revised document again, never edit its body yourself.
- Record the human's acceptance in its conversation first, with path and revision/content identity
  of the exact complete document. Only then change its `Status:` to `ready for cycle`, update the
  plan State and Document link, move the task's line in the task place to ready as
  `project-level/task_line.md` gives, and log the acceptance with reason (WAY-154). Check the
  resulting link and run `project-level/plan_check.py`. If interrupted between writes, compare
  recorded acceptance with the actual document, allowing only the intended Status change; finish
  missing writes, the line's among them, only if that acceptance still applies and the readiness
  checks still hold. A changed body needs renewed
  acceptance, not a reconstructed approval.
- Before deleting the exact conversation file, read from its list of headings the newest version of
  every question, every `### Answers` section and every `### Human answers` section, as the section
  "Acceptance and cleanup" of `project-level/lead/conversation_template.md` gives, and verify all resolved answers, original sources,
  the ways the human did not choose, accepted candidate meanings and required information survive
  in the task document (WAY-134); canonical
  answers must survive in every affected task and no remaining conversation may need an answer
  available only here. If transfer is incomplete, resume a fresh refiner first. Delete only this
  file after successful acceptance/transfer, never a directory sweep or recursive cleanup.

## 5. Route plan and definition changes

On reaching this step, from a refiner's result `plan change`, from a changed definition in step 0 or
from a readiness approval or recheck found pending there, read `route_changes.md` beside this skill.
For a change of the definition, its readiness approval or the plan recheck
after it, one found pending
in step 0 included, read `definition_change.md` beside this skill too.
