# The planning route

Step 8 of `implement-task`, read only on the planning route: the planner's dispatch, the review of
its plan, and what each slice's handoff carries.

## The planner and the review of the plan

Only on the planning route, dispatch a fresh planner with `plan-task` (`task-cycle/plan/SKILL.md`), the frozen task, any
reviewed spec and the checks the move of the pin carried (step 2). It writes `plan.md` and its
size report `plan-size.md` in the record's directory and returns before any slice is made;
where it returns an open design choice instead, continue at step 6 with its report, where it
returns `reserved`, read `task-cycle/skill/reserved_return.md` and follow it, and where it returns
`blocked` with the question of a move, do as `implement-task` gives for `blocked`. Review the
plan for coverage of every item of the task, every row of *Settlements to record*, every
projected entry the task carries and every check the move of the pin carried, fidelity to the
task's sources, no code, checks that can actually run, every slice's *Goal* readable without the
rest of the plan, a test that a slice's *Goal* announces it leaves failing standing in the *Checks*
of the slice that makes it pass (WAY-136), the requirements whose walk through the running product
a slice's *Goal* leaves to a later slice standing in the section and the *Read* of that later slice,
the leaving slice changing something the running product does not show before the later one is made
(WAY-406), and a size report in which every slice fits, by ranges of a file or not.
Check too that the plan holds no neighbouring slices left to join and no *Depends on* that is only
the order of the slices, both as `task-cycle/plan/SKILL.md` gives them; a plan with either returns
to the planner. Two neighbours that the size report gives as `fits`, whose tokens and whose files
summed stand within the limits of `task-cycle/slice_size.py`, fit together.
Check each slice's *Read* against your own selection of step 2 and add to it in `plan.md` what the
slice needs and misses — a decision of a part it touches, an invariant it reaches (WAY-62), a
guideline file — then run the size script on the plan again; a slice it now reports too large
returns to the planner to be split. Check each slice's *Model* and *Risk*: a class other than the
default `cheaper` carries its reason (WAY-229), its *Checks* name focused checks and no run of
the gate (WAY-160), and those *Checks* name tests by their file, and a directory of tests only where
the product's own rules give no smaller selection (WAY-441). Check too that a
slice whose files the part map names as a trust boundary, or that holds
an operation that cannot be undone, is marked so — none where both answers of step 4 are no. Copy
its *Choices* into the questions table and record your go-ahead as provisional.

## A slice's handoff

A slice's executor gets, copied into its handoff, its section of the plan and the passages of the
task, spec and plan its *Read* names, and the reviewer of a slice the same selection; the plan's
*Read* is the source of that selection, which the planner proposes and you check and may add to in
the plan's review (step 8).
Where the slice's *Change* alters what a user sees in the running product and its executor walks
through that change, or through the part of it that its *Goal* leaves to no later slice (WAY-406),
its handoff says that this walk runs the product as `task-cycle/change/walkthrough.md` gives; in
the-way itself no slice has a walk (WAY-437). A
limit the handoff sets on running checks, such as the full gate held back for memory or for a start
signal, names the checks it holds back and does not hold back the walk, since an executor may read
a limit that stays silent on the walk as holding back its browser too.
When you build a slice's handoff, name each foundation entry of its *Read* by its identifier with
its range in the worktree as it stands then, since the foundation step and earlier slices may have
moved it, and an entry the foundation step wrote by its identifier and its new range; find a passage
of the plan again by its heading where the plan changed, and a range of code or tests again where an
earlier slice changed its file. Give the current ranges beside the copied section; where they differ
from the plan's, the current ones hold. A range the plan gives at a named commit, such as a range of
code an earlier slice deleted, stays as the plan gives it. Where your search does not find an entry,
look for its heading in every file of the foundation, the part map included, before you call it gone.
Where it is gone, name its successor or the slice that writes it. Where the plan's measure gave the
slice `fits by ranges of <file>`, its handoff says so beside the copied section, naming the file.
Where the copied section names a row of the task's *Settlements to record* by its number — in its
*Goal*, its *Read* or elsewhere, or through a row of the plan's *Foundation entries* whose *From*
names it — or names a row of the plan's *Foundation entries*, give beside it the words of each such
row, and beside those words the identifier of the entry the foundation step wrote for the row, where
that entry stands. Before you dispatch a handoff of a slice's executor or of a slice's reviewer,
run, from the worktree's root (in a product, the path starts with `.the-way/`),
`python -B task-cycle/handoff_rows_check.py HANDOFF TASK PLAN` on it, with HANDOFF the handoff, TASK
the frozen task of the record and PLAN the record's plan, and with `--fix` where it reports missing
lines; the script writes the rows' words under the copied section, in one block for the rows of
*Settlements to record* and one for the rows of *Foundation entries*, and you add only the
identifier to each line where the row's entry stands. That holds for both blocks: a line of a row of
*Foundation entries* whose entry the foundation step has written gets its identifier before you send
the handoff, from that step's report, which gives each entry its row in the plan, and a line with no
entry gets `no entry`. Where the script warns of a passage with a number it does not read, you also
check that passage and write by hand the line of each row it names that the blocks lack, since
`--fix` does not write it. The script itself ends a line of the second block with the identifier that
begins the row's cell *Entry*, where one does, and prints a warning for each line of either block
that counts for a row the section names and has nothing after its words but dashes, naming the line
and what to write there. A reference to a row of the plan's *Foundation entries* that the plan does
not hold gives no line and stops nothing: the script prints a warning that names the plan and the
row, which you see in its output as you dispatch the handoff.

The handoff of a slice lists no failing test: its executor measures each test that fails for it on
its slice's base (`task-cycle/change/slice.md`). Where a report shows a test that no *Goal* names
failing on the base too, or failing because the slice did what its *Goal* asks, give it an owner by
editing the plan before the next slice is dispatched. After the last slice, do so before the review
of the whole change.

Where an answer, a message or a merge changes a fact that the section of a slice not yet made states,
such as a number, a name or a command, correct that section in `plan.md`, its heading and its *Goal*
included, before you build the slice's handoff, and record the change in *Events*. Do not hand over
the old words with a note that something else holds. Correct facts only, never what the slice makes.
Ranges of lines are the exception: give the current ones beside the copied section, as above. The
slice's agent does not open the plan, and two accounts of one fact in its handoff leave it to guess
which holds.

A report of a slice's executor, or of the agent of the plan's *Foundation entries*, for which the
files it writes the entries in take the place of a *Change*, may name places outside its *Change*
that still state what it altered, and repeats of code it added that it could not merge within its
*Change*; settle a repeat as such a place, the files of its merge standing for its file. As you take its work in, before you dispatch the next slice,
settle each such place by the plan, which that agent does not see (WAY-420):

- no slice's *Change* holds its file: send the same agent back to change the place, commit it and
  name the file in its report as changed outside its *Change*;
- the *Change* of a later slice holds its file: add the place, with what the agent altered, to the
  *Goal* of that later slice;
- only the *Change* of an earlier slice, already made, holds its file: add a slice at the end of the
  plan that changes it, written as `task-cycle/plan/SKILL.md` gives a slice, its *Model* set by
  you.

No such place goes to the fix after a review, which reads its findings file and may never get it.

Settle in the same way a part of the task that a report says its slice left undone, or asks whether a
later slice makes: find it in the plan before you dispatch the review of that slice. Where a later
slice makes it, write into the reviewer's handoff the part, the number of that slice and the words of
its *Goal* that give it the part. Where no slice makes it, send the agent back or add the part to a
slice of the plan.
