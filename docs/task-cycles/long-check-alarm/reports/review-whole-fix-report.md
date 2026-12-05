# Report of the fix of the whole-change review's findings — task cycle `long-check-alarm`

**Status:** done

## Files changed and commits

Range `30811e6d0455da8b9935ca15000e8bbfa06081ea..704a25f8`.

- `704a25f8` Point to an open speed-up task under How to merge, ask once for the whole gate and name a started check among the runs with no result
  - `foundations/decisions.md` +21 -18 (WAY-421: second paragraph, the pair, one sentence added to the rationale and its paragraph rewrapped)
  - `task-cycle/skill/SKILL.md` +5 -5 (step 12, one clause and the rewrap)
  - `task-cycle/skill/long_checks.md` +30 -25
  - `task-cycle/skill/request_template.md` +9 -8

## Findings

1. **Step 12's list of reasons for "no result" — fixed.** The list now reads "no check starts, a check stands in a queue, a check that started has not ended, or the host does not answer". Shown by the diff of the passage. What stays: for such a check *Checks* still says that CI did not answer, since the same sentence and WAY-160 have the description say it of every run with no result; the time the check had run stands beside it, in item 4 and in the evidence of long runs.

2. **No example covered WAY-421's paragraph on groups — fixed.** The complying example now puts the proposal under *Fix or let through* and the line that points to an open task in *How to merge*, asking nothing; the violating example gains "the line that points to an open task stands under *Fix or let through* with a question". Shown by `foundation_check.py`, exit 0.

3. **Item 19 kept the human's section from reading `none` — fixed as recommended.** Kind 19 is gone. The line for an open task stands in *How to merge*, before the reminder of a review where one stands, is no item of *For you to decide* and repeats in the block (`request_template.md`: skeleton, "How to merge", item 4, "What an item carries"; `long_checks.md`: "What the description says"; WAY-421's second paragraph, pair and rationale). Item 18 stays under *Fix or let through*; a check that did not run still carries the proposal or the line in item 4. This replaces choice 1 of the author's report as far as the open task goes. Shown by `gate/run_tests.py task-cycle`, exit 0 (the form check's tests read the template), and a `git grep` for `item 19`, `kind 19`, `18 or 19` outside the records of earlier cycles, which lists nothing.

4. **The count of other gate runs is given for local gate runs alone — held right; no file changed.** The finding asks that the request show the narrowing as a choice of the cycle (item 5 of the template), which is the description's, not a file of the change. Wording the orchestrator may use, in plain words: "For a long check other than the full test run on this computer, the request says that the other test runs going alongside were not counted, because the cycle counts them only for that run. So for a long check an agent ran by itself, you cannot tell from the request whether other runs slowed it. Counting it would have meant changing the script that records the times of the full tests, which starts a new series of those times in the process audit, or writing into those times rows that are no run of the full tests."

5. **One test suite could raise up to three items — fixed.** `long_checks.md` now groups the product's gate as one check: its runs on the orchestrator's system and those of each check of CI that runs the gate's declared command, as the product's CI configuration shows; where more than one of them had a long run, the one item or line gives the longest run of each, the longest first, so each keeps its time and a local run its count of other runs. A check of CI of another command, or one whose command cannot be told, stays a check of its own by its name. So that the grouping does not let a local run that replaces CI count as the end of a check of CI that did not finish, "where no later run … finished" now names that command or that check of CI, and item 4 of such a check of the gate holds the gate's other long runs. Rejected: all checks of CI merged with the gate (a check of another command would hide under it). Cost if wrong: an orchestrator that misreads the CI configuration merges two different checks or asks twice. Checked by reading; no agent was run on the text.

## Meaning of WAY-421 after the fix, for the request

Mark unchanged: `the cycle's` (carries row 1).

- English: where a run of the gate, a started CI check or a check command of the cycle lasts over 15 minutes, slowed ones included, or is stopped after 30, the request shows it to the human with a proposal of a speed-up task that says which check is long and whether it can run in parallel, or with one line pointing to an open task that already speeds it up; the product's testing guidelines get no rule of it. The proposal stands under *Fix or let through*, the line in *How to merge* and asks nothing, and a check already shown as not run carries either in its own item.
- Po polsku: gdy przebieg bramki, sprawdzenie CI, które wystartowało, albo polecenie sprawdzenia w cyklu trwa dłużej niż 15 minut — także spowolnione przez inne przebiegi — albo zostaje przerwane po 30 minutach, prośba o scalenie pokazuje to człowiekowi z propozycją zadania na przyspieszenie, która mówi, które sprawdzenie jest długie i czy da się je zrównoleglić, albo jedną linią wskazuje otwarte zadanie, które je przyspiesza; wytyczne testowania produktu nie dostają o tym reguły. Propozycja stoi w grupie „Fix or let through”, wskazanie otwartego zadania w „How to merge” i o nic nie pyta, a sprawdzenie pokazane już jako niewykonane niesie propozycję albo wskazanie w swojej pozycji.
- The added pair, word for word:
  - complies: a request whose CI run holds a check that ran 22 minutes after it started proposes, under *Fix or let through*, a task that names the check and says whether it can run in parallel; a run of the gate of 19 minutes beside two other runs of it is shown all the same, with the two runs given; a check that waited 25 minutes in a queue and then ran 5 raises nothing; a measurement an agent stopped after 30 minutes stands once, as a check that did not run, with the proposal; where an open task of the backlog already shortens the check, one line in *How to merge* points to it, asks nothing and no task is proposed; where the backlog cannot be read, the request proposes the task and says that the backlog was not checked;
  - violates: a request says nothing of a check of 20 minutes because other runs slowed it; the time a check spent in a queue counts toward its 15 minutes; the request proposes a new task while an open one speeds the check up; the line that points to an open task stands under *Fix or let through* with a question; a stopped command stands both as a check that did not run and as an item of its own; the template of the testing guidelines gets a field for how long a check may last before a merge.

**Search of the foundation (WAY-33)** for the reworded entry: binding sentences searched for `How to merge`, `who merges`, `You accept by merging`, `Fix or let through`, `waits for the human`, `gate command`, `declared command`, `required before a merge`. Read against the entry: WAY-300 (its reminder also stands where the human reads how to merge), WAY-287 (the line waits for no yes and is no longer a kind in a group), WAY-289, WAY-408. No other entry changed.

## Checks

- `python -B elements/common/foundation_check.py` — exit 0, 0 errors (staged, and again on `704a25f8`).
- `python -B instruction-files/check_instructions.py <worktree>` — exit 0, 0 errors, 0 warnings.
- `python -B task-cycle/tracked_private_paths_check.py tracked-file-private-paths` — exit 0, 349 files, 0 listed.
- `git diff --cached --check` — exit 0.
- `python -B gate/run_tests.py task-cycle` — exit 0, 620 tests, 2 skipped.

Not run: the whole gate (the CI run on the request is the final gate); the tests of the other directories, some of which ran before the review (`project-level`, `agent-instructions`, `product-guidelines`, and single files of `elements/common`, `installation` and `gate`) and were not run again after this fix. No check command of mine ran longer than 15 minutes.

## Reaches beyond the dispatch

- None beyond the method and the handoff, save the searches of the foundation and of the repository named here.

## Working copies

`.runs/author/` of the worktree held the scripts of my edits and one test log; removed. No worktree or clone was made. Nothing remains.

## Other places that state what changed

Searched: `item 19`, `kind 19`, `18 or 19`, `18 and 19`, `no second item`, `for all the items`, `One item for each`, `a check stands in a`, `gave no result`, `WAY-421`.
- Changed: `task-cycle/skill/request_template.md` (skeleton of *How to merge*, "How to merge", item 4, "What an item carries", kind 19 removed); `task-cycle/skill/long_checks.md` (heading, grouping, "all the long checks", "What the description says"); WAY-421.
- Left: WAY-160's binding sentence and `agent-instructions/README.md` on a run with no result — as the finding judges for WAY-160, they govern the local run that replaces CI, which holds; the README states no list of reasons and concerns changes with no cycle.

**Defects left uncorrected:** none.

**Unread material:** none. The frozen task and the foundation entries of my first handoff were read at the first stage and not read again; the findings file, this fix's handoff, `task-cycle/change/fix.md`, WAY-419, WAY-12, WAY-16 and WAY-17 were read whole for the fix.

**Searches not found or unclear:** none.
