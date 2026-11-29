# Report — the return step (step 11)

**Status:** `done`

The return step found nothing in the foundation that no longer matches the code of the change
`6ed3cb36..744e8b98`, and it wrote no entry. No commit.

## Commits

none. No file is changed. `git status --short` is empty in the worktree.

## Return step

- **Foundation compared with code:**
  - WAY-148 (row 1), compared with `task-cycle/handoff_rows_check.py` (its docstring and `main`),
    `task-cycle/skill/planning.md` (the passage after "Give the current ranges…") and the clause
    `tests:` against `task-cycle/test_handoff_rows_check.py`. The block under the section, one line
    for each number with the row's words and the identifier beside them where the entry stands,
    exit 1 with the lines missing printed, `--fix` writing them, and no check of the identifier all
    match. The script reads each `### Slice ` section of a handoff with its own block (fix finding
    9). WAY-148 says "the section … under that section", which holds for each section a group
    handoff carries, so it matches. planning.md runs the script on every handoff of an executor or
    reviewer of a slice. WAY-148 says "before the orchestrator sends such a handoff". The skill's
    set is the larger one, and the script exits 0 on a handoff that names no row, so the two agree.
    No mismatch.
  - WAY-419 (row 2, narrows WAY-364), compared with `task-cycle/review/SKILL.md:161-163`. The
    passage gives the same grading and cites WAY-419. WAY-364 and WAY-363, read whole, are
    unchanged, and the precedence is written in WAY-419. No mismatch.
  - WAY-404 (row 3), compared with `process-audit/record_items.py` (`SPEC_ENTRY`, `round_of`,
    `read_rounds`, `review_rounds`, `read_contradiction`), `task-cycle/record_template.md` (the
    third form), `task-cycle/skill/spec_review.md`, `task-cycle/spec/SKILL.md`, and `process-audit/SKILL.md` and
    `process-audit/audit_count.py` (Q1 and the share of the cost). In the code, a spec sub-item
    opens with `spec` and a path, carries no mark, counts as a fix round, stays out of Q1 (`entry.kind != SPEC`),
    and is in no form once it carries a mark. The clause `tests:` after the fix agrees with all of
    this. No mismatch.
  - WAY-295 (row 4) and WAY-287 (`the cycle's`), compared with `task-cycle/skill/SKILL.md` ("The
    process remarks check", "A listing you hold wrong") and `task-cycle/skill/request_template.md`
    (item 10, *Checks*, the row of the variants). The way out for `record_form_check.py` and its
    kind of item in *You accept by merging* match. No mismatch.
  - WAY-339 (row 5), compared with `process-audit/audit_count.py` (the docstring on the series of
    the cost and on the measure versions), `process-audit/SKILL.md` step 3 point 4, and the plan's
    *Choices* on the cost and the gate total by repository. The code splits only the cost (image,
    comparison, rows per version) and `Total time of the run (<repository>)`. The count of remarks,
    the mechanism measures and the directories stay common. That is the sentence and the clause
    `tests:`. The audit shows no other median of the cost: `audit_count.py` names medians of the
    cost only in those three tables. No mismatch.
  - WAY-120 (row 6), compared with `process-audit/SKILL.md:169-175`: one fresh critic for the whole
    set, before the first recommendation is shown, with the rows each step rests on. `process-audit`
    is in *Scope*. `elements/common/critique/SKILL.md` ("One critic reads the whole set") agrees.
    No mismatch.
  - WAY-136 (row 7), compared with `task-cycle/change/SKILL.md:82-86`, `task-cycle/plan/SKILL.md`
    (the *Checks* bullet) and `task-cycle/change/slice.md:20-29`. An error of the foundation check
    that also shows on the slice's base is not the slice's. slice.md is unchanged, and nothing in it
    says otherwise. No mismatch.
  - WAY-337, read whole. The binding sentences are unchanged. A spec round is "the fix of a
    review's findings and the review of that fix", and its file is named only in the messages of
    that fix and its review (`task-cycle/skill/spec_review.md`: "no other message names it"). The
    *Rationale* now says "three forms". `spec-findings.md` holds the word `findings`, so the remarks
    check of WAY-294 does not read it as a report. No mismatch.
  - WAY-363 and WAY-364 (the decision WAY-419 narrows), read whole. No mismatch.
  - Part map, `foundations/part_map.md`:
    - `task-cycle`: *Depends on* now names `process-audit`, and `task-cycle/record_form_check.py`
      imports `process-audit/record_items.py`. The description ("the steps a task runs through, …
      the review its change gets along them") covers `handoff_rows_check.py` and
      `record_form_check.py` as checks of those steps, and names no other script of the part
      either. Neither new script is a trust boundary: `remarks_check.py`, which reads files of the
      same kind, is none.
    - `process-audit`: the description and its trust boundary `record_items.py` are unchanged and
      still true. The new check reuses the module's reader and adds no reading.
    - `elements-common`: "the script that writes the index of the decisions a reading selects" is
      still true of `decision_index.py`.

    No mismatch in any of the three.
  - The return step's own search by the names and words the code adds: `handoff_rows_check`,
    `record_form_check`, `spec-findings`, `remarks_check`, `Review rounds`, `` `findings` ``,
    ``word `review` ``, ``word `spec` ``, `two forms`, `neither form`, `either form`, `first form`,
    `each repository`, `per repository`, `two products`, `Total time of the run`, `median cost`,
    `image of a series`, `rows per version`, `review of a spec`, `spec review`, `three checks`,
    `four checks`, `checks on the copy`, `decision_index`, and words for making the output
    directory (`mkdir`, `create the directory`, `directory first`, `does not exist yet`,
    `missing director`, `output director`, `into a file the agent names`). I searched
    `foundations/` (decisions, invariants, part map, glossary) and, for the output directory, every
    `.md` file of the worktree outside `.runs/`.
    - It found WAY-294, WAY-309, WAY-344, WAY-405, WAY-416 and WAY-417 beside the entries above.
      Each was read whole except WAY-344, of which I read the binding paragraphs. All match. WAY-344
      exempts a script that checks the form of a file, so `record_form_check.py` exits 1 on a
      missing item. WAY-416 binds only the command that counts the audit. WAY-417 sets Q3 against
      "the previous version of its series", and read with WAY-339's sentence that gives the
      repository's row of that version, the rule the code keeps.
    - WAY-150 still says the script writes the index "into a file the agent names", which stays
      true.
    - No text in `elements/common/way_of_working.md` (step 2, lines 96-104) or in a skill tells an
      agent to make the output directory before running `decision_index.py`, so there is nothing to
      take out.
    - The invariant `audit-series-script-paths` names no file the change adds or moves.
- **Decisions written or changed:** none by the return step. The change itself writes WAY-419 and
  changes WAY-148, WAY-404, WAY-295, WAY-287, WAY-339, WAY-120, WAY-136 and WAY-337 (*Rationale*
  only). That is the work of the foundation step (`c6066e61`) and the fix of the whole review
  (`744e8b98`).
- **Invariants written or changed:** none. The task, its decisions and the human set no rule for an
  invariant.
- **Environment facts:** none. No source outside the product that the change rests on is missing
  from the foundation. The loop2 records the task cites are evidence of the task, and no entry rests
  on them by name.
- **Glossary terms:** none. The words the change uses are "copied section", "block", "spec round",
  "fix round" and "binding sentence". None means something that a reader who knows the field would
  read wrongly (WAY-95). "binding sentence" is used as its entry gives it, and "fix round" as WAY-337
  defines it.
- **Part-map changes:** none by the return step. The change adds `process-audit` to the *Depends on*
  of `task-cycle` (`8ee14923`).
- **Projected entries written whole or in part:** none. The task carries no projected entry
  (`Project relation: independent`).
- **Rows of *Settlements to record* written:** the foundation step wrote all seven, and the return
  step wrote none:
  - row 1: WAY-148
  - row 2: WAY-419
  - row 3: WAY-404
  - row 4: WAY-295
  - row 5: WAY-339
  - row 6: WAY-120
  - row 7: WAY-136
- **Choices that bind after the merge:** of the plan's *Choices* and the cycle's own:
  - The form of the block and the marker line, the reading of row numbers, the argument RECORD and
    the label `Total time of the run (<repository>)` are each a single text or rule of a script.
    They stand in the code with their tests (question 3 of "Where it goes" in
    `elements/decisions/template.md`).
  - The run of `record_form_check.py` beside `remarks_check.py` stands in `task-cycle/skill/SKILL.md`,
    as the task's *Decisions in play* (WAY-294) gives it.
  - A version's cost row set against the same repository's row of the previous version follows
    from WAY-417 read with WAY-339.

  No entry was written for any of them.

## Checks

| Command | Exit |
|---|---|
| `python -B elements/common/foundation_check.py` (no switch, on head `744e8b98`, no correction made) | 0 (`0 errors`) |
| `git status --short` | 0 (empty) |

The return step writes no code and runs no gate (handoff). No test ran, and none was needed: no
entry, no `decision:` line and no code changed.

## Own-work check

- Requirement my work most likely misses: a stale mention in the foundation of the two forms of
  *Review rounds*, or of a single median of the cost, that the change's code now contradicts.
- Check: the searches listed under *Foundation compared with code*, with each hit's entry read.
- Result: every hit agrees with the code. The "two forms" passages left (decisions.md:671, 4230,
  8308, 9408, 9415) are about other matters.

## Reaches beyond the handoff

- WAY-294, WAY-309, WAY-405, WAY-416 and WAY-417, read whole, and the binding paragraphs of WAY-344.
  The search found them, and the change bears on each.
- WAY-36 and WAY-95, their binding sentences: the rule on a choice that binds after the merge, and
  on a glossary entry.
- `elements/decisions/skill/decide_entry.md` and `elements/decisions/template.md` "Where it goes"
  (lines 175-199): to place the cycle's choices.
- `elements/common/critique/SKILL.md`: for WAY-120.
- `task-cycle/change/slice.md` (the lines that matched "check"): for WAY-136.
- `task-cycle/record_template.md` "Return step": for the form of this report.
- `foundations/glossary.md` (its headings, and entries 13-54).

## Working copies

none made. Nothing stood in `.runs/return/`, and nothing remains.

## Unread material

- WAY-344: its binding paragraphs and the start of *Verification* only. It came from my own
  search, not the handoff.
- Every file and entry the handoff names was read whole: the task, `return_step.md`,
  `foundation_step.md`, `change/SKILL.md`, the foundation report, the fix report, the diff of the
  foundation, WAY-148, WAY-419, WAY-404, WAY-295, WAY-287, WAY-339, WAY-120, WAY-136, WAY-337,
  WAY-363, WAY-364, and the part map entries `task-cycle`, `process-audit` and `elements-common`.
- The plan: its *Foundation entries* and *Choices*, and the rest read.
- The code diff: read for the files the entries describe (`decision_index.py`, `record_items.py`,
  `audit_count.py`, `process-audit/SKILL.md`, the two new scripts, the seven skill and template
  files). The diffs of `series_summary.py`, `version_analysis.py`, `audit_report.py` and the test
  files were not read line by line. I compared WAY-339 with their behaviour as the docstring of
  `audit_count.py`, `process-audit/SKILL.md` and the fix report give it.
- The element files `elements/decisions/skill/SKILL.md`, `elements/glossary/skill/SKILL.md` and
  `elements/part-map/skill/SKILL.md` were not read. The handoff names them for writing or correcting
  an entry, and I wrote and corrected none.

## Searches not found or unclear

none
