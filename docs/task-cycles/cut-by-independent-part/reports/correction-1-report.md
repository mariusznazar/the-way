# Correction 1 report: cut-by-independent-part

**Status:** done

## Commit and files

`b0de4eee71601973f95bfb360cf016746e3fd522` on `task/cut-by-independent-part`, on head `ff892e4234c21ceb247b8e2a057ce9efa7b991d9`. Nothing pushed, the request not edited.

| File | Added | Removed |
|---|---|---|
| `task-cycle/review/whole_change.md` | 5 | 0 |
| `task-cycle/skill/correction.md` | 8 | 2 |

## The remarks, and how each was made

**1.** As made: "Fix or let through, 1 (a reviewer in a product is not told the conditions of a good cut) — add it in this request. The source case of the task is a product's cut that passed its review, so without this passage the task does not close what it was opened for. One short passage in `task-cycle/review/whole_change.md` ("The structure of the code the change leaves"), pointing to WAY-365 rather than restating its conditions, so it adds no fifth copy."

How: a paragraph at the end of that section. Where the range moves code because of a threshold of the size rule, the reviewer reads WAY-365 whole and compares each such move with it; the paragraph says the entry is in `foundations/decisions.md` of the-way, in a product `.the-way/foundations/decisions.md`. It restates no condition and sets no grade: the section's sentence before it sends grading to section 3 of the review skill.

**2.** As made: "Minor findings, 2 (`task-cycle/skill/correction.md:62-64` leaves two things to inference) — fix in the same round: name the stages run after the answer and the class of model of the fresh agent. A sentence an agent has to infer from is one the next agent reads differently."

How: the sentences on a request blocked by the question of a move now name the class of the fresh agent (the one the agent that asked was dispatched on, WAY-229) and the stages the stop left out in their order: the review of the plan (step 8), the plan's *Foundation entries*, the slices not made with their checks and reviews (step 9), the review of the fix where a fix asked, the review of the whole change and the return step (step 11). The case of an answer that takes a division designed by a spec is named too: steps 6 and 7 run first and step 7 chooses the route again.

**3.** As made: "Minor findings, 1 (the coding guidelines repeat WAY-365) — let through; the task asked for it and the pointer was added." Nothing done.

## Note on the first remark

A finding about the structure of code below the threshold is graded Minor by WAY-363, so a reviewer may grade a bad cut Minor; a Minor finding of the whole-change review within the task is still fixed before the request opens. The grading is out of the task's scope (its *Out of scope* names WAY-363) and is unchanged.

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

Not run: the full suite (the cycle's run). No test was written: instructions to agents. No agent dry run of the changed instructions.

## Own-work check

Requirement judged most likely unmet: a reviewer in a product reaches the conditions. Check: the new paragraph read as a product's reviewer would, with the-way pinned at `.the-way`: it gives the entry, the instruction to read it whole and its path there. The path was read, not tried: no product checkout was made.

## Defects left uncorrected

none

## Other places that state what changed

The correction adds a step of reading to the review of the whole change and names the class and stages after a move question. No other file states either; `task-cycle/skill/SKILL.md`, the paragraph on `blocked`, gives the stop and says nothing of the resumption. Repeats of code: none.

## Working copies

`.runs/author/` held one edit script; removed.

## Unread material

- none

## Searches not found or unclear

- none
