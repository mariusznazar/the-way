# Author report: cut-by-independent-part

**Status:** done with concerns

## Commits and files

Base `87f1e64778ee95f109b37b682c639a2ef1ca163d`. Nothing pushed, no request, no return step.

- `5dfcb4517a3cb1f24af13d81f2c750d9519ac8d7` — Cut a move made for the size threshold by the part that can change on its own
- `0eb75c95b2282d74253fa0c13057ee858a2aebb4` — Name the stop of a move among the stops the cycle states

| File | Added | Removed |
|---|---|---|
| `foundations/decisions.md` | 72 | 22 |
| `guidelines/coding.md` | 14 | 7 |
| `task-cycle/change/SKILL.md` | 23 | 8 |
| `task-cycle/plan/SKILL.md` | 18 | 6 |
| `task-cycle/skill/SKILL.md` | 15 | 9 |
| `task-cycle/skill/correction.md` | 5 | 4 |
| `task-cycle/skill/request_template.md` | 7 | 7 |

## Foundation entries

**WAY-365** — `the cycle's` (holds rows 1, 2, 3 and 4; the writer added to the pair of examples, and the third paragraph carries the ways of the stop question, which the task's answer gives and row 1 does not).

- English: a function or file that is over its size threshold, or that the estimated addition would take over it, first has a part that can change on its own moved out under conditions a review can check, whoever makes the move, and the work stops for the human only where no part can be split off.
- Polish: Funkcja albo plik ponad progiem rozmiaru, albo taki, który szacowane dopisanie by przez próg przeniosło, ma najpierw wydzieloną część, która może zmieniać się sama, na warunkach sprawdzalnych w przeglądzie i niezależnie od tego, kto przenosi, a praca zatrzymuje się na człowieku tylko wtedy, gdy nic nie da się wydzielić.

The added pair, each sentence as the entry holds it:

- complies: a task whose change adds a branch to a function that stands over its threshold gets a plan whose first slice moves a part of that function into a function of its own, with the tests that cover it as its checks, and whose second slice adds the branch, the move written in the table of choices; the one author of the same task makes the move its first commit of code, names it among its choices, and adds the branch in the commit after it; a file a few lines under its threshold that the change takes over it, by an estimate written beside the move, has a part moved out before the addition; an executor or a fix that meets the threshold moves out a step of a long function together with the data only that step reads; two files that a move leaves needing the same types take them from a third one;
- violates: a plan whose slice adds to a function over its threshold with no slice that moves a part of it out; a spec written for such an addition; an author who adds in place and moves in the same commit or after it; a move that changes what the function does; a function cut at whatever line brings it under its threshold; a move out of a file under its threshold with no estimate written; a cycle that stops for the human although a part can be split off; the cut of the program editor of loop2 made for the size of its files, which left operations that change together in two files, had the editor re-export functions moved out of it, and left the editor and a file cut out of it using each other's types.

The heading changed to: "What does a change do where it adds to a function or a file that stands over the threshold of the rule of size, or takes it over?"

**Row 5** goes to guidelines: the *Good* and *Bad* of "Size of a function and a file" in `guidelines/coding.md`. No entry.

## Checks

| Command | Exit |
|---|---|
| `python -B elements/common/foundation_check.py --skip-test-citations` (after writing WAY-365) | 0, "0 errors" |
| `python -B elements/common/foundation_check.py` (after both commits) | 0, "0 errors" |
| `python -B instruction-files/check_instructions.py` | 0 error, 0 warn, 5 info |
| `python -B task-cycle/private_paths_check.py` with no target | usage error ("TARGET is required"); not a check run — the script takes a record copy or a request file, neither exists at this stage |
| `python -B -m unittest test_skill_entry_points` (in `agent-instructions/`) | 0 |
| `python -B -m unittest test_instruction_files` (in `agent-instructions/`) | 0 |
| `python -B -m unittest test_request_check` (in `task-cycle/`) | 0 |
| `python -B -m unittest test_handoff_rows_check` (in `task-cycle/`) | 0 |
| `python -B -m unittest test_tracked_files_private_paths` (in `task-cycle/`) | 0 |
| `python -B -m unittest test_skill_references` (in `product-guidelines/`) | 0 |
| `python -B -m unittest test_skills_reach_the_way_sessions` (in `gate/`) | 0 |
| `python -B -m unittest test_element_directory_contents` (in `elements/common/`) | 0 |

The unit tests ran after the first commit and again after the second, all exit 0 both times. Not run: the full suite (the cycle's run). No test was written: the change is prose and instructions to agents. No agent dry run of the changed instructions was made, since the author dispatches no agent.

## Own-work check

Requirement judged most likely unmet: the task's question "Jakie kryterium cięcia" asks by what a review recognises a bad cut.

- Check 1: the four conditions read side by side in WAY-365, `task-cycle/change/SKILL.md`, `task-cycle/plan/SKILL.md` and `guidelines/coding.md` in the diff. All four places hold them.
- Check 2: search of `task-cycle/review/` for the conditions or WAY-365 (part of the repository-wide search below). It shows none. In the-way the reviewer can reach WAY-365 by selecting decisions; in a product the reviewer reads the product's foundation and the review skill, neither of which holds the conditions. See Concerns, 1.

## Walk through the running product

The change alters no behaviour a user sees in a running product: it changes instructions to agents, one decision and guidelines, and no script.

## Concerns

1. A reviewer in a product is told nothing of the cut conditions: `task-cycle/review/SKILL.md` and `task-cycle/review/whole_change.md` do not state them. The task's *To do* does not list the review skill, so I left it; a line in `whole_change.md`, section "The structure of the code the change leaves", would close it. Whether this meets "po czym przegląd pozna złe cięcie" for products is for the reviewer of the change to judge.
2. Files beyond the four items of *To do*: `task-cycle/skill/SKILL.md`, `correction.md` and `request_template.md`, and in `plan/SKILL.md` the status list of section 5. The stop with status `blocked` had no route there (a planner had no `blocked` status at all, and each of these files states the causes of `blocked`).

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| One entry with three paragraphs (when to move, what a move takes out, when to stop) | a new decision for the cut criterion — every row says "sentence of WAY-365", and the sentences fit the limits | a later split of the entry |
| The planner returns `blocked` for a move nothing can be split off | `questions` — the orchestrator would answer it with its smallest reversible reading, and the task stops it for the human | one more status for plan-task |
| The orchestrator tries the sources first, then opens the blocked request with no retry and no branch reset, on the model of a question about a test | the retry on a stronger class that a slice's `blocked` otherwise gets — the task says the cycle stops | a retry that might have found a part is not made |
| The blocked request uses the variant of a foundation-step question, widened by name | a variant of its own | its lower part may need more than "as an ordinary request" for unfinished code |
| The stop's three ways stand in WAY-365 and are repeated in the change and plan skills | only a pointer to WAY-365 — a product's agent does not read the-way's log for a method | three places to change together |
| The loop2 example names no file, only what the cut did | file names of a private product in a public repository | a reader cannot look the cut up |
| *Good* and *Bad* say "passes on" for re-export | "re-exports" in the examples; the body text beside them uses "re-exports" | two words for one thing in one section |

## Reaches beyond the dispatch

- `elements/decisions/skill/SKILL.md`, `read.md`, `decide_entry.md`, `elements/decisions/template.md`, `elements/common/way_of_working.md`, `elements/common/rules.md` — to write the entry as the element's skill gives.
- WAY-227, through `elements/common/decision_index.py` — whether a blocked draft request is the right stop.
- `task-cycle/skill/SKILL.md`, `request_template.md`, `correction.md`, `planning.md` — the route of the `blocked` status; the three changed ones read whole.
- `task-cycle/change/slice.md`, `fix.md`, `task-cycle/review/whole_change.md` (lines 40-70) — other places stating what a change agent or a review does about size.

## Working copies

`.runs/author/` held edit scripts and a decision index; removed. No worktree or clone was made.

## Other places that state what changed

Searched: `WAY-365`, "over the/its threshold", "move of a part", "moves a part", "room is made", "threshold", "rule of size", "re-export", "imports", "cut", "split", "divided", "missing fact or permission", "blocked", "question the foundation step leaves", the status lists of `make-change` and `plan-task`; then the changed files of the orchestrator read whole.

Changed:

- `task-cycle/change/SKILL.md`: the move paragraphs, section 1; the sentence on what `blocked` is for, end of section 6.
- `task-cycle/plan/SKILL.md`: the bullet on the threshold, section 3; the status list, section 5.
- `guidelines/coding.md`: "Size of a function and a file".
- `task-cycle/skill/SKILL.md`: the list of early stops at the head; the status list of `plan-task`; the paragraph on `blocked`; step 9, sub-step 4; "The record before it is committed", the list of commits of the record.
- `task-cycle/skill/correction.md`: the input of a correction of a blocked request; the list of requests not waited for.
- `task-cycle/skill/request_template.md`: the opening list of who reads it; item kind 2; the table of variants.

Left as they are, still true: WAY-385 (its two references to WAY-365, one in *Verification*, one in *Rationale*); `elements/decisions/template.md` and WAY-05 (the stop of a sentence, another matter); `task-cycle/record_template.md`; `task-cycle/skill/planning.md`, step 8, which lists planner returns not exhaustively and leaves `blocked` to the paragraph of `SKILL.md`; `product-guidelines/coding/template.md` and `settle.md`, which state the price of a size rule and no move.

Named only: `task-cycle/review/SKILL.md` and `whole_change.md` (Concern 1).

Repeats of code: the change takes over no code. The cut conditions stand in prose in WAY-365, the change skill, the plan skill and the guidelines, as the task's four items ask.

## Unread material

- none

## Searches not found or unclear

- `python -B task-cycle/private_paths_check.py` was run with no argument and needs a TARGET; no record copy or request file exists at the author's stage to give it.
