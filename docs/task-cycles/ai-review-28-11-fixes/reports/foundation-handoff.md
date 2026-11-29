# Handoff — the agent of the plan's Foundation entries

You write the foundation entries of a task cycle of the-way (the plan's *Foundation entries*). The
person who requested this cycle has delegated intermediate choices to the orchestrator; you never
ask a human. Send every question back to the orchestrator in your report (status `blocked` where the
foundation step says so). No answer of the orchestrator is a human's approval.

## Where you work

- Worktree: `the worktree's root` (the-way itself, branch
  `task/ai-review-28-11-fixes`, base `6ed3cb36`, target branch `foundations`). Work from its root;
  read every file from this worktree.
- Your directory for working copies: `.runs/foundation/` of that worktree.
- Your report: `.runs/task-cycles/ai-review-28-11-fixes/reports/foundation-report.md`. The report
  file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it); write it there.
- The files in `.runs/task-cycles/ai-review-28-11-fixes/` other than those named here (`cycle.md`,
  other agents' handoffs, reports and findings) are not yours to read.

## Method and boundary

- Method: `task-cycle/change/SKILL.md` (`make-change`) in the worktree, read whole, and
  `task-cycle/skill/foundation_step.md`, read whole; the `SKILL.md` of an element
  (`elements/decisions/skill/SKILL.md` for a decision) when you write an entry of that element, read
  whole, with what it names (`elements/common/way_of_working.md`, the element's `template.md` and
  `elements/common/rules.md`) when the step that names them comes. Take none of the variant rows of
  `make-change`: your stage is the foundation step of a plan.
- Boundary: the seven entries below, and what writing them makes necessary in the foundation (the
  search of WAY-33, links, a test's citation line that quotes a sentence you change). You write no
  code and no test of a new behaviour; the slices that follow make the code. Commit by path, with
  English commit messages; do not touch `.runs/`.
- Frozen task, which you read whole: `.runs/task-cycles/ai-review-28-11-fixes/task.md`. Its
  *Settlements to record* are your seven rows; the *Questions to settle* give their sources.
- No spec; the plan (below) names the entries and the form of the round of the spec's review; the
  plan never words an entry, the wording is yours (WAY-134).

## Answers of step 4 of the cycle

- Trust boundary: yes (files of `process-audit` named by the part map); no entry you write changes
  those files. Irreversible operation: no. Route: planned slices.
- Class of your model: the strongest available.

## The entries (copied word for word from the plan, *Foundation entries*)

## Foundation entries

| Entry | Kind | From | What depends on it |
|---|---|---|---|
| WAY-148, a sentence added | sentence of a decision | *Settlements to record*, row 1 | Slice 3 |
| a new decision that narrows WAY-364 | new decision | *Settlements to record*, row 2 | Slice 2 |
| WAY-404, a sentence added | sentence of a decision | *Settlements to record*, row 3 | Slice 4 · Slice 5 · Slice 6 |
| WAY-295, a sentence added | sentence of a decision | *Settlements to record*, row 4 | Slice 6 |
| WAY-339, a sentence added | sentence of a decision | *Settlements to record*, row 5 | Slice 7 · Slice 8 |
| WAY-120, a sentence added and `process-audit` in its *Scope* | sentence of a decision | *Settlements to record*, row 6 | Slice 2 |
| WAY-136, a sentence added | sentence of a decision | *Settlements to record*, row 7 | Slice 2 |

One agent writes all seven in the foundation step, before slice 1. The round of the review of the
spec that row 3 places in *Review rounds* has the form the plan's *Choices* settle: a sub-item that
opens with the word `spec` and its findings file, and carries no field of contradiction; the
sentence of row 3 and the code of slices 4 to 6 rest on that one form.

## The plan's *Choices* that your sentences rest on (copied word for word from the plan)

The orchestrator gives you these because the sentence of row 3 and the sentences of rows 4 and 5 rest
on the forms the slices build:

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| Eight slices in the order: the index, the four skill sentences, the check of a handoff, the count's reading of the spec round, the template and the spec texts, the check of the record, the cost by repository, the gate total by repository | the sentences of *To do* 1, 3 and 7 each with the code of their item — they change no code, and a slice of the four passages alone is judged by comparing them with the task | none in the result; a slice's agent reads a passage it could have read with another slice |
| The sentence of *To do* 3 in `task-cycle/review/SKILL.md` ends with the identifier of row 2's decision in parentheses, after the task's words, and the other three passages stand as the task gives them | the sentence with no identifier — the paragraph it joins names a decision after every grading rule, so a reviewer would not find the reason of this one | a finding that the passage departs from the task's words; the fix removes one parenthesis |
| The check of a handoff is `task-cycle/handoff_rows_check.py HANDOFF TASK [--fix]`, of the kind `check`, its `--fix` rewriting only the handoff it is given, which lies in the ignored `.runs/`; with `--fix` it ends with 0 once it has written the lines | a mode of `task-cycle/request_check.py` or of `slice_size.py` — they read other files for other rules; the kind `repository-changer` — the handoff is no file of the repository's tree | a rename of the script and of its mention in `planning.md` |
| The copied section runs from the first line `### Slice ` to the block's marker, the next heading of level 1 to 3 or the end of the file; the block is the marker line `Rows of the task's *Settlements to record* that the section above names:` and one item `- row <n> — <the cell Settlement>` per number, with ` — <identifier>` after the words where the entry stands | a block marked by a heading — a heading of level 1 to 3 would end the section, and the handoff's own headings are the orchestrator's; a line that holds the identifier before the words — the words, which stand always, would not open every line alike | a change of the marker or of the line's form in the script, its test and `planning.md` |
| A row number is every number after the word `row` or `rows` in any case, with the numbers joined to it by `,`, `and`, `or`, `·` and the ranges `<a>-<b>` and `<a>–<b>`, each number counting only where it is a row of the table | only the first number after the word — "rows 2, 3 and 5" would carry one line of three; `Row` with a capital left out — a sentence that opens with it names a row as well | a false alarm on a "row" in another meaning that is followed by a number of a row, which `--fix` answers with one line the agent does not need; a row missed in a joining the script does not read |
| The round of the review of the spec is a sub-item of a third form that opens with the word `spec`, ``spec `reports/spec-findings.md`: …``, with no field of contradiction, a `spec` sub-item that carries one being in no form | the word `findings` with a mark of the kind — WAY-337 tells the forms of a sub-item by their first word, and a `findings` sub-item with no mark of contradiction would read as a round that lacks its mark | the sentence of row 3, the reader, the template and the two spec texts change together; a cycle written in the rejected form gives Q1 `unknown` |
| The spec round counts in *Fix rounds* and in the share of the cost in fix rounds, through `review_rounds`, and Q1 leaves it out | a spec round apart from the fix rounds — the task settles that it enters the share of the cost | the number of fix rounds of a cycle with a spec review is one higher than a reader expects; the audit shows it in *Cost* |
| `task-cycle/record_form_check.py RECORD` takes the record's directory, as `remarks_check.py` does, and checks the item *Review rounds* alone, with `read_rounds` and the reason `read_contradiction` gives for a `findings` sub-item with no mark | the file `cycle.md` as the argument — the orchestrator runs both checks on the same directory, on the original and on the copy; a check of *Discarded attempt* as well — the task rejects it | a change of the argument in the script and in `task-cycle/skill/SKILL.md` |
| `foundations/part_map.md` names `process-audit` in the *Depends on* of `task-cycle`, by the slice that adds the script, since the task's *To do* 5 has the script of `task-cycle` read with the reader of `process-audit/record_items.py` | the reader moved into a module of `task-cycle` that `record_items.py` imports — it moves code of a trust boundary of `process-audit` out of it and changes the part map's trust boundary; the script placed in `process-audit` — against the path the task gives | where the human holds the dependency not allowed, it goes to the human as `elements/part-map/template.md` ("Allowed dependencies") gives, and the reader moves in a task of its own |
| The way out of WAY-295 for a listing of the check of the record reaches the request through `task-cycle/skill/request_template.md` (item 10, *Checks*, the row of the variants) and the record's template, in slice 6 | the skill alone — its step 3 sends the orchestrator to item 10 of the template, which would name only the remarks check | a passage of the request's template that the return step would have corrected |
| The cost of a series of the cost stands apart for each repository with a first column *Repository* in the image, the comparison and the rows per version, the repositories in the order of their keys; a repository's row of a version is set against the same repository's row of the previous version of the series, `unknown` where that version has none | the previous version of the series that holds cycles of the repository — it reads "the previous version of its series" of WAY-417 in a way the log does not settle, and the rows of the directories of the gate times already compare with the version just before | many rows per version give Q3 `unknown`, while the image and the comparison before and after a fix give their answers; changing the rule is one function and a sentence of WAY-417 |
| The total time of the gate stands once for each repository as the measure `Total time of the run (<repository>)`, the totals first and then the directories, which keep one row each | a column *Repository* in the tables of the gate times — every directory row would carry a repository that its name already tells | a change of the label in the script, its tests and the text of the audit |

## What the orchestrator adds

- Meaning of each row: the row's text in the task's *Settlements to record*, and its *Source* and
  *Not chosen* in the task's *Questions to settle* (the questions on a row named by its number, on
  grading a part of a sentence with no test and no pair, on the record of the rounds, on the cost of
  two products, on the critique of the audit's recommendations, and *To do* 1 first sentence for row
  7). Read the task whole; the rows' sources are in it.
- The decisions to read whole: the task's *Decisions in play* — WAY-148, WAY-364, WAY-404, WAY-295,
  WAY-339, WAY-120, WAY-136 — and, for the new decision, WAY-263, WAY-12 and WAY-114; for the rest select
  by "Reading the foundation" in `elements/common/way_of_working.md` (the decision index is written
  with `python -B elements/common/decision_index.py --output .runs/foundation/index.md ...`; create
  `.runs/foundation/` first, since the script does not make the directory yet).
- The search of the whole foundation (WAY-33) after each entry. Entries that the orchestrator knows
  bear on the rows and that you check: (a) WAY-287 names the listing of the remarks check held wrong;
  row 4 extends the way out of WAY-295 to the listing of `task-cycle/record_form_check.py`; where the
  list of WAY-287 or another entry names only the remarks check, correct it in the same change;
  (b) WAY-417 reads "the previous version" of a series; row 5 splits the cost and the total gate time
  by repository and the plan's Choices compare a repository's row with the same repository's row of
  the previous version, which makes no change to WAY-417; (c) a test that quotes a sentence of a
  decision you change carries a line `decision:` that gives the start of that sentence: where your
  change moves or rewrites that sentence, correct the line in the test file in this change, and run
  `python -B elements/common/foundation_check.py --skip-test-citations` until it reports no error
  (the switch only because a later slice writes the tests of the sentences you add; the slices run
  the check without it).
- The new decision of row 2: written by `elements/decisions/skill/SKILL.md`; a pair of examples is
  optional and kept only for a part that no test and no invariant holds, and only where the template
  and the skill allow it without the human; where you add one, keep it word for word in the report, so
  that the request quotes it under the entry. Give its identifier in the report: the slices name it.
  Its *Scope* names the parts the entry bears on; `Rejected` gives the ways the task's *Not chosen*
  keeps for the row, as the skill's rule says.
- Row 6 changes WAY-120's *Scope* by adding `process-audit`: *Scope* names parts by identifier alone
  (`process-audit` is a part of the part map).
- Where a row would need another meaning than the row gives, return `blocked` with the question.

## Return

Return under the cycle's file-transfer contract: your status, your commits, a one-line check result
naming what failed or did not run (`python -B elements/common/foundation_check.py
--skip-test-citations` with its exit code), and the report's path. The report holds, as the
foundation step gives: for each entry, one sentence of its meaning in English and one in the task
document's language (Polish), its mark `row <n>` or `the cycle's`, the identifier it now has, the
added pair word for word where you add one, **Unread material** (each file, entry or passage this
handoff names that you did not read whole, or `none`), **Searches not found or unclear** (`none`
where nothing), the commands you ran with their exit codes, and the line on working copies. A check
you ran carries its command and exit code.

## Working copies

An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own
directly under the ignored `.runs/` of the task's worktree, the directory its handoff names; never
in the system's temporary directory, in the scratch directory of a session or in the main checkout
of the repository. In a product, a worktree or checkout made to run checks gets its `.the-way`
populated, and the dependencies those checks need installed as the product's own rules give,
before they run; otherwise they fail for that reason. The screenshot that a screenshot tool, such as the Playwright server, saves by
itself under its session's directory is moved into the agent's directory and the original removed,
except a screenshot that is shown to the human: that one goes where `task-cycle/change/ui_check.md`
says, to the place the product's foundation settles for screenshots, and into the agent's directory
only where no such place is settled. The files that a product's own tools and tests make by
themselves are no working copy of the agent and stay outside this rule. Before the agent returns,
each time it returns, it removes its copy — a worktree with `git worktree remove --force`, then
`git worktree prune` — keeps in `reports/` beside its report what the report needs, the input and
command of a probe that shows a finding among them, and states in
the report where each copy stood and that it was removed. Where a removal fails, the agent finishes
all the same and names in the report the remainder, with its full path and the reason it stayed. It
removes a copy, as any directory, by its path written out in full in the command, never through a
shell variable: an empty variable turns the removal on the directory the shell stands in.
