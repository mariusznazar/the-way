# Plan — the way: poprawki z przeglądu warstwy AI 28.11 — cytaty zasad w testach, numery wierszy w zleceniach kawałków, ocena utraconego strażnika zasady, katalog wyjścia listy decyzji, zapis rund przeglądu w zapisie cyklu, koszt w audycie osobno dla produktów i krytyka rekomendacji audytu

- Task: `.runs/task-cycles/ai-review-28-11-fixes/task.md`
- Spec: none
- Base: `6ed3cb36`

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

## Slices

### Slice 1 — the index of decisions creates its output directory

- **Goal:** `elements/common/decision_index.py` creates the missing directories of the file that
  `--output` names before it opens that file for writing, as `task-cycle/gate_times.py` does at its
  `mkdir(parents=True, exist_ok=True)` of the output's parent; `args.output` is a string
  (`metavar="PATH"`), so its parent is taken through `Path`. A directory that cannot be made, like a
  file that cannot be written, still ends the run with exit code 2 and the line
  `Error: <PATH> cannot be written: <reason>` that `main` writes today. The docstring at the head of
  the script says that the script creates the missing directories of PATH. A new test in
  `elements/common/test_decision_index.py`, a files test in the shape of the file's other tests:
  `--output` naming a file in a directory that does not exist writes the file and ends with exit
  code 0, the expected exit code named in a comment from the docstring's description of the exit
  codes; it is seen failing on the base (exit code 2 there). No other behaviour changes, and no
  test that exists changes.
- **Change:** `elements/common/decision_index.py` · `elements/common/test_decision_index.py`
- **Read:** `.runs/task-cycles/ai-review-28-11-fixes/task.md:62-64` To do, item 4 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:112-116` Questions to settle, the question on
  decision_index.py · `.runs/task-cycles/ai-review-28-11-fixes/task.md:169-172` Context, the
  lines on case 4 · `task-cycle/gate_times.py:126-139` · `foundations/decisions.md:1741-1869`
  WAY-150 · `foundations/decisions.md:3043-3142` WAY-344 · `foundations/decisions.md:11378-11425`
  WAY-385 · `foundations/decisions.md:11611-11637` WAY-394 · `foundations/invariants.md:451-480`
  ruff-blocking-rules, formatter-layout, function-and-file-size · `foundations/part_map.md:65-82`
  elements-common · `guidelines/coding.md` · `guidelines/testing.md`
- **Model:** cheaper
- **Risk:** none
- **Checks:** the new test first fails on the base and then passes:
  `python -B -m unittest discover -s elements/common -p "test_decision_index.py"`;
  `python -B gate/run_tests.py elements/common`; `python -B gate/run_tests.py agent-instructions`;
  `python -B elements/common/foundation_check.py`
- **Depends on:** Foundation entries

### Slice 2 — the sentences the task gives for four skill files

- **Goal:** the four passages the task gives word for word stand in the places it names, each as the
  task writes it, and no other text of the four files changes:
  - `task-cycle/change/SKILL.md`, section 2, in the bullet on the line `decision:`: the passage of
    the task's *To do* 1, first bullet, right after the sentence that ends "…holds nothing of it."
    (about line 81), as the end of that bullet;
  - `task-cycle/plan/SKILL.md`, section 3, in the bullet on *Checks*: the passage of *To do* 1,
    second bullet, right before the sentence that begins "A slice that writes an invariant whose
    *Method* reads `test`…" (about line 183);
  - `task-cycle/review/SKILL.md`: the passage of *To do* 3, first bullet, right after the line that
    ends "(WAY-364)." (about line 160), before the blank line that follows it, so that it stands
    with the other grading rules of that run of lines, followed by the identifier of the decision
    that the foundation step wrote for *Settlements to record* row 2, in parentheses, as each
    grading rule there ends with its decision;
  - `process-audit/SKILL.md`, step 3: the passage of *To do* 7, right after the sentence that ends
    "…as "How a skill asks" gives it (WAY-113)." (about line 169).

  No frontmatter `description:` or `name:` changes, so the entry points of the skills stay as they
  are and no generator is run.
- **Change:** `task-cycle/change/SKILL.md` · `task-cycle/plan/SKILL.md` ·
  `task-cycle/review/SKILL.md` · `process-audit/SKILL.md`
- **Read:** `.runs/task-cycles/ai-review-28-11-fixes/task.md:32-45` To do, item 1 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:54-61` To do, item 3 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:79-82` To do, item 7 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:86-91` Questions to settle, the question on the
  foundation check · `.runs/task-cycles/ai-review-28-11-fixes/task.md:106-111` Questions to settle,
  the question on grading a part of a sentence with no test and no pair ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:132-137` Questions to settle, the question on the
  critique of the audit's recommendations · `.runs/task-cycles/ai-review-28-11-fixes/task.md:219-231`
  Settlements to record · `task-cycle/change/slice.md` · `elements/common/critique/SKILL.md` ·
  `elements/decisions/template.md:270-295` · `foundations/decisions.md:766-837` WAY-12 ·
  `foundations/decisions.md:2151-2187` WAY-321 · `foundations/decisions.md:6373-6514` WAY-136 ·
  `foundations/decisions.md:7679-7705` WAY-263 · `foundations/decisions.md:7794-7835` WAY-364 ·
  `foundations/decisions.md:1713-1740` WAY-120 · *Settlements to record* row 2, the decision the
  foundation step wrote for it
- **Model:** cheaper
- **Risk:** none
- **Checks:** each passage present, searched over the files git tracks with any whitespace between
  its words:
  `rg -U 'After\s+you\s+write\s+or\s+change\s+such\s+a\s+line,\s+or\s+a\s+sentence\s+of\s+a\s+decision\s+that\s+a\s+test\s+quotes,\s+run\s+the\s+foundation\s+check' $(git ls-files task-cycle/change/SKILL.md)`;
  `rg -U 'A\s+slice\s+that\s+writes\s+or\s+changes\s+a\s+test\s+carrying\s+a\s+line\s+\Wdecision:\W,\s+or\s+a\s+sentence\s+of\s+a\s+decision\s+a\s+test\s+quotes,\s+names\s+the\s+foundation\s+check' $(git ls-files task-cycle/plan/SKILL.md)`;
  `rg -U 'A\s+finding\s+that\s+a\s+change\s+leaves\s+a\s+part\s+of\s+a\s+binding\s+sentence\s+with\s+neither\s+a\s+test\s+nor\s+a\s+pair\s+of\s+examples' $(git ls-files task-cycle/review/SKILL.md)`;
  `rg -U 'send\s+them\s+all\s+to\s+one\s+fresh\s+critic\s+in\s+the\s+background' $(git ls-files process-audit/SKILL.md)`;
  `git diff --stat <the slice's base> -- task-cycle process-audit` names only the four files;
  `python -B gate/run_tests.py product-guidelines`; `python -B elements/common/foundation_check.py`
- **Depends on:** Foundation entries

### Slice 3 — the check of the rows a slice's handoff names, and its run before dispatch

- **Goal:** a new script `task-cycle/handoff_rows_check.py`, run as
  `python -B task-cycle/handoff_rows_check.py HANDOFF TASK [--fix]`, of the kind `check`, with its
  test `task-cycle/test_handoff_rows_check.py`, and the orchestrator's run of it in
  `task-cycle/skill/planning.md`. The script, in the form the plan's *Choices* settle for it:
  - HANDOFF is the handoff of a slice's executor or of a slice's reviewer; its copied section is the
    lines from the first line that opens with `### Slice ` (the heading of a slice of the plan, as
    `task-cycle/slice_size.py` reads it) to the line before the first of these: the block's marker
    line, the next heading of level 1 to 3, the end of the file;
  - TASK is the frozen task; the rows are those of the Markdown table under its heading
    `## Settlements to record`, each by the number of its cell `#` and the text of its cell
    *Settlement*, the columns found by their names;
  - a row number is every number in the copied section that stands after the word `row` or `rows`,
    in any case of its letters, as a whole word: the first number after the word and each further
    number joined to it by `,`, `and`, `or`, `·` or a range written `<first>-<last>` or
    `<first>–<last>` with no space, a range giving each number from its first to its last; a number
    counts only where the table holds a row with that number;
  - the block stands right under the copied section: the marker line
    `Rows of the task's *Settlements to record* that the section above names:` and under it one
    list item for each number, `- row <n> — <the text of that row's cell Settlement>`, with the
    identifier of the entry the foundation step wrote for the row after it, ` — <identifier>`, where
    the entry stands; a line counts for row `<n>` where its text after `- row <n> — ` begins with
    the cell's words, every run of whitespace taken as one space, and what follows them is not
    checked;
  - exit code 0 where every number has its line; 1 where one or more lack it, printing on stdout
    the marker line, where the handoff lacks it, and each missing line, ready to paste; 2 with
    `Error: <message>` on stderr for a call that is wrong, a file that cannot be read as UTF-8, a
    handoff with no copied section, and a task without the heading, the table or one of the two
    columns, the message naming the file and the field that is missing (WAY-344); with `--fix` it
    writes the marker line where the handoff lacks it and the missing lines at the end of the block,
    in the order of their numbers, changes nothing else of the file, and ends with exit code 0;
    without `--fix` it writes nothing. Its output is UTF-8, since a row's words can hold any
    letters.

  The script never checks an identifier: neither that one stands nor that it exists. Its docstring
  gives the run, the form above and each exit code, as `guidelines/coding.md` ("How a script starts
  and ends") gives. The test, a files test in the shape of the exemplar's tests, starts from the
  failing cases, written out by hand: a section that names `row 2` with no block, a block whose
  line for a number lacks the row's words, `Rows 2–4`, `rows 1, 3 and 5`, a number that is no row
  of the table, a number after `row` outside the copied section (no row), a line with an identifier
  after the words, `--fix` on a handoff with no block and on one with part of it, and a run that
  writes nothing without `--fix`; and one test for each missing field of the two readings. In
  `task-cycle/skill/planning.md`, section "A slice's handoff", right after the sentence "Give the
  current ranges beside the copied section; where they differ from the plan's, the current ones
  hold." (about line 37): the orchestrator runs this script on every handoff of a slice's executor
  and of a slice's reviewer before it dispatches it, with `--fix` where lines are missing, and adds
  to a line of the block, after the row's words, the identifier of the entry where the entry for
  the row stands; the sentence of the task's *To do* 2, third bullet, is the wording to start from,
  changed so that the row's words stand always and the identifier beside them where the entry
  stands, as that bullet says.
- **Change:** `task-cycle/handoff_rows_check.py` · `task-cycle/test_handoff_rows_check.py` ·
  `task-cycle/skill/planning.md`
- **Read:** `.runs/task-cycles/ai-review-28-11-fixes/task.md:46-53` To do, item 2 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:92-105` Questions to settle, the questions on a
  row named by its number and on what the script recognises ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:153-160` Context, the lines on case 2 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:190-193` Questions carried to cycle ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:219-231` Settlements to record ·
  `.runs/task-cycles/ai-review-28-11-fixes/plan.md:507-522` Choices, the rows of the check of a
  handoff · `task-cycle/tracked_private_paths_check.py` · `task-cycle/slice_size.py:1-120` ·
  `task-cycle/plan/SKILL.md:114-160` · `foundations/decisions.md:6515-6611` WAY-148 · *Settlements
  to record* row 1, the sentence the foundation step wrote into WAY-148 ·
  `foundations/decisions.md:3043-3142` WAY-344 · `foundations/decisions.md:11378-11425` WAY-385 ·
  `foundations/decisions.md:11426-11446` WAY-386 · `foundations/decisions.md:11611-11637` WAY-394
  · `foundations/invariants.md:86-95` tracked-file-private-paths ·
  `foundations/invariants.md:126-135` script-imports · `foundations/invariants.md:451-480`
  ruff-blocking-rules, formatter-layout, function-and-file-size · `foundations/part_map.md:105-117`
  task-cycle · `guidelines/coding.md` · `guidelines/coding-check.md` · `guidelines/testing.md`
- **Model:** cheaper
- **Risk:** none
- **Checks:** the new tests first fail on the base and then pass:
  `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"`; a run on a copy
  of your own handoff, made in your directory for working copies, against the frozen task, without
  and then with `--fix`:
  `python -B task-cycle/handoff_rows_check.py .runs/<your directory>/handoff-copy.md .runs/task-cycles/ai-review-28-11-fixes/task.md`;
  `python -B gate/run_tests.py task-cycle`; `python -B gate/run_tests.py agent-instructions`;
  `python -B gate/run_tests.py product-guidelines`; `python -B elements/common/foundation_check.py`
- **Depends on:** Foundation entries

### Slice 4 — the count reads the round of the review of the spec

- **Goal:** `process-audit/record_items.py` reads a third form of a sub-item of the record's item
  *Review rounds*, the round of the review of the spec, as the plan's *Choices* settle it: a
  sub-item that opens with the word `spec` and `reports/<file>.md` between backticks, followed by
  the end of the text or a colon, and no field of contradiction. It is a `Round` of a kind of its
  own with no mark. Its findings file is a findings file of a fix round: `review_rounds` gives it
  with those of the sub-items `findings`, so that *Fix rounds* counts it and the share of the cost
  in fix rounds ties the turns that name it, through `process-audit/record_reading.py`, which takes
  that list as it is and does not change; a findings file named twice, in either form, keeps the
  item from being read. `read_contradiction`, the answer Q1, leaves the rounds of the spec out: its
  `yes`, `no` and `unknown` come from the sub-items of the code reviews (`findings` and `review`)
  and the item *Discarded attempt* alone, so a spec round never makes Q1 `unknown`. A sub-item that
  opens with `spec` and carries `, contradiction` after its path is in no form. The reading stays
  one pass with every repetition bounded, as the file's other patterns are, since its lines are
  untrusted input (WAY-48). The docstrings of `process-audit/record_items.py` and
  `process-audit/audit_count.py` (the list of *Fix rounds* and the description of Q1), and
  `process-audit/SKILL.md` step 3 (point 1, on the share of the cost in fix rounds, and point 4, on
  the reading of Q1) say so. The tests in `process-audit/test_record_items.py` start from the
  failing ones: a spec round's file stands among the files of the fix rounds; a record whose only
  sub-item without a mark is a spec round answers Q1 `no` where its other items give no; a round of
  a code review marked `yes` beside a spec round answers `yes`; a spec sub-item with a field of
  contradiction leaves the item unread; a spec findings file named again by a sub-item `findings`
  leaves it unread. A test that holds the sentence the foundation step added to WAY-404 carries a
  line `decision:` that quotes it.
- **Change:** `process-audit/record_items.py` · `process-audit/test_record_items.py` ·
  `process-audit/audit_count.py` · `process-audit/SKILL.md`
- **Read:** `.runs/task-cycles/ai-review-28-11-fixes/task.md:65-74` To do, item 5 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:117-125` Questions to settle, the question on
  the record of the rounds · `.runs/task-cycles/ai-review-28-11-fixes/task.md:173-179` Context, the
  lines on case 5 · `.runs/task-cycles/ai-review-28-11-fixes/task.md:219-231` Settlements to record
  · `.runs/task-cycles/ai-review-28-11-fixes/plan.md:507-522` Choices, the rows of the round of the
  spec · `process-audit/record_reading.py:594-610` · `process-audit/record_reading.py:655-749` ·
  `task-cycle/record_template.md:63-83` · `foundations/decisions.md:766-837` WAY-12 ·
  `foundations/decisions.md:8772-8834` WAY-337 · `foundations/decisions.md:9026-9077` WAY-404 ·
  *Settlements to record* row 3, the sentence the foundation step wrote into WAY-404 ·
  `foundations/decisions.md:9078-9131` WAY-405 · `foundations/decisions.md:9132-9224` WAY-416 ·
  `foundations/decisions.md:9225-9269` WAY-417 · `foundations/decisions.md:2681-2714` WAY-48 ·
  `foundations/decisions.md:3043-3142` WAY-344 · `foundations/decisions.md:11378-11425` WAY-385 ·
  `foundations/decisions.md:11534-11552` WAY-391 · `foundations/decisions.md:11611-11637` WAY-394
  · `foundations/invariants.md:561-570` audit-count-refuses-record-links ·
  `foundations/invariants.md:451-480` ruff-blocking-rules, formatter-layout, function-and-file-size
  · `foundations/part_map.md:129-144` process-audit · `guidelines/coding.md` ·
  `guidelines/coding-measuring-report.md` · `guidelines/coding-shared-module.md` ·
  `guidelines/testing.md`
- **Model:** cheaper
- **Risk:** trust boundary — `process-audit/record_items.py` · `process-audit/audit_count.py`
- **Checks:** the new tests first fail on the base and then pass:
  `python -B -m unittest discover -s process-audit -p "test_record_items.py"`;
  `python -B gate/run_tests.py process-audit`; `python -B gate/run_tests.py agent-instructions`;
  `python -B elements/common/foundation_check.py`
- **Depends on:** Slice 2 · *Settlements to record* row 3

### Slice 5 — the record's rounds in the template and the findings file of the spec's review

- **Goal:** `task-cycle/record_template.md`, item *Review rounds* (about lines 63-83), says plainly
  the four points of the task's *To do* 5, first bullet: the round of the fix of a red gate or a red
  CI in the first form, its errors written into a findings file `reports/<…>-findings.md` that the
  agent of the fix and the reviewer of the fix are given; the correction after the human's remarks
  in the first form with the file of the human's remarks,
  ``findings `reports/correction-<n>-remarks.md`, contradiction <yes | no>: …``; the round of the
  review of the spec as a sub-item of its own form, the third, as the plan's *Choices* settle it
  and slice 4 reads it: opening with the word `spec` and `reports/spec-findings.md` between
  backticks, with no field of contradiction, counted among the fix rounds and left out of Q1; and
  that one sub-item names one findings file, that nothing but `none` stands after the colon of the
  item, and that `none` has no sub-items. `task-cycle/skill/spec_review.md`: on `FAIL` the
  orchestrator writes the findings of the spec's review, in the reviewer's words, into
  `reports/spec-findings.md`, names that path in the message that dispatches or resumes the
  designer who revises the spec and in the message of the reviewer of the revision, besides their
  handoffs, and records the round in *Review rounds* in its form, so that WAY-337 ties the round to
  its turns as it stands. `task-cycle/spec/SKILL.md`, section 1: the dispatch of the designer who
  revises and of the reviewer of the revision names the findings file `reports/spec-findings.md`
  beside `spec-reviewed.md`. The form written in the three files is the one
  `process-audit/record_items.py` reads after slice 4, word for word in its first words.
- **Change:** `task-cycle/record_template.md` · `task-cycle/skill/spec_review.md` ·
  `task-cycle/spec/SKILL.md`
- **Read:** `.runs/task-cycles/ai-review-28-11-fixes/task.md:65-74` To do, item 5 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:117-125` Questions to settle, the question on
  the record of the rounds · `.runs/task-cycles/ai-review-28-11-fixes/task.md:173-179` Context, the
  lines on case 5 · `.runs/task-cycles/ai-review-28-11-fixes/task.md:219-231` Settlements to record
  · `.runs/task-cycles/ai-review-28-11-fixes/plan.md:507-522` Choices, the rows of the round of the
  spec · `process-audit/record_items.py:1-60` · `task-cycle/skill/SKILL.md:236-250` ·
  `task-cycle/skill/correction.md:28-55` · `task-cycle/spec/review.md` ·
  `foundations/decisions.md:8772-8834` WAY-337 · `foundations/decisions.md:9026-9077` WAY-404 ·
  *Settlements to record* row 3, the sentence the foundation step wrote into WAY-404 ·
  `foundations/decisions.md:6515-6611` WAY-148
- **Model:** cheaper
- **Risk:** none
- **Checks:** the form present, searched over the files git tracks:
  `rg -U 'spec\s+\Wreports/spec-findings.md\W' $(git ls-files task-cycle/record_template.md task-cycle/skill/spec_review.md task-cycle/spec/SKILL.md)`
  finds it in each of the three files;
  `rg -U 'correction-<n>-remarks.md\W,\s+contradiction' $(git ls-files task-cycle/record_template.md)`;
  `python -B gate/run_tests.py product-guidelines`;
  `python -B -m unittest discover -s project-level -p "test_blocked_request_line.py"`;
  `python -B elements/common/foundation_check.py`
- **Depends on:** Slice 4

### Slice 6 — the check of the form of the record's rounds, and its run beside the remarks check

- **Goal:** a new script `task-cycle/record_form_check.py`, run as
  `python -B task-cycle/record_form_check.py RECORD`, of the kind `check`, with its test
  `task-cycle/test_record_form_check.py`. RECORD is the directory of a cycle's record, the original
  `.runs/task-cycles/<task-slug>` or its copy `docs/task-cycles/<task-slug>`, as
  `task-cycle/remarks_check.py` takes it; the script reads its `cycle.md` and the item *Review
  rounds* with the reader the count uses, `read_rounds` of `process-audit/record_items.py`, on the
  lines and the fence flags of `remarks_check.fenced_flags`, and judges the item as the count
  judges it: exit code 1 and the reason the reader gives where it gives none of the sub-items, and
  exit code 1 and the reason `read_contradiction` gives for it where a sub-item of the form
  `findings` carries no mark of contradiction; exit code 0 where the item reads `none` or every
  sub-item is in a form and each `findings` sub-item has its mark, a spec round needing none; exit
  code 2 with `Error: <message>` for a wrong call or a RECORD with no `cycle.md`, naming it
  (WAY-344); a missing item *Review rounds*, whose presence the script checks, is exit code 1 with
  the reader's reason. It checks no other item. It imports `process-audit/record_items.py` as
  `process-audit/audit_count.py` imports `task-cycle/remarks_check.py`, through `sys.path`; for
  that, `foundations/part_map.md` names `process-audit` in the *Depends on* of `task-cycle`, and the
  commit that writes it names its source, the task's *To do* 5 and its answer on the record of the
  rounds, as `elements/part-map/template.md` ("Allowed dependencies") gives. Its docstring gives
  the run and each exit code. The test, a files test, starts from the failing cases, written out by
  hand: an item in its form gives 0; an item `see the sub-items`, `none` with sub-items, text beside
  the sub-items, a sub-item in no form, a findings file named twice and a `findings` sub-item with
  no mark each give 1 with the count's reason; a spec round with no mark gives 0; a record with no
  item gives 1; a RECORD with no `cycle.md` gives 2. In `task-cycle/skill/SKILL.md`: "The process
  remarks check" (about lines 818-856) has the orchestrator run this script beside
  `remarks_check.py`, on the original and on the copy, and fix the record until it exits 0, a
  listing it holds an error of the script taking the same way out as a listing of the remarks
  check (WAY-295, *Settlements to record* row 4); "The record before it is committed" (about lines
  858-941) runs it where steps 1, 6 and 7 run the remarks check and records its last run beside
  the others. `task-cycle/skill/request_template.md`: item 10 of the kinds (about lines 333-336),
  the paragraph of *Checks* (about line 510) and the row of a remarks listing held wrong among the
  variants (about line 578) take a listing of `record_form_check.py` held wrong beside that of the
  remarks check. `task-cycle/record_template.md`, the sub-item of the orchestrator in *Process
  remarks on the-way* (about line 254), names a listing of `task-cycle/record_form_check.py` held
  wrong beside one of `task-cycle/remarks_check.py`.
- **Change:** `task-cycle/record_form_check.py` · `task-cycle/test_record_form_check.py` ·
  `task-cycle/skill/SKILL.md` · `task-cycle/skill/request_template.md` ·
  `task-cycle/record_template.md` · `foundations/part_map.md`
- **Read:** `.runs/task-cycles/ai-review-28-11-fixes/task.md:65-74` To do, item 5 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:117-125` Questions to settle, the question on
  the record of the rounds · `.runs/task-cycles/ai-review-28-11-fixes/task.md:173-179` Context, the
  lines on case 5 · `.runs/task-cycles/ai-review-28-11-fixes/task.md:219-231` Settlements to record
  · `.runs/task-cycles/ai-review-28-11-fixes/plan.md:507-522` Choices, the rows of the round of the
  spec and of the check of the record · `process-audit/record_items.py` ·
  `task-cycle/remarks_check.py:1-140` · `task-cycle/tracked_private_paths_check.py` ·
  `elements/part-map/template.md:88-125` · `foundations/glossary.md:37-41` dependency of a part ·
  `foundations/part_map.md:105-144` task-cycle, foundation-review, process-audit ·
  `foundations/decisions.md:2624-2680` WAY-44 · `foundations/decisions.md:8169-8229` WAY-294 ·
  `foundations/decisions.md:8230-8262` WAY-295 · *Settlements to record* row 4, the sentence the
  foundation step wrote into WAY-295 · `foundations/decisions.md:7925-8054` WAY-287 ·
  `foundations/decisions.md:8772-8834` WAY-337 · `foundations/decisions.md:9026-9077` WAY-404 ·
  `foundations/decisions.md:3043-3142` WAY-344 · `foundations/decisions.md:11378-11425` WAY-385 ·
  `foundations/decisions.md:11426-11446` WAY-386 · `foundations/decisions.md:11611-11637` WAY-394
  · `foundations/invariants.md:371-380` cross-part-imports · `foundations/invariants.md:126-135`
  script-imports · `foundations/invariants.md:451-480` ruff-blocking-rules, formatter-layout,
  function-and-file-size · `guidelines/coding.md` · `guidelines/coding-check.md` ·
  `guidelines/testing.md`
- **Model:** same — six files across three processes (a new script with its reader import, three process texts and the part map), 107k tokens of reading
- **Risk:** none
- **Checks:** the new tests first fail on the base and then pass:
  `python -B -m unittest discover -s task-cycle -p "test_record_form_check.py"`;
  `python -B gate/run_tests.py elements/part-map` (the invariant `cross-part-imports`);
  `python -B gate/run_tests.py task-cycle`; `python -B gate/run_tests.py process-audit`;
  `python -B gate/run_tests.py agent-instructions`; `python -B gate/run_tests.py product-guidelines`;
  `python -B elements/common/foundation_check.py`
- **Depends on:** Slice 4 · Slice 5

### Slice 7 — the cost of a series stands apart for each repository

- **Goal:** in each series of the cost of *Process versions*, the image of the series, the
  comparison before and after each fix and the rows per version stand apart for each repository, as
  the plan's *Choices* settle the form: each of the three tables gets a first column *Repository*;
  the image one row for each repository that has cycles in the series; the comparison, for each
  issue, a pair of rows for each repository that has cycles on both sides of the fix inside the
  series, its Q3 beside its side after set against its own side before, and no pair for a
  repository with cycles on one side only; the rows per version one row for each repository with
  cycles on the version, its Q3 set against the row of the same repository of the previous version
  of the series, `unknown` with its reason in *Unknown values* where that version has no cycle of
  the repository or no median cost of it. The repositories stand in the order of their keys, as
  *Repositories* lists them. The series of the count of remarks, the measures of mechanism and the
  gate times do not change. The functions that build these rows — `cost_image` and
  `cost_comparison` in `process-audit/series_summary.py`, `cost_rows` and the comparison of the
  series in `process-audit/version_analysis.py`, and the headers and the text of the cost series in
  `process-audit/audit_report.py` — carry it; `process-audit/version_analysis.py` stands at 1067
  lines of the 1200 the rule of size allows a file, and no function of it may pass 110 lines. The
  docstring of `process-audit/audit_count.py` (the paragraph on the image, the comparison and the
  rows of a series of the cost, about lines 146-194, changed by search within the lines *Read* names of the file) and `process-audit/SKILL.md` step 3 point 4
  (the image, the comparison and the rows of a series of the cost) say that each stands for each
  repository. The tests start from the failing ones, in `process-audit/test_process_versions.py`
  and `process-audit/test_series_summary.py`, with the costs written out by hand: cycles of two
  repositories in one series give an image row and a median for each; a comparison gives a pair
  for each repository with cycles on both sides and none for one with cycles on one side; a version
  holding cycles of both gives a row for each, each Q3 against its own repository's row of the
  previous version, and a repository missing from the previous version gives `unknown` with its
  reason. A test that holds the sentence the foundation step added to WAY-339 carries a line
  `decision:` that quotes it; an existing test whose expected table changes names its cause, the
  task's *To do* 6, as the testing guidelines' "Changing an existing test" gives.
- **Change:** `process-audit/version_analysis.py` · `process-audit/series_summary.py` ·
  `process-audit/audit_report.py` · `process-audit/audit_count.py` · `process-audit/SKILL.md` ·
  `process-audit/test_process_versions.py` · `process-audit/test_series_summary.py`
- **Read:** `.runs/task-cycles/ai-review-28-11-fixes/task.md:75-78` To do, item 6 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:126-131` Questions to settle, the question on
  the cost of two products · `.runs/task-cycles/ai-review-28-11-fixes/task.md:180-183` Context, the
  lines on case 6 · `.runs/task-cycles/ai-review-28-11-fixes/task.md:219-231` Settlements to record
  · `.runs/task-cycles/ai-review-28-11-fixes/plan.md:507-522` Choices, the rows of the cost and
  the gate time by repository · `process-audit/record_reading.py:182-223` ·
  `process-audit/audit_count.py:111-214` ·
  `foundations/decisions.md:8835-8988` WAY-339 · *Settlements to record* row 5, the sentence the
  foundation step wrote into WAY-339 · `foundations/decisions.md:9225-9269` WAY-417 ·
  `foundations/decisions.md:766-837` WAY-12 · `foundations/decisions.md:2681-2714` WAY-48 ·
  `foundations/decisions.md:11378-11425` WAY-385 · `foundations/decisions.md:11447-11468` WAY-387
  · `foundations/decisions.md:11534-11552` WAY-391 · `foundations/decisions.md:11611-11637` WAY-394
  · `foundations/invariants.md:421-430` audit-series-script-paths ·
  `foundations/invariants.md:561-570` audit-count-refuses-record-links ·
  `foundations/invariants.md:451-480` ruff-blocking-rules, formatter-layout, function-and-file-size
  · `foundations/part_map.md:129-144` process-audit · `guidelines/coding.md` ·
  `guidelines/coding-measuring-report.md` · `guidelines/coding-shared-module.md` ·
  `guidelines/testing.md`
- **Model:** same — the change runs through five modules of the audit's series logic and its tables, which is a change across many parts, and the Q3 and the order of the repositories are easy to get subtly wrong
- **Risk:** trust boundary — `process-audit/audit_count.py`
- **Checks:** the new tests first fail on the base and then pass:
  `python -B -m unittest discover -s process-audit -p "test_process_versions.py"` and
  `python -B -m unittest discover -s process-audit -p "test_series_summary.py"`;
  `python -B gate/run_tests.py process-audit`; `python -B gate/run_tests.py agent-instructions`;
  `python -B elements/common/foundation_check.py`
- **Depends on:** Slice 4 · *Settlements to record* row 5

### Slice 8 — the total time of the gate stands apart for each repository

- **Goal:** in each series of the gate times of *Measure versions*, the measure "Total time of the
  run" stands once for each repository whose runs the group holds, named
  `Total time of the run (<repository>)`, in the image of the series, in the comparison before and
  after each fix and in the rows per version, as the plan's *Choices* settle the form: the totals
  first, in the order of the repositories' keys, then the directories, each directory keeping its
  one row as today; each total takes only the runs of its repository's cycles, and its fall is set
  against the same repository's total — of the side before in a comparison, of the previous version
  of the series in the rows, `unknown` with its reason where that has no run compared. The
  comparison of an issue stands where runs compared stand on both sides of the total of at least
  one repository, and only the runs that WAY-350 compares enter a median, as today. The series of
  the mechanism measures, the count of remarks and the cost do not change. `gate_values`,
  `gate_image` and `gate_comparison` in `process-audit/series_summary.py`, `gate_rows` in
  `process-audit/version_analysis.py` and the text of the gate series in
  `process-audit/audit_report.py` carry it; the size rule stands as for slice 7. The docstring of
  `process-audit/audit_count.py` (the paragraph on the measure versions, about lines 196-214, changed by search within the lines *Read* names of the file) and
  `process-audit/SKILL.md` step 3 point 4 (the paragraph on the series of *Measure versions*) say
  that the total stands for each repository. The tests start from the failing ones, in
  `process-audit/test_process_versions.py` and `process-audit/test_series_summary.py`, with the
  times written out by hand: runs of two repositories in one series give a total for each, with
  its own number and median, beside the directories; a comparison gives each repository's total
  with its fall; a repository whose runs stand on one side only gives its total with `unknown`
  for its fall; a version row of a repository whose total the previous version lacks gives
  `unknown`. A test that holds the sentence the foundation step added to WAY-339 carries a line
  `decision:` that quotes it; an existing test whose expected table changes names its cause, the
  task's *To do* 6.
- **Change:** `process-audit/series_summary.py` · `process-audit/version_analysis.py` ·
  `process-audit/audit_report.py` · `process-audit/audit_count.py` · `process-audit/SKILL.md` ·
  `process-audit/test_process_versions.py` · `process-audit/test_series_summary.py`
- **Read:** `.runs/task-cycles/ai-review-28-11-fixes/task.md:75-78` To do, item 6 ·
  `.runs/task-cycles/ai-review-28-11-fixes/task.md:126-131` Questions to settle, the question on
  the cost of two products · `.runs/task-cycles/ai-review-28-11-fixes/task.md:180-183` Context, the
  lines on case 6 · `.runs/task-cycles/ai-review-28-11-fixes/task.md:219-231` Settlements to record
  · `.runs/task-cycles/ai-review-28-11-fixes/plan.md:507-522` Choices, the rows of the cost and
  the gate time by repository · `process-audit/record_reading.py:182-223` ·
  `process-audit/audit_count.py:111-214` ·
  `foundations/decisions.md:8835-8988` WAY-339 · *Settlements to record* row 5, the sentence the
  foundation step wrote into WAY-339 · `foundations/decisions.md:8989-9025` WAY-350 ·
  `foundations/decisions.md:9225-9269` WAY-417 · `foundations/decisions.md:766-837` WAY-12 ·
  `foundations/decisions.md:2681-2714` WAY-48 · `foundations/decisions.md:11378-11425` WAY-385 ·
  `foundations/decisions.md:11447-11468` WAY-387 · `foundations/decisions.md:11534-11552` WAY-391
  · `foundations/decisions.md:11611-11637` WAY-394 · `foundations/invariants.md:421-430`
  audit-series-script-paths · `foundations/invariants.md:561-570` audit-count-refuses-record-links
  · `foundations/invariants.md:451-480` ruff-blocking-rules, formatter-layout,
  function-and-file-size · `foundations/part_map.md:129-144` process-audit · `guidelines/coding.md`
  · `guidelines/coding-measuring-report.md` · `guidelines/coding-shared-module.md` ·
  `guidelines/testing.md`
- **Model:** same — the change runs through five modules of the audit's series logic and its tables, which is a change across many parts, and the Q3 and the order of the repositories are easy to get subtly wrong
- **Risk:** trust boundary — `process-audit/audit_count.py`
- **Checks:** the new tests first fail on the base and then pass:
  `python -B -m unittest discover -s process-audit -p "test_process_versions.py"` and
  `python -B -m unittest discover -s process-audit -p "test_series_summary.py"`;
  `python -B gate/run_tests.py process-audit`; `python -B gate/run_tests.py agent-instructions`;
  `python -B elements/common/foundation_check.py`
- **Depends on:** Slice 7

## Coverage

| What the task requires | Slices or entries |
|---|---|
| Need: an agent that changes a line `decision:` or a cited sentence learns to run the foundation check | Slice 2 · row 7 |
| Need: a slice's handoff carries what a row named by its number is | Slice 3 · row 1 |
| Need: a part of a sentence left with neither a test nor a pair is no Minor finding | Slice 2 · row 2 |
| Need: the script of the index does not fail on a missing output directory | Slice 1 |
| Need: the audit reads every round of a new record | Slice 4 · Slice 5 · Slice 6 · rows 3, 4 |
| Need: the cost and the total time of the gate are not one median over two products | Slice 7 · Slice 8 · row 5 |
| Need: the audit's recommendations pass one independent critic | Slice 2 · row 6 |
| *To do* 1, sentence in `task-cycle/change/SKILL.md` | Slice 2 |
| *To do* 1, sentence in `task-cycle/plan/SKILL.md` | Slice 2 |
| *To do* 2, the script with `--fix` and its test | Slice 3 |
| *To do* 2, the sentence and the run in `task-cycle/skill/planning.md` | Slice 3 |
| *To do* 3, sentence in `task-cycle/review/SKILL.md` | Slice 2 |
| *To do* 3, the new decision that narrows WAY-364 | row 2 |
| *To do* 4, `decision_index.py` creates the directory, with its test | Slice 1 |
| *To do* 5, `task-cycle/record_template.md` says the four points | Slice 5 |
| *To do* 5, `task-cycle/skill/spec_review.md` and `task-cycle/spec/SKILL.md` on `reports/spec-findings.md` | Slice 5 |
| *To do* 5, the count: a spec round in the share of the cost, Q1 from the code reviews alone | Slice 4 |
| *To do* 5, `task-cycle/record_form_check.py` with its test | Slice 6 |
| *To do* 5, `task-cycle/skill/SKILL.md` runs it beside `remarks_check.py`, with the same way out | Slice 6 |
| *To do* 6, cost by repository: image, comparison, rows per version | Slice 7 |
| *To do* 6, "Total time of the run" by repository | Slice 8 |
| *To do* 6, counts of remarks and mechanism measures stay common | Slice 7 · Slice 8 |
| *To do* 6, `process-audit/SKILL.md` step 3 point 4 | Slice 7 · Slice 8 |
| *To do* 6, the sentence of WAY-339 | row 5 |
| *To do* 7, sentence in `process-audit/SKILL.md` | Slice 2 |
| *To do* 7, the sentence of WAY-120 and `process-audit` in its *Scope* | row 6 |
| *Settlements to record*, row 1 | Foundation entries · Slice 3 |
| *Settlements to record*, row 2 | Foundation entries · Slice 2 |
| *Settlements to record*, row 3 | Foundation entries · Slice 4 · Slice 5 |
| *Settlements to record*, row 4 | Foundation entries · Slice 6 |
| *Settlements to record*, row 5 | Foundation entries · Slice 7 · Slice 8 |
| *Settlements to record*, row 6 | Foundation entries · Slice 2 |
| *Settlements to record*, row 7 | Foundation entries · Slice 2 |
| *Questions carried to cycle*, the form of the check of a handoff | *Choices* · Slice 3 |
| *Questions carried to cycle*, the first word of the round of the spec | *Choices* · Slice 4 · Slice 5 |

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
