# Report — author of the change (task ai-review-05-12-fixes)

## Status

done with concerns

## Commits and files

Base `196ddca2`.

- `338f6ba9` — the foundation step and the three sentences of the skills (rows 1, 2 and 4, point 3).
- `41a80339` — the script, its tests, the call in `planning.md`, the rows of the guidelines, and a
  rewrap of the paragraph of `return_step.md`.

| File | Added | Removed |
|---|---|---|
| `foundations/decisions.md` | 25 | 10 |
| `guidelines/coding-check.md` | 2 | 0 |
| `task-cycle/change/ui_check.md` | 9 | 8 |
| `task-cycle/handoff_rows_check.py` | 127 | 43 |
| `task-cycle/skill/planning.md` | 17 | 8 |
| `task-cycle/skill/return_step.md` | 12 | 8 |
| `task-cycle/test_handoff_rows_check.py` | 228 | 12 |

No rule of size asked for a move first: the script is 342 lines in the working tree and no function
stands near its threshold (the test of the invariant ran in `agent-instructions`).

## Foundation entries and settlements

| Row | Place written |
|---|---|
| 1 | `task-cycle/skill/planning.md`, "A slice's handoff" |
| 2 | `task-cycle/change/ui_check.md`, second point |
| 3 | `task-cycle/handoff_rows_check.py` (description and code) and its tests |
| 4 | WAY-148 in `foundations/decisions.md` |
| 5 | `guidelines/coding-check.md`, "Files of this kind" |
| 6 | `task-cycle/handoff_rows_check.py` (description and code) and its tests |
| point 3 of *To do* | `task-cycle/skill/return_step.md`, first paragraph |

Entry WAY-148, marked `row 4`:

- English: the block under a slice's section also holds the rows of the task's settlements that the
  cell *From* of a row of the plan's *Foundation entries* gives where the section names that row,
  and a number after the name of a table of the plan is by itself no row of those settlements.
- Polish: blok pod skopiowaną sekcją kawałka niesie też wiersze ustaleń, które podaje komórka
  *From* wiersza tabeli *Foundation entries* planu, gdy sekcja do tego wiersza odsyła, a liczba po
  nazwie tabeli planu sama nie jest numerem wiersza ustaleń.

Besides the new sentence the entry has its clause `tests:` reworded to match, two sentences of
*Rationale* and two ways in *Rejected* (see choices). No pair of examples was added. No other entry
was written: no new invariant, glossary term, environment fact or change of the part map.

Search of the foundation (WAY-33): the entries naming WAY-148 (the decision on the reading of the
foundation, WAY-160, WAY-164, WAY-229, WAY-260, WAY-373, WAY-420, one passage of a rationale on the
agent types), the passages naming *Settlements to record* or *Foundation entries*, and the word
`handoff` in the glossary, the invariants and the environment facts. No other entry needed a change.

## Checks run

| Command | Exit | Note |
|---|---|---|
| `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"` (tests written first; the script took PLAN and did not read it) | 1 | 45 tests, 18 failures, each an assertion of a new test; no error |
| the same, after the code | 0 | 45 tests |
| the same, after the last edit of the pattern and one added test | 0 | 46 tests |
| the same with `-k row_zero`, on the script mutated to `if number <= len(sources):` | 1 | the test of row 0, written after the code, seen failing; the mutation was then undone |
| `python -B -m unittest discover -s task-cycle -p "test_tracked*.py"` (invariant `tracked-file-private-paths` among them), first run | 1 | 22 tests, 1 failure: `task-cycle/handoff_rows_check.py:82: absolute path`, the inline flag of my pattern followed by a word boundary read as a drive path |
| the same, after the pattern was rewritten | 0 | 22 tests |
| `ruff check --ignore-noqa` on `handoff_rows_check.py`, its test and `record_form_check.py` (Ruff 0.17.1 from the main checkout's `.runs/quality-venv`, where the linter's test takes it) | 0 | |
| `ruff format --check` on the same three files | 0 | after one earlier `ruff format` run that reformatted the script |
| `python -B elements/common/foundation_check.py --skip-test-citations`, after the entry | 0 | 0 errors. A first call did not start: its output redirect named a directory not yet made |
| `python -B elements/common/foundation_check.py`, after the tests, and again after the last edit | 0 | 0 errors |
| `python -B gate/run_tests.py agent-instructions`, `... product-guidelines`, `... elements/part-map`, before and after the last edit | 0 | each run |

Not run: the whole gate (the orchestrator's or CI's, WAY-160); the other test files of `task-cycle`
and the directories `project-level`, `elements/common`, `process-audit`, `instruction-files`,
`installation`, `relation-model` and `gate`, whose code the change does not touch. No check ran
longer than 15 minutes.

Changed existing tests, cause on the side of the requirement (point 4 of *To do*, the third argument
PLAN): every run in the test file now passes a plan; the test of a wrong call gains the call with the
handoff and the task alone, and its two cases with flags take the plan; the module's description
names the plan. No expected value of an existing test changed.

No test of this change checks what an agent does with the new sentences of the skills (not tested on
purpose, WAY-401).

## Own-work check (WAY-164)

- **Requirement most likely unmet:** point 4 of *To do* on the text real handoffs hold, not on my
  fixtures: a number after the name of another table of the plan is no settlement row, and a
  reference through *Foundation entries* gives the rows its cell *From* names.
- **Check:** a probe ran the base's script and the new one over every copied section of every handoff
  of the three product cycles the task cites, with their frozen tasks and plans. Kept as
  `reports/author-probe-measure.py` with its output `reports/author-probe-measure.txt`; command:
  `python -B <report dir>/reports/author-probe-measure.py <checkout of loop2> <file holding
  "git show 196ddca2:task-cycle/handoff_rows_check.py"> <existing output directory>`, exit 0, the
  output reproduced byte for byte.
- **Showed:** rows counted from numbers with no table name before them: 3, 19 and 18 (the task's
  *Context*: 28 of 31 from other tables; 34 to 19; 43 to 18), so each agrees. With the rows given
  through *Foundation entries*, the lines named in all sections are, old to new: 31 to 24, 34 to 19,
  43 to 107. Every cell *From* of the three plans gave the rows its text names; no section referred
  to a row a plan lacks. The references still wrong are the rarer forms with no table name that the
  task puts out of scope ("the new decision of row 1", "the entries of rows 6 and 7 as the
  foundation step wrote them"). I fixed nothing from this check.

## Walk through the running product

**Judgment.** The change alters behaviour a user sees in a terminal: the script of the handoff rows
takes a third argument, names other rows, prints a warning and ends with exit code 2 on a plan
without a field. The changes of the skills' texts and of the guidelines alter no behaviour of a
running product.

**The walk is not performed.** The foundation of the-way settles no way to the-way as a running
product, so by `walkthrough.md` section 1 sections 2 to 4 are made, section 5 is not run and every
case is unchecked with that reason. The runs of the own-work check and of the tests are no walk.

**What the change alters, in the user's words.** The orchestrator who sends a slice's handoff gives
the script the plan too; it no longer gets lines of settlements for numbers of *Choices* or
*Coverage*, gets for a reference to a row of *Foundation entries* the settlements that row's *From*
names, and sees a warning for a reference to a row the plan lacks. Shared code: the reading of the
task's table now goes through the same function as the reading of the plan's.

**Scope.** The tests cover the requirements of points 4 and 5 on written inputs; a walk would take
the use on a real cycle record at a real dispatch.

**What I did not check.** Every case below, for the reason above; also any system other than Windows,
and what an orchestrator or an executor does with the new sentences.

| Case | By what | Verdict |
|---|---|---|
| the call with HANDOFF TASK PLAN on a real record lists only settlements the section names itself or through *Foundation entries* (point 4) | a command in a terminal | unchecked: no way to the running product settled |
| `--fix` on such a handoff writes those lines once, and a second run ends with 0 (WAY-148) | a command in a terminal | unchecked: same reason |
| a reference to a row the plan lacks prints the warning with plan and number and leaves the exit code (point 4, question 6) | a command in a terminal | unchecked: same reason |
| a plan without the heading, the table or the column *From* ends with 2 and names file and field (question 7) | a command in a terminal | unchecked: same reason |
| side observation | whatever shows on the way | unchecked: nothing walked |

Fell wrong, corrected: none, nothing was walked. Requirements left to a later slice: none. No screen
is changed, so no screenshot.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| Row 1: the accepted wording adapted to "its executor walks through that change, or through the part of it that its *Goal* leaves to no later slice", split in two sentences with a reason clause | the accepted wording as it stands, which leaves out the slice that leaves only part of its walk (the task's *Context*) | a sentence to reword |
| Row 2: the accepted wording word for word | a reason clause added | none seen |
| Point 3: the accepted sentence carries "as what holds today" and names what stays (records, *Rationale* and *Rejected*, quotations, the pinned the-way), as *Context* asks that an agent reading only this file see it | the accepted wording alone; a sentence that overrides a handoff's ban on changing code or tests, which neither the task asks nor its answer to question 2 favours | the sentence is longer; an agent may still rank a handoff's ban over it |
| WAY-148: two ways in *Rejected* taken from the ways not chosen of question 3, which point 4, the source of row 4, cites; two sentences of *Rationale* | *Rejected* left as it was, row 4's own *Source* naming no question | two ways to strike |
| The names `Foundation entries`, `Coverage` and `Choices` are read with these capitals, with `*` of italics or bold after them | any case: "of the two choices, row 5" would then drop a settlement silently, the worse error by the measure of question 4 | a name written in small letters or in `_` italics gives an unrelated line, which the executor sees |
| The warning goes to stdout, above anything else printed, on every run that reads the three files, `--fix` included, one line for each missing number, row 0 among them | stderr, where errors of exit code 2 go; question 6's answer names the channel the orchestrator already reads the result in | a warning line copied along with the missing lines pasted by hand |
| Escaped pipes are taken out of the plan before its cells are split | the shared splitting of cells changed, which changes the reading of the task's table beyond this task | none seen |
| A line of dashes right under the plan table's header is skipped; row <n> is the <n>-th line after it. A line with fewer cells than the column *From* still counts as a row and names none | an error for such a line: it lacks a cell, no field in the sense of WAY-344 | a broken row of a plan passes without a word |
| One function, `table_under`, reads the table under a heading for the task and for the plan | a second copy for the plan | none seen; the task's fields are checked as before, by the same tests |
| Row 5: both scripts `copy`. Checked against the linter, the formatter, the thresholds of size, the description of run and exit codes with `sys.exit(main())`, and WAY-344 (`record_form_check.py` lists a missing item *Review rounds* with exit code 1, as a check of form, and ends with 2 without `cycle.md`); no break found | `do not copy` for either | one cell to change |

## Concerns

- The lines of settlements grow in one of the three cycles measured, from 43 to 107, because one row
  of that plan's *Foundation entries* names six settlements and many slices refer to it. This is what
  point 4 of *To do* asks; a slice that reads one broad entry now gets all of its settlements.
- A defect outside the task's scope, not corrected: `cells` in `task-cycle/handoff_rows_check.py`
  splits a table line at an escaped pipe too, so a cell *Settlement* holding one is cut there
  (`cells` of a row `| 1 | a \| b | x |` gives the text `a \`), and the block line then carries cut
  words and still passes the check.

## Other places that state what changed

Searched the whole tree, records of earlier cycles aside, for: the call and the name of the script
(`HANDOFF TASK`, `handoff_rows`); statements of how a row number is read and of the block
(`row's words`, `words of the row`, `words of that row`, `by its number`, `after the word `row``,
`number after `row``, `` `row` or `rows` ``); lists of the files of the kind `check` in the guidelines,
`AGENTS.md`, `README.md` and `agent-instructions/`; statements of what the return step corrects
(`return step.*correct`, `return step.*changes`, `corrects in the same change`); `push` in the skills
of the cycle, of the change and of the review; `walk` in the files of planning and of a slice; tests
that name the changed texts.

- Changed: the call and the paragraph on named rows in `task-cycle/skill/planning.md`; the clause
  `tests:` of WAY-148; the descriptions at the head of the script and of its test file.
- Found and left, still true: `task-cycle/record_template.md` (line 253, "The return step corrects in
  the same change whatever no longer matches"), `README.md` (line 25), `task-cycle/skill/SKILL.md`
  (step 11, and the paragraph on writes with its screenshot exception), `task-cycle/review/SKILL.md`
  (line 23), WAY-11 (unchanged by the task).

## Reach beyond the dispatch

- `elements/decisions/skill/` (`SKILL.md`, `read.md`, `decide_entry.md`),
  `elements/common/way_of_working.md`, `elements/common/rules.md`, `elements/decisions/template.md`:
  the reading the element's skill selects for editing WAY-148. `elements/decisions/examples.md`,
  which the way of working names, and `product-guidelines/template.md` for the rows of the guidelines
  I did not read.
- `foundations/decisions.md`, the decision on the reading of the foundation and a passage of a
  rationale naming WAY-148: the search of the foundation. Passages of WAY-294, WAY-295 and
  WAY-409: the search on the two scripts and on the return step. WAY-17, WAY-54, WAY-55, WAY-63,
  WAY-71, WAY-261, WAY-313 to WAY-315, WAY-381 and WAY-387 to WAY-391 came with ranges read.
- `task-cycle/plan/SKILL.md`: the form of the plan's tables, which the task cites.
- `task-cycle/change/walkthrough.md`: the method names it for this change.
- `task-cycle/record_form_check.py`: to judge its status for row 5.
- Passages of `task-cycle/skill/SKILL.md`, `task-cycle/record_template.md`,
  `task-cycle/skill/request_template.md`, `README.md`: the search for other places.
- `README.md` "Running the tests" and `agent-instructions/test_linter_invariant.py`: where Ruff
  stands.
- `task-cycle/remarks_check.py`, its head: the form of this report's sections.
- Author reports of earlier cycles in the history of the-way (`git show` of their commits), none of
  this cycle's record: how a walk of a command of the-way was reported.
- The repository loop2 at the three commits the task cites, by `git show`: the plans' *Foundation
  entries*, the frozen tasks and every handoff with a copied section, for the forms of references and
  the probe.

## Working copies

All stood in `.runs/author/` of the task's worktree: helper scripts that edited the script and its
tests, the probe, the base's copy of the script, a copy of the script kept over the mutation run, and
logs of the runs. The directory was removed; none remains. Kept beside this report:
`reports/author-probe-measure.py` and `reports/author-probe-measure.txt`. The probe's rerun used a
directory under `.runs/author/`, removed with it. No worktree or clone was made, and nothing was
written in loop2 or the main checkout.

**Unread material:** none

**Searches not found or unclear:**

- A decision of the-way that settles the way to the-way as a running product, for the walk of a
  changed command: none found in `foundations/decisions.md` nor a skill citing one, so the walk of a
  change to a script of the-way is reported as not performed.
