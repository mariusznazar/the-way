# Report — the return step (task ai-review-05-12-fixes)

## Status

done with concerns

The step changed nothing and made no commit; the head stays `72341ef9`.

## Return step

- **Foundation compared with code:** nothing no longer matched that the change brought; one input
  where the code falls short of WAY-148 predates the change and is under *Concerns*.
  - WAY-148, the entry the change rewrites, against `task-cycle/handoff_rows_check.py`, its tests and
    `task-cycle/skill/planning.md`: the block and its lines, the rows reached through *Foundation
    entries* by the place of the row, the limit on what names a row of a table of the plan, the run
    before the dispatch, the error, `--fix`, the identifier left unchecked, the clause `tests:`
    against the tests, and the *Rationale*. They agree, save the input under *Concerns*.
  - The entries the task names: WAY-406 against the new sentences of `planning.md` on the walk;
    WAY-160 against the same sentences, which hold no run of the gate for any agent; WAY-229, which
    nothing of the change touches; WAY-316 against `task-cycle/change/ui_check.md`; WAY-420 and
    WAY-11 against the new sentence of `task-cycle/skill/return_step.md`; WAY-344 against the reading
    of the plan (exit code 2 naming the file and the heading, the table or the column *From*, one
    test for each) and against the shared reading of the task's table. No entry needed a change.
  - The entries the search of the foundation found, those naming WAY-148: the decision on the
    reading of the foundation, WAY-160, WAY-164, WAY-229, WAY-260, WAY-373, WAY-420 and the passage
    of a rationale on the agent types. Each still holds.
  - Own search by the names and words the code adds (`Foundation entries`, `Coverage`, `Choices`,
    *From*, `warning`, `escaped`, `handoff_rows`, the plan's tables, the names of the new functions)
    over the five files of the foundation and over the repository. Other hits speak of other
    warnings (the check of instruction files; a way not chosen about a gate in the decision on the
    reminder of a review of the foundation) or of other tables, and none collides.
  - Part map, the parts `task-cycle`, `decisions` and `agent-instructions`: no file added or moved,
    the script and its test import the standard library alone, no part's files, dependencies or
    trust boundary change.
- **Decisions written or changed:** none by this step (WAY-148 was changed by the foundation step and
  the fix, marked `row 4`; no pair of examples was added, and no new test holds a part of its pair).
- **Invariants written or changed:** none
- **Environment facts:** none. The change rests on no source outside the product that the foundation
  lacks: that an escaped pipe is text of its cell is how the-way's own check of a project plan
  already reads its tables, and the forms of the cells *From* are inputs taken from the author's own
  cycles of a product, quoted by the task, and no source of a rule.
- **Glossary terms:** none
- **Part-map changes:** none
- **Projected entries written whole or in part:** none
- **Rows of *Settlements to record* written:** all six were written before this step, none missed:
  row 1 in `task-cycle/skill/planning.md`; row 2 in `task-cycle/change/ui_check.md`; row 3 in
  `task-cycle/handoff_rows_check.py` (description, code) and its tests; row 4 in WAY-148; row 5 in
  `guidelines/coding-check.md`; row 6 in `task-cycle/handoff_rows_check.py` (description, code) and
  its tests.
- **Choices that bind after the merge (WAY-36):** none to write. Those of the change stand where the
  questions of the decisions template send them: how a table's name is read, in WAY-148; the channel
  of the warning, the escaped pipe and the counting of the plan's rows, in the script with its
  description and tests; the wording of the instructions, in the skills; the two statuses, in the
  guidelines.

## Concerns

- A cell *Settlement* that holds an escaped pipe is cut at it. WAY-148 has the block give the words
  of the row and the script end with an error where a number has no line with those words; for such a
  row `--fix` writes the words up to the pipe and a line holding only those passes. The base does the
  same: probe `reports/return-probe-pipe.py`, output `reports/return-probe-pipe.txt`, exit 0, base
  and head alike (exit 0 on the cut line, the cut line printed where there is no block). I did not
  correct it: the change did not make it, the earlier reports name it as a defect outside the task's
  scope, and the task's answer to question 2 turns down a wording of this step that would draw
  changes of code's behaviour after the review of the whole change. The price of leaving it: until a
  task fixes it, an executor can get a settlement's words cut with no sign. It belongs among the
  request's findings outside the task's scope.

## Checks run

| Command | Exit | Note |
|---|---|---|
| `python -B elements/common/foundation_check.py`, at `72341ef9` | 0 | 0 errors |
| `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"` | 0 | 46 tests |
| `python -B .runs/author/return-probe-pipe.py .runs/author/pipe`, and its copy in `reports/` | 0 | the output reproduced byte for byte |

Not run: the whole gate (the orchestrator's or CI's, WAY-160) and the other test files, since the
step changed no file. No check ran longer than 15 minutes.

## Own-work check (WAY-164)

- **Requirement most likely unmet:** the return step's own, that no place states as what holds today
  what the change altered and still says the old thing (WAY-420, and the sentence the change adds to
  `return_step.md`).
- **Check:** the search below over the whole tree.
- **Showed:** no such place left.

## Other places that state what changed

none to change: this step altered nothing a file states. The search for what the change altered: the
call of the script and its name; the reading of row numbers and the block; the statements of what the
return step corrects; what a handoff of a slice says of the walk and of a push; the tables of the
files of the kind `check`; the cells *From* and the tables of the plan in the skills.

- Found and left, still true: `task-cycle/record_template.md` ("The return step corrects in the same
  change whatever no longer matches"), `README.md` on the return step, `task-cycle/skill/SKILL.md`
  (step 11 and the paragraph on writes with its screenshot exception), `task-cycle/review/SKILL.md`
  on the review of the return step's commits, `task-cycle/plan/SKILL.md` on the column *From* and on
  naming an entry by its row, `agent-instructions/README.md` on the-way's own return step.

## Walk through the running product

The step alters no behaviour a user sees: it changed no file. The walk of the change stands in
`reports/author-report.md`.

## Reach beyond the dispatch

- `task-cycle/record_template.md`, the item *Return step*: the handoff names it for the form of this
  report.
- Passages found by the search: `foundations/decisions.md` (the decision on the reminder of a review
  of the foundation, a passage of WAY-365), `task-cycle/plan/SKILL.md`, `task-cycle/skill/SKILL.md`,
  `task-cycle/review/SKILL.md`; `project-level/plan_check.py`, the lines that split its tables, for
  the question of an environment fact.

## Working copies

All stood in `.runs/author/` of the task's worktree: the probe, its inputs with the base's copy of
the script, its output and a log of each check. The directory was removed; none remains. Kept beside
this report: `reports/return-probe-pipe.py` and `reports/return-probe-pipe.txt`. No worktree or clone
was made.

**Unread material:** none

**Searches not found or unclear:**

- Whether the return step corrects a departure of the code from an entry the change changes that was
  there before the change: WAY-11 and `task-cycle/skill/return_step.md` give "whatever no longer
  matches", which can be read either way for the cell cut at an escaped pipe.
