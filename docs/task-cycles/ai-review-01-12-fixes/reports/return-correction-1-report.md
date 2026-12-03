# Report — the return step of correction 1 (task cycle `ai-review-01-12-fixes`)

**Status:** done

## Commits and files

None. Head `50d3c4bd`; the correction's range is `bdef356f..50d3c4bd`. No file changed, so nothing in this step needs a review of a range.

## Return step

- **Foundation compared with code:** no mismatch found, so no correction.
  - Entries the correction changes: WAY-406 and WAY-420, each against the instructions on the head. WAY-406's new sentence against `task-cycle/review/whole_change.md` and the dispatch of that review in `task-cycle/skill/SKILL.md`. WAY-420 against `change/SKILL.md` sections 1 and 6, `change/fix.md`, `review/fix.md`, `skill/planning.md`, `skill/SKILL.md` (what the orchestrator reads, step 9 and "The end of a code review") and `skill/request_template.md` (item 8 and the section of the lower part); its precedence over WAY-229 against the *Model* the orchestrator sets for an added slice.
  - Entries the task names: WAY-407 holds, the executor that takes a walk over drawing the cases; WAY-136 holds, since the check of a taken-over walk adds to what the review of the whole change checks and takes no judgment from a slice's own review; WAY-148 holds, since the orchestrator reads the defects a fix names as report evidence and the message that sends the agent of the *Foundation entries* back carries what binds it.
  - Entries the search of the foundation found for the correction: WAY-161 and WAY-289 (a defect a fix names joins the findings outside the task's scope and is judged as one, and no review finding moves between the request's kinds), WAY-162 (a stale place is a finding in the fix, so its one review and its bound cover it), WAY-287, WAY-263, WAY-419, WAY-135, WAY-229, WAY-260 and WAY-294 (the new report item stands apart from **Searches not found or unclear**), WAY-11 (the planned return step searches and changes under both entries alike), WAY-25, WAY-33, WAY-408: each holds beside the change.
  - Entries the step's own search found, by the names and words the correction adds (the agents of the *Foundation entries* and of a planned return step, findings outside the task's scope, the fix's diff, a defect, a walk taken over, the pinned the-way): WAY-229 and WAY-261 hold; WAY-160, WAY-374, WAY-355 and WAY-233 use the words for other things and nothing of the change bears on them. The invariants, the glossary and the part map hold no entry the new words reach.
  - Part map: `task-cycle` and `decisions`. No file added or moved, no dependency changed; both entries hold.
- **Decisions written or changed:** none in this step (WAY-406 and WAY-420 changed by the correction).
- **Invariants written or changed:** none. No remark, decision or human sets one.
- **Environment facts:** none. The correction rests on no source outside the product.
- **Glossary terms:** none. The correction gives no word a meaning of its own: "a defect left uncorrected", "a walk taken over" and "the pinned the-way" read as plain English or as the log already uses them, and "slice" and "return step" as their entries give.
- **Part-map changes:** none.
- **Projected entries written whole or in part:** none.
- **Rows of *Settlements to record* written:** none by this step, which found none missed: row 1, WAY-406; row 2, WAY-420; row 3, `task-cycle/plan/SKILL.md`; row 4, `task-cycle/change/SKILL.md`, section 6.
- **Choices that bind after the merge:** none left unwritten. Each remark and each choice of the correction that binds stands in WAY-406, WAY-420 or the skill that holds the instruction.
- **Pairs of examples:** no test holds a sentence of WAY-406 or WAY-420, so both pairs stay whole and no clause `tests:` is added.

## Checks

| Command | Exit | What it showed |
|---|---|---|
| `python -B .runs/author/r2_check.py` (the own-work check below) | 0 | "missing 0 of 10" |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |

Not run: tests of the directories and the full gate. This step changed no file, and the tests of `task-cycle`, `elements/common`, `agent-instructions` and `product-guidelines` ran on `50d3c4bd` in the correction (`reports/correction-1-report.md`).

## Own-work check

- **Requirement most likely missed:** a part of a binding sentence the correction added to WAY-406 or WAY-420 with no instruction on the head that makes it true.
- **Check:** a script that collapses the white space of an instruction file and looks for the sentence that carries each of 10 added parts: the check of a taken-over walk; the role of the agent of the *Foundation entries* and of the planned return step; that the latter changes every place; the pinned the-way left out; another defect left and named; the orchestrator carrying it; a stale place as a finding in the fix; the files of the entries in the place of a *Change*; the settling before slice 1; the same agent sent back.
- **Showed:** exit 0, none missing.

## Walk through the running product

The step changed nothing, so it alters no behaviour a user sees.

## Other places that state what changed

none — the step altered nothing a file states.

## Choices

none

## Reach beyond the dispatch

- `foundations/decisions.md`, the binding sentences of WAY-160, WAY-355, WAY-233, WAY-229 and WAY-161, and WAY-374 with its *Verification*: the entries the step's own search found and those it compared them with.
- A search of `foundations/invariants.md`, `glossary.md` and `part_map.md` for the new words, and of the Markdown files of `task-cycle/` for the agent of the *Foundation entries*.

## Working copies

`.runs/author/` of the worktree held an extract of the log and the script of the own-work check; the directory was removed. No worktree or clone was made.

## Unread material

none

## Searches not found or unclear

- `task-cycle/skill/planning.md` says of a named place that the orchestrator settles it by the plan "which that agent does not see", for the agent of the *Foundation entries* as for an executor; looked for what the handoff of that agent carries of the plan and found it stated nowhere in `task-cycle/`. WAY-420 does not rest on it: the orchestrator settles the place either way.
- WAY-420 has the orchestrator send the agent of the *Foundation entries* back to a place whose file no slice changes; looked for what follows where it leaves that undone and found nothing: the retry of WAY-229 and of `task-cycle/skill/SKILL.md` step 9 is given to an executor.
