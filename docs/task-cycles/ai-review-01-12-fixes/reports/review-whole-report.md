FAIL 6ccbb12e1d0c09ac0bef6ae697c7f602118d5ec7

# Review of the whole change — task cycle `ai-review-01-12-fixes`

Range `45802dc2..6ccbb12e` (three commits: `71cb150b`, `267d4008`, `6ccbb12e`); `git rev-parse HEAD`
in the worktree gave `6ccbb12e1d0c09ac0bef6ae697c7f602118d5ec7`, the head of the dispatch. One
author, no plan, so no slices and no slice reviews; every finding below comes from the one author's
change.

## Findings

### Critical

none

### Important

**I1 — WAY-406 sets a looser condition for leaving the walk than the plan skill and the plan
review do.** `foundations/decisions.md:7311-7313` (WAY-406, second paragraph of its binding
sentences, written by this change) against `task-cycle/plan/SKILL.md:204-206` and
`task-cycle/skill/planning.md:18-20`.

The entry says: "A slice of a plan leaves the walk of requirements of the task to a later slice only
where the running product does not show its change before a later slice is made; its *Goal* then
names the slice that takes the walk over …". The second "a later slice" is any later slice, not the
slice that takes the walk over. The plan skill says: "leaves the walk of that change to a later
slice only where the running product does not show the change before that later slice is made", and
the plan review checks "the leaving slice changing something the running product does not show
before the later one is made". The two are different rules. Take slice 1, which adds data; slice 3,
which adds the screen that shows the data; and slice 5, which adds another screen. A plan that leaves
slice 1's walk to slice 5:

- meets WAY-406, because the product does not show slice 1's change before *a* later slice (slice 3)
  is made;
- fails the plan skill and the plan review, because the product shows that change before slice 5 is
  made.

The stricter reading is the one the change means. The WAY-406 pair says "data which only the screen
of a later slice shows … leaves the walk … to that slice". Its rationale says "The leaving stops where
the product already shows the change, since otherwise the cases gather on a late slice whose agent
did not write the code". The task's *Context* rejects leaving without a condition because "wszystkie
przypadki spadłyby na ostatni kawałek widoku" (every case would land on the last slice of the
screen). Only the binding sentence, the one text that binds, says less. The source is no help here:
row 1 and *To do* 3 both say "przed późniejszym kawałkiem" (before a later slice), which in Polish
can be read either way.

Why it matters: this task exists to close exactly this kind of gap (AIR-765), where an instruction
says two different things in two places. As it stands, a later change of `plan/SKILL.md` that
loosens the bullet to match WAY-406 passes any review that compares it with the decision, and the
case that results is the one the rationale rejects: requirements whose screen already exists wait
for a slice whose agent did not write their code. WAY-263 grades it Important, since the change's
files restate the entry differently. The fix is one word in the entry, "before that slice is made",
or the same reading said another way. That is the reading the plan skill, the plan review, the pair
and the rationale already take.

Evidence: the three quoted lines above, read on the head `6ccbb12e`.

Contradiction: yes — WAY-406, second paragraph of its binding sentences (the entry this change
writes), against which `task-cycle/plan/SKILL.md:204-206` and `task-cycle/skill/planning.md:18-20`
state a narrower rule.

### Minor

All three lie within the task.

- **M1 — `foundations/decisions.md:7585-7586`** (WAY-420, last paragraph of its binding sentences):
  "In this area this decision prevails over WAY-229: the class of a slice that the orchestrator adds
  so, the orchestrator sets, by the measure of that decision." The word order is inverted and "adds
  so" leans on the paragraph before it, so a reader has to parse the sentence twice before seeing
  that the orchestrator sets the class of the slice it adds at the end of the plan. A plain order
  says the same thing in one reading: "In this area this decision prevails over WAY-229: the
  orchestrator sets the class of a slice it adds at the end of the plan, by the measure of that
  decision." The meaning is not misread, only slowed down, so Minor.
- **M2 — `foundations/decisions.md:7330-7331`** (WAY-406, *Verification*): "an agent compares the
  author's or executor's report, the review and the request with the decision". The change added
  two violating examples that only a plan shows: "a slice leaves a walk to a later slice while its
  *Goal* does not name that slice and the requirements left" and "a plan writes into the *Goal* or
  the *Checks* of a slice the ready cases of a walk left to a later slice". The material named for
  the comparison lacks the plan, so an agent that compares only what the field lists cannot see
  either violation. Adding "the plan" to that list closes the gap, as WAY-420's *Verification* does
  ("the agent's report, the plan, the diff and the cycle").
- **M3 — `task-cycle/change/SKILL.md:132-133`**: "a command in a terminal, data the product shows —,
  or a slice whose section leaves a walk …". The comma after the closing dash is stray punctuation.
  Closing the aside with the dash alone, or recasting the bullet into two sentences, reads cleanly.

## Coverage of the task

- *To do* 1: `task-cycle/plan/SKILL.md:127-131`, a bullet of its own right after "A slice is narrow…".
  It cannot stand inside the fenced form at the field *Goal*. It copies a choice word for word and
  states another slice's contribution in its own words (answer 5a), with one sentence of reason
  (WAY-293). Met.
- *To do* 2 and 4: `task-cycle/skill/planning.md:15-20`, inside the review sentence and beside the
  WAY-136 item. Met; see I1 for the wording of the condition against WAY-406.
- *To do* 3: `task-cycle/plan/SKILL.md:204-210`, right after the bullet on failing tests. It covers
  the condition, the *Goal* of the leaving slice naming the taker and the passages, the section and
  *Read* of the taker, cases drawn by the taker's executor (WAY-407) and no ready case. Met.
- *To do* 5: `task-cycle/change/walkthrough.md:11-14`, after the first paragraph. The list of the
  report at `walkthrough.md:111-113` and in `change/SKILL.md:199-204` gains the requirements left
  to a later slice. Met.
- *To do* 6 / row 1: the binding sentences of WAY-406 (`decisions.md:7301-7315`), the pair
  (`7337-7350`), the *Rationale* (`7356-7365`) and the *Rejected* (`7397-7406`). Met, apart from I1.
- *To do* 7 and 10 / rows 2 and 4: `change/SKILL.md:40-53` (search of the whole repository, what
  counts as a place, scope by role) and `change/SKILL.md:208-214` (the report item, with the
  sentence on why a search that succeeded stays out of **Searches not found or unclear**). Met.
- *To do* 8: `change/fix.md:14-16`. Met.
- *To do* 9: `planning.md:57-69` (the three branches, settled before the next dispatch, no route
  through the fix) and `skill/SKILL.md:502-512` (the new section in the mechanical check, and a file
  changed outside *Change* after a send-back that counts as no mismatch). Met.
- Row 2 → WAY-420 (`decisions.md:7564-7639`), in its section and with the section's sentence
  extended. Its binding sentences agree with `change/SKILL.md` section 1, `fix.md`, `planning.md`
  and `skill/SKILL.md` step 9.3. The pair holds each part of the binding sentences: the search of
  the whole repository, what stays as it is, the one author, the fix and the other defect, the
  slice, the three branches, settlement before the next dispatch, the class of an added slice.
- Row 3 → `plan/SKILL.md`, row 4 → `change/SKILL.md`, each with one sentence of reason and no entry,
  as WAY-293 gives for the-way's own log.
- Fidelity: I compared the *Rejected* of WAY-406 and WAY-420 with the *Not chosen* lines of
  questions 1-4 and the *Context*; nothing was altered or invented beyond the examples, which are the
  writer's to choose. The precedence of WAY-420 over WAY-229 rests on the author's reading that
  adding a slice in the plan's form includes setting its *Model*. I judge that the accepted passages
  of question 3 ("prowadzący dopisuje kawałek na końcu planu", the orchestrator adds a slice at the
  end of the plan) give that outcome, since the form of a slice carries the field. The request must
  name it with those passages (WAY-25), as the author's report says it will.

## The author's own-work check and walk

- The requirement it names, a place of the-way left stating the old rule, is where a change about
  stale places is weakest, and its searches over the tracked files would catch it. My own searches
  found no further stale place (see the checks below). It did not compare the binding sentences of
  WAY-406 with the plan skill's wording, which is where I1 lies.
- Walk: "The change alters no behaviour a user sees in a running product". This agrees with the
  diff, which changes only decisions and instruction texts.

## Structure

`task-cycle/change_file_sizes.py` gives +105 lines in `foundations/decisions.md` and +2 to +22 lines
in the six instruction files. No script changed. The size invariant's test
(`agent-instructions/test_size_invariant.py`) passed in worktrees of both the base and the head,
since the rule of size covers scripts only. No finding of structure.

## Declined to judge

- A defect that a fix or a correction only names in its report has no stated way to the request.
  The task asks for the naming alone; outside its scope.
- The review of the whole change (`task-cycle/review/whole_change.md`, `task-cycle/review/SKILL.md`)
  is not told to check that a slice that took a walk over walked the requirements left to it. The
  task asks for that check in the review of the plan only; outside its scope.
- `task-cycle/review/fix.md:25` makes "an issue outside the fix diff" a Minor or out-of-scope note,
  so a stale copy that a fix left outside its diff, against WAY-420, could not block. The task does
  not touch the review of a fix; outside its scope.
- In a product, "search the whole repository" also reaches the pinned `.the-way`, which the product
  does not change. The task does not raise it, and a product's fact is unlikely to stand there;
  outside its scope.
- The agent of a plan's *Foundation entries* and the agent of a planned return step read
  `make-change` but fall under no role of WAY-420. The task scopes the rule to four roles (question
  2); outside its scope.

## Checks run

| Command | Where | Exit | What it showed |
|---|---|---|---|
| `git rev-parse HEAD` | reviewed worktree | 0 | `6ccbb12e…`, the dispatch's head |
| `git diff 45802dc2..6ccbb12e`, `git log 45802dc2..6ccbb12e` | reviewed worktree | 0 | 7 files, 3 commits |
| `python -B instruction-files/check_instructions.py` | reviewed worktree, head | 0 | 0 error, 0 warn, 5 info |
| `python -B elements/common/foundation_check.py` | reviewed worktree, head | 0 | 0 errors |
| `python -B task-cycle/private_paths_check.py foundations` | reviewed worktree, head | 0 | 5 files, 0 listed |
| `python -B task-cycle/change_file_sizes.py 45802dc2 6ccbb12e` | reviewed worktree | 0 | the table above |
| `python -B -m unittest test_size_invariant` (in `agent-instructions/`) | worktree of the base | 0 | 4 tests OK |
| `python -B -m unittest test_size_invariant` (in `agent-instructions/`) | worktree of the head | 0 | 4 tests OK |
| `python -B gate/run_tests.py product-guidelines` | worktree of the head | 0 | 14 tests OK |
| `python -B gate/run_tests.py agent-instructions` | worktree of the head | 0 | 53 tests OK |
| `python -B gate/run_tests.py task-cycle` | worktree of the head | 0 | 620 tests OK, 2 skipped (Windows) |
| `python -B gate/run_tests.py elements/common` | worktree of the head | 0 | 317 tests OK |

Manual checks: searches with Grep over the tracked files outside `docs/` and `.runs/` for statements
of the old rules. I searched for who walks and when (`walks? through …`, `\bwalk\b`); the lists of a
report's sections (`Searches not found or unclear`); the plan review's list (`every slice fits`,
`Review the plan`); a fix's growth (`grows? beyond`, `as small as the finding`); files outside a
slice's *Change* (`\*Change\*`, `outside … Change`); the section sentence of "The work of a cycle's
agents"; every reference to `WAY-406` and `WAY-229`; and `decision:` lines citing the decisions in
play. None found a stale place. `task-cycle/plan/SKILL.md:132`, "*Change* names every file the
slice changes or creates", I judged an instruction to the planner and not a stale statement, since
the file changed after a send-back is one no plan foresees. The full gate was not run: it is the
cycle's run (CI on the request).

## Reach beyond the dispatch

- `elements/common/way_of_working.md` ("Reading the foundation") and `product-guidelines/reading.md`:
  the method of my own selection.
- `task-cycle/change/slice.md`, `task-cycle/review/fix.md`, `task-cycle/skill/SKILL.md` lines
  116-129, 280-319 and 470-539: callers and neighbours of the changed texts, to check for stale or
  contradicting statements.
- `foundations/invariants.md` lines 1-195 and the list of its *Part* lines; `foundations/glossary.md`
  searched for "slice", "walk" and "Goal": the invariants and terms the change reaches.
- `installation/README.md`, searched for `check_instructions`: the command of the instruction-file
  check.

## Working copies

All in `.runs/review-whole/`. That held the
decision index of my selection (`index.md`, `sections.md`), the outputs of the checks, and two
detached worktrees, `…\.runs\review-whole\base` at `45802dc2` and `…\.runs\review-whole\head` at
`6ccbb12e`. I removed both worktrees with `git worktree remove --force`, then ran
`git worktree prune` and removed the directory. `git worktree list` no longer names them. No
remainder.

## Unread material

10 decisions of the index of my selection read whole: WAY-25, WAY-136, WAY-148, WAY-229, WAY-289,
WAY-406, WAY-407, WAY-408, WAY-410 and WAY-420. The index covered the sections "The course of a task
cycle", "The work of a cycle's agents", "Review of a change", "Decision entries and the decision
log" and "Accepting and applying decisions", plus the parts `task-cycle` and `decisions` and the
decisions in play. It listed 49 decisions in full and 116 by heading alone. WAY-294 bears on the
new report item and was read in part: its binding sentences, *Verification* and the start of its
*Rationale*, not its *Rejected*. Guideline files: `guidelines/coding.md` and `guidelines/testing.md`
read whole. No kind file applies, since the change has no code. Otherwise none.

## Searches not found or unclear

none
