# Fix report: the whole-change review's findings

**Status:** done with concerns

## Commit and files

`0c962f2851e5d8296cae20bdf3331b309c5a0acb` on `task/cut-by-independent-part`, on the reviewed head `0eb75c95b2282d74253fa0c13057ee858a2aebb4`. Nothing pushed, no request, no return step.

| File | Added | Removed |
|---|---|---|
| `guidelines/coding.md` | 2 | 2 |
| `product-guidelines/coding/settle.md` | 2 | 1 |
| `task-cycle/change/SKILL.md` | 4 | 1 |
| `task-cycle/skill/SKILL.md` | 2 | 2 |
| `task-cycle/skill/planning.md` | 3 | 2 |
| `task-cycle/skill/request_template.md` | 2 | 1 |

No foundation entry changed.

## Findings

**Blocking 1 (Important), the variant of the blocked request of a move question — fixed.** The row "A question from the foundation step" in `task-cycle/skill/request_template.md` is back to its wording before the change. The move question has a row of its own: the question with its ways, costs and recommendation and the stages not run under *Needed from you*; **Route** with the agent's report and its unreviewed commits; *Technical changes* the code made so far, or `none` where none was made, a planner's return included; *Checks* with the gate's run and each stage not run; *How to merge* "do not merge, answer the question". Its first line states the cause. `SKILL.md` already sends the orchestrator to "the variant of the template for the question of a move", which now exists. Check: the row read against WAY-287 (the stages not run under *Needed from you*) and against the row of a question about a test; `test_request_check` exit 0 (it checks the form of a description, not the table of variants).

**Minor 1, "passes on" against "re-exports" — fixed.** The *Bad* line of `guidelines/coding.md` says "re-exports".

**Minor 2, the fourth copy of the cut conditions — contested in part.** The repetition stays: item 4 of the task's *To do* asks the sentence to say "to samo co WAY-365 w nowym brzmieniu", which the finding itself names as a defect the task asks for. The weaker pointer is fixed: *Decision* of "Size of a function and a file" reads `WAY-385 · WAY-365`.

**Minor 3, moves ahead of the threshold in a slice, a fix or a correction — fixed in the change skill.** The paragraph for every make now says that no move is made ahead of the threshold without a written estimate: the one author writes it, and a slice, a fix or a correction made by another agent moves ahead only where the plan wrote that estimate beside the move. WAY-365 names the plan and the author as the places of an estimate and is left as it is.

**Minor 4, the reason for no retry — fixed.** `task-cycle/skill/SKILL.md` now gives WAY-365's stop as the reason, not that a stronger class cannot separate a part. The rule of no retry is unchanged.

**Minor 5, `product-guidelines/coding/settle.md` — fixed.** "or that the addition would take past it" added. My author report said this file states no move; that was wrong.

**Minor 6, `task-cycle/skill/planning.md` — fixed.** The planner's `blocked` return stands beside the other two.

## Checks

| Command | Exit |
|---|---|
| `python -B elements/common/foundation_check.py` | 0, "0 errors" |
| `python -B instruction-files/check_instructions.py` | 0 error, 0 warn, 5 info |
| `python -B -m unittest test_skill_entry_points`, `test_instruction_files` (in `agent-instructions/`) | 0, 0 |
| `python -B -m unittest test_request_check`, `test_handoff_rows_check`, `test_tracked_files_private_paths` (in `task-cycle/`) | 0, 0, 0 |
| `python -B -m unittest test_skill_references` (in `product-guidelines/`) | 0 |
| `python -B -m unittest test_skills_reach_the_way_sessions` (in `gate/`) | 0 |
| `python -B -m unittest test_element_directory_contents` (in `elements/common/`) | 0 |
| `python -B -m unittest test_coding_guidelines_installation` (in `installation/`) | 0 |

Not run: the full suite (the cycle's run). No test was written: prose and instructions to agents. No agent dry run of the changed instructions.

## Own-work check

Requirement judged most likely unmet: the human at a move-question stop sees the stages not run and is not told to merge. Check: the new row read cell by cell against the row of a question about a test; it holds both.

## Defects left uncorrected

- `task-cycle/skill/correction.md`, the sentence on a blocked request of a question about a test or of a move: "resume the author with it". A move question may come from a planner, which left no author, or from a slice's executor, which is not "the author"; the sentence does not say whom the correction dispatches then. The sentence was written by the change under review and no finding names it.

## Concerns

The concern of the author report that a reviewer in a product is not told the cut conditions is not among these findings and stands as it was.

## Reaches beyond the dispatch

- `product-guidelines/coding/settle.md`, read whole, as a file changed.

## Working copies

`.runs/author/` held one edit script; removed.

## Other places that state what changed

Searched: "passes on", "begins by moving", "A question from the foundation step". Each other hit is another matter (test results that pass on a base). Changed: the six files above. Named only: `correction.md` under Defects left uncorrected.

Repeats of code: none added.

## Unread material

- none. WAY-287 read whole, `task-cycle/change/fix.md` read whole in the author's stage of this session.

## Searches not found or unclear

- none
