PASS 8315a4a55373e61d8cb6b0ef8a77e67227bc1392

# Review of the whole change: return-accepted-task-to-refinement

- Range: `cfe0e8e63988eb3113541e14ee4177e36050af6b..8315a4a55373e61d8cb6b0ef8a77e67227bc1392`,
  commits `9cb6310d` and `8315a4a5`; `git rev-parse HEAD` gives the head named in the handoff.
- Route: independent task, no spec, no plan, one author; no slices.
- Counts: blocking 0; Minor 4 (3 within the task, 1 outside it); out of scope 1 (the Minor finding
  M2).

## Findings

### Critical

none

### Important

none

### Minor

**M1 — within the task.** `project-level/lead/skill/SKILL.md:12` still says, unqualified, "After a
merge, do not recheck ready dependent documents; the task cycle checks and adapts sources at its own
start", while the change adds at `project-level/lead/skill/SKILL.md:83` "Where you see such a change
yourself, ask the human, showing what changed and which passage of the task document it touches",
and WAY-425's complying example (`foundations/decisions.md:5664-5665`) has "an orchestrator that
sees a merge change what a passage of a ready document stands on asks the human". The two read
together (do not look on purpose; ask where you happen to see it), so no sentence contradicts the
other, but an orchestrator that takes the opening sentence literally will rarely "see" such a change
after a merge, which is exactly the moment WAY-425 has in mind. Why it matters: the route where the
orchestrator itself notices the change (Answer to the task's first question: "gdy zmianę widzi tylko
agent, pyta z gotowym dowodem") can go quiet in practice. A clause at `SKILL.md:12`, such as "but
where you see that a merge changed what a ready document stands on, step 1 gives what to do", would
close it. Evidence: the two quoted lines; `git grep "recheck ready"` finds the opening sentence as the
only statement of that rule, so the author's search for other places (which did not include it) left
it untouched.

**M2 — outside the task.** `project-level/lead/skill/task_return.md:8-10` now has the orchestrator
return the task's line to refinement before it moves the row on the closed-request route (WAY-269),
but on that route the document's `Status:` stays `ready for cycle` until a refiner's turn sets it to
`refining` (`project-level/task/skill/orchestrated_mode.md:78`, `draft.md:13-14`). For that interval
the row reads `to refine`, the line reads "in refinement" and the document still reads
`ready for cycle`; the new check of step 1 (`SKILL.md:94-96`) reads only rows that read
`ready for cycle`, so it does not see this mismatch, and the start of a cycle checks only the
document's `Status:` (`task-cycle/skill/SKILL.md:31`). "Back to refinement"
(`project-level/task_line.md:79`) says the line returns "in the same move" as the document; on this
route the two moves are apart, as the author's own choice 4 states. Why outside the task: the
document `Status:` left at `ready for cycle` on the closed-request route predates this change, and
the task's item 3 orders the writes only for the new route; the change adds only the line, which item
5 asks for "dla każdego zadania". Fixing it would mean ordering the same three writes (document
`Status:`, line, row) in `task_return.md` as well, a change of the WAY-269 route the task did not
ask for.

**M3 — within the task.** Lines the change adds run past the width of the surrounding text, though
the second commit is named as rewrapping *Rejected* of WAY-153: `foundations/decisions.md:5438`
(about 150 characters: "host — it couples observation to a host-specific executable; inferring
completion from a local trace — unfinished or abandoned work looks delivered;"),
`project-level/task_line.md:4` and `:6`, `project-level/task/skill/draft.md:16`; and
`foundations/part_map.md:94-96` leaves a three-word line ("derivation of the"). No rule of the-way
sets a width for Markdown, so this is polish only; a reader loses nothing.

**M4 — within the task.** The fixed keyword `return on condition` stands in
`project-level/plan/template.md:182-184` and `project-level/lead/skill/SKILL.md:89-93` with no
sentence of its reason; WAY-293's second paragraph (`foundations/decisions.md`, "In the log of
the-way, a rule that stands in one skill or template of the-way stands there with one sentence of
its reason") asks for one, and WAY-425, the decision both places name, does not mention the keyword.
The reason is at hand in the source of the task's fourth question: one search finds the words not
yet carried out, with no reading of the growing log. Why it matters: a later editor sees a fixed
English keyword in a Polish log with nothing saying why it may not be reworded. Evidence: the quoted
lines; no sentence with "search" or "once" in the template paragraph.

## Check against the task

- To do 1 (`project-level/plan/template.md:108-116`, `:182-193`): the second way back, `ready for
  cycle` until the cycle starts, source changed, on the human's word, no closed request and no
  cycle trace; the word beforehand with a condition; the keyword `return on condition` for the
  recording item (task, condition, human's words) and for the closing item, which names the
  recording one by its date. Met.
- To do 2 (`project-level/lead/skill/SKILL.md:80-93`): supported transition with a change-log line
  naming the changed source and the human's word; the orchestrator that sees the change asks with
  what changed and which passage it touches; the conditional word recorded when said; one search per
  reconciliation, closing line on the move. Met.
- To do 3 (`SKILL.md:84-88`): order `Status:` → line → row, with the stated purpose. Met.
- To do 4 (`SKILL.md:94-96`): the orchestrator reads the `Status:` of every `ready for cycle` row's
  document and shows a mismatch instead of treating the row as ready. Met.
- To do 5 (`project-level/task_line.md:75-84`, `:3-6`): new section beside "Move to ready", which
  stays unchanged; line back to the task place's status for a task in refinement, for every task;
  the orchestrator for a plan task in the writes of item 3, the refiner otherwise; ask once where
  the rules are silent; the opening paragraph names the move at `refine-task` and `lead-project`.
  `draft.md:15-16` points the refiner to the new section, so `refine-task` reaches it. Met.
- Settlement row 1 → WAY-425 (`foundations/decisions.md:5651-5681`): meaning matches the row (the
  word given at once or beforehand with a condition; the orchestrator that sees the change asks with
  the evidence); *Rejected* holds the one way the row's source (first question) keeps, the agent
  returning on its own, with its cost. Number 425 is the next free one; the entry stands at the end
  of the section "Project plan" (WAY-18). Held by a pair of examples (WAY-12).
- Settlement row 2 → sentence of WAY-153 (`foundations/decisions.md:5404-5406`): meaning matches the
  row; *Rejected* gains the way the row's source keeps (the reader reading `Status:`), with its
  cost; the pair of examples is extended for the new part. The sentence is true of the code:
  `project-level/plan_state.py` reads `Status:` only of the plan and the definition (lines 641-654).
  The binding paragraph stays at three sentences; the check of the foundation reports no error.
- Out of scope respected: nothing touches the loop2 plan.
- Fidelity to sources: nothing quoted from the task's sources is altered. The choices the author
  added (closing item "not moved"; a row for which the reader proposes `in cycle` counts as started;
  the line moved in `task_return.md`) fill gaps the task leaves and stay within what WAY-425 says.

## Foundation and guidelines

- Touched parts: decisions, part-map, project-level.
- WAY-05, WAY-12, WAY-18, WAY-19: the new entry and the changed entry keep the limits, are held,
  stand in the right section and take the next free number.
- WAY-107: no status of a line is written into the-way's text; "Back to refinement" takes it from the
  rules of the task place and asks once where they are silent. The list of matters in
  `task_line.md:6` adds "the return to refinement"; WAY-107's list is open.
- WAY-154: the orchestrator's new writes (document `Status:` to `refining`, the line, the row) are
  outside a task document's body, which stays the refiner's.
- WAY-315: the new way holds only before the cycle starts, as WAY-425 and both skill texts say.
- Invariants of the touched parts: `project-plan-form` (the new change-log items keep the form
  `- YYYY-MM-DD — …`, which `plan_check.DATED_ITEM` takes; none matches `SIDE_BY_SIDE`);
  `project-plan-state-evidence`, `project-plan-state-subprocesses` (the reader is unchanged). No
  invariant test changed.
- Guidelines: the change alters no code and no test (no `.py` file in the range), so by
  `product-guidelines/reading.md` no file of `guidelines/` applies; none was read whole for this
  review.
- Reserved choice: none settled.
- Tests: the change adds none; it changes instruction text and foundation entries only, and the
  pairs of examples hold the new sentences.
- Own-work check of the author: it names the return of the line for a task outside a plan, which a
  sentence in `task_line.md` alone would never reach; the pointer in `draft.md` meets it. A fair
  pick; the weaker spot was the WAY-269 route (M2), which the author named under its choice 4.
- Walk through the running product: none, with a reason that agrees with the change (no behaviour a
  user sees).
- Structure of the code: `python -B task-cycle/change_file_sizes.py` shows growth only in Markdown
  files (+97 lines across seven files); no script changed, so the test of `function-and-file-size`
  has nothing new to report and was not run in worktrees (below).

## Declined to judge

- Whether the cycle's start should also check the plan row's state (`task-cycle/skill/plan_member.md`)
  — outside the task, which keeps the check at the orchestrator's reconciliation.
- The document `Status:` on the closed-request route (WAY-269) beyond the line — given as M2, judged
  outside the task.

## Checks run

- `git rev-parse HEAD` — `8315a4a55373e61d8cb6b0ef8a77e67227bc1392`, matches the handoff.
- `git diff cfe0e8e6..8315a4a5`, `git log cfe0e8e6..8315a4a5` — read whole.
- `python -B instruction-files/check_instructions.py` in the reviewed worktree — exit 0, "0 error,
  0 warn, 5 info".
- `python -B elements/common/foundation_check.py` — exit 0, "0 errors".
- `python -B task-cycle/change_file_sizes.py cfe0e8e63988eb3113541e14ee4177e36050af6b
  8315a4a55373e61d8cb6b0ef8a77e67227bc1392` — exit 0 (table above in "Structure of the code").
- `python -B gate/run_tests.py product-guidelines` — exit 0, 14 tests (holds the test that finds a
  pointer to a missing file, step or heading in the skills of project-level; the author's report did
  not run this directory).
- `python -B gate/run_tests.py project-level` on the head — exit 0, 302 tests, 137 s (started
  00:53:03, ended 00:55:21).
- `python -B elements/common/decision_index.py` with `--sections`, then with `--section "Project
  plan" --section "Task refinement and readiness" --part project-level --part decisions --part
  part-map` and `--decision` 269, 124, 142, 153, 154, 107, 315, 425 — exit 0, 26 listed in full,
  110 by heading.
- Manual: read `project-level/plan_check.py` (the change-log regexes) and `project-level/plan_state.py`
  (every `Status` read) against the new items and WAY-153's new sentence.
- Not run: the test of `function-and-file-size` in worktrees of base and head — the range changes no
  `.py` file, and the test counts lines of scripts only, so both runs would report the same.
- `git status --short` after every run — clean.

No check ran longer than 15 minutes.

## Reach beyond the dispatch

- `project-level/plan_check.py` (regexes at lines 85-115, change-log check at 425-445) and
  `project-level/plan_state.py` (`Status` reads) — to confirm the new items pass and WAY-153's new
  sentence is true of the code.
- `project-level/task/skill/orchestrated_mode.md:40-89` — who writes a document's `Status:` in
  orchestrated refinement (M2).
- `project-level/lead/skill/closure.md:10-20` and `project-level/lead/conversation_template.md`
  (grep hits) — places that state states and transitions.
- WAY-293 (binding sentences only) — for M4.
- `task-cycle/remarks_check.py` docstring — the form of this report.

## Working copies

`.runs/review-whole/` held the two
decision indexes and the log of the project-level test run; removed whole with `rm -rf` on its full
path. Nothing kept in `reports/`: no finding rests on a probe.

## Unread material

17 decisions of the index read whole: WAY-05, WAY-07, WAY-12, WAY-17, WAY-18, WAY-19, WAY-36,
WAY-114, WAY-124, WAY-134, WAY-140, WAY-153, WAY-269, WAY-313, WAY-314, WAY-315, WAY-425. Read
whole except the tail of *Rejected*: WAY-107, WAY-142, WAY-154. Of the other decisions listed in
full in the index (WAY-143, WAY-144, WAY-146, WAY-147, WAY-155, WAY-230, WAY-355, WAY-372, WAY-374,
WAY-377, WAY-378, WAY-411 to WAY-415), the binding sentences in the index were read and none bears
on the change beyond them. Guideline files: none applies (no code, no test), none read.

## Searches not found or unclear

none
