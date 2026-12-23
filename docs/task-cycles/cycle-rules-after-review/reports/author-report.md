# Author report - the whole change

## Status

done

## Commits and files

Commits `64b60807` "Change four rules after the review of the foundation" and `e964a999` "Name the request group of the unseen conflict change in WAY-406" (one sentence of `foundations/decisions.md`, 4 lines added and 3 removed; the counts below are of the first commit). Not pushed, no request.

| File | Added | Removed |
|---|---|---|
| README.md | 1 | 1 |
| foundations/decisions.md | 142 | 49 |
| installation/README.md | 5 | 5 |
| project-level/lead/answering.md | 4 | 0 |
| project-level/lead/conversation_template.md | 15 | 6 |
| project-level/lead/skill/SKILL.md | 44 | 32 |
| project-level/task/skill/orchestrated_mode.md | 14 | 7 |
| task-cycle/change/SKILL.md | 15 | 9 |
| task-cycle/change/ui_check.md | 2 | 1 |
| task-cycle/change/walkthrough.md | 22 | 6 |
| task-cycle/plan/SKILL.md | 6 | 5 |
| task-cycle/review/SKILL.md | 9 | 4 |
| task-cycle/skill/correction.md | 7 | 1 |
| task-cycle/skill/planning.md | 2 | 1 |
| task-cycle/skill/request_template.md | 53 | 40 |

## Foundation entries

For each entry: meaning in English, meaning in the task document's language (Polish), mark.

- **WAY-34** - `row 5`. EN: A product may also move its pin in a step of its own for one change of the-way, when the human wants it. PL: Produkt może podnieść wersję the way osobnym krokiem także po jednej zmianie, gdy człowiek tak chce.
- **WAY-154** - `row 3`. EN: The answering agent takes part in the conversation turns only where the round runs one. PL: Agent szukający odpowiedzi bierze udział w wymianie wtedy, gdy runda go ma.
- **WAY-155** - `the cycle's` (rows 3, 4, 8, 9, and details of *To do* 3 that no row holds, such as the orchestrator's completeness check and its return of a failing question to the refiner). EN: The answering agent runs only from the moment a round has more than one task; in a round of one task the refiner writes, sources and checks the questions, the critic verifies them and the orchestrator checks completeness. PL: Agent szukający odpowiedzi biegnie dopiero w rundzie z więcej niż jednym zadaniem; przy jednym zadaniu pytania pisze i sprawdza agent doprecyzowujący, krytyk je weryfikuje, a sesja prowadząca sprawdza kompletność.
- **WAY-406** - `the cycle's` (rows 1, 6, 7, and details of *To do* 1 that no row holds, such as the report sentence where no behaviour changes, the merge-only correction and the exception for a part a case of the correction's walk checked). EN: A correction for the human's remarks that changes visible behaviour walks through the changed part; a merge of the target branch asks for no walk and the request says what nobody saw; the condition that moved the walk to a stage of its own is gone from the binding sentences. PL: Poprawka po uwagach człowieka zmieniająca widoczne zachowanie przechodzi przez zmienioną część; scalenie nie wymaga przejścia, a prośba mówi, czego nikt nie obejrzał; warunek o osobnym etapie znika z wiążących zdań.
- **WAY-437** (new, section "The work of a cycle's agents") - `the cycle's` (row 2, plus an added pair of examples). EN: the-way has no walk; a script that reads records is run once on a real record. PL: W the way nie ma przejścia; skrypt czytający zapisy uruchamia się raz na prawdziwym zapisie.

WAY-437's added pair, word for word:

- complies: the author of a change to what a script prints when it counts the records of cycles runs it once on a real record, reports the result and one sentence that the-way has no walk, and the request names no walk;
- violates: the author of a change to a script of the-way draws up a table of cases, marks a trial of a command by hand as unchecked or puts a question about it before the human.

In WAY-34, one existing violating example became untrue and is corrected ("a product moves its pin after every change of the-way"). No other example changed. *Verification* of WAY-34, 154, 155 and 406 now opens with the statement of what is unchecked, in the form of #183; none of them held a description of tests.

## Checks

| Command | Exit |
|---|---|
| `python -B elements/common/foundation_check.py --skip-test-citations` | 0 |
| `python -B elements/common/foundation_check.py` | 0 (0 errors) |
| `python -B instruction-files/check_instructions.py` | 0 (0 error, 0 warn, 6 info) |
| `python -B -m pytest -q -p no:cacheprovider elements/common instruction-files task-cycle/test_request_check.py agent-instructions/test_skill_entry_points.py task-cycle/test_tracked_files_private_paths.py` | 0 (538 passed, 5 skipped, 149 subtests; 150 s; I did not read why the 5 were skipped) |
| the dash command of `guidelines/prose.md`, run on the staged diff | remaining hits are old sentences that were only re-broken, and the heading of WAY-437 |

After the second commit only `python -B elements/common/foundation_check.py` was run again (exit 0).

Not run: the gate (`gate/run_tests.py`), as the handoff sets. No test was written: the change is prose, and no script changed.

## Own-work check

Requirement most likely unmet: acceptance criterion 1 and 2 (no instruction still exempts a correction for the human's remarks from the walk, or orders the answering agent in a one-task round). Check: a whitespace-tolerant search over all tracked files for "report no walk", "correction ... no walk", "does not repeat the walk", "author or (the) executor", "answering agent", "round answerer", "audit of the process shows", "not after every change". It showed no remaining exemption and no unconditional order to run the agent. The remaining "no walk" sentences concern the fix of a review's findings, a correction of the look alone, a merge-only correction and the-way.

## Walk

This change alters no behaviour a user sees in a running product: it changes only texts that instruct agents. the-way has no walk. No script that reads records changed.

## Other places that state what changed

Searched: "walk through", "the walk", "walkthrough"; "answering agent", "answering.md", "answerer", "answer review", "canonical", "quotation answer"; "several changes", "after every change", "moves the pin", "pin move", "step of its own"; "audit of the process shows".

Changed beyond the task's list of places:

- `task-cycle/change/SKILL.md`: the row of the correction in the table of section 1, and the report bullet of section 6.
- `task-cycle/review/SKILL.md`: the walk bullet covers the agent of a correction and the-way.
- `task-cycle/skill/request_template.md`: "What you will see" (walk cases and verdicts), kind 8 and "Findings outside the task's scope" now name the agent of a correction.
- `project-level/lead/conversation_template.md`: a new field *Searched* in the question form, and *Round conversations* keeps removed conversations listed.

Left as they are:

- WAY-407 and WAY-408 (`foundations/decisions.md`) speak of "the author or the executor". The agent of a correction is reached through WAY-406, "by the author's method ... as the author does". The task lists both as touched, not changed.
- `task-cycle/skill/SKILL.md` step 12: no pointer to the merge rule. The rule stands in item 4 of the request template, and the task allows the pointer at most.
- `product-guidelines/*/orchestrated_mode.md`: they defer to the routing of `lead-project` and name no answering agent.
- `project-level/lead/skill/technology_run.md` and the "answerer marked another member's request canonical" sentence in `orchestrated_mode.md`: they concern rounds of several tasks only.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| The field *Searched* in the conversation form holds where the refiner looked and the contradictions between sources | putting them in the turn's *Sources checked* line | one field to move |
| A removed conversation stays listed in *Round conversations*, so the count of tasks survives an acceptance and a new session | a separate header field for "the round had more than one task" | the answering agent stops after an acceptance |
| The writer of the request judges from the merge's conflicts and reports whether a conflict changed what a user sees | a new duty of the merging agent to report it | the item is missed in a request |
| WAY-155 and WAY-406 marked `the cycle's` | `row <n>` | the human reads two more entries |
| *Rejected* of WAY-406 says that what else was weighed for the walk of a correction is unknown (row 1 keeps no way) | `no cost to the product known` | one sentence |
| The measurement behind point 3 stands in the *Rationale* of WAY-155 as the product's own, with its numbers | no number | one sentence |
| The prices of the-way's decision (WAY-437 *Rationale*) name the accepted weak point: a misleading printout can pass | leave it out | one sentence |

## Reach beyond the dispatch

- `elements/decisions/skill/read.md`, `decide_entry.md` and `elements/common/rules.md`: the decision skill names them.
- `project-level/lead/skill/technology_run.md`, `task-cycle/skill/planning.md`, `task-cycle/plan/SKILL.md`, `task-cycle/review/whole_change.md`, `task-cycle/change/fix.md`, `task-cycle/record_template.md` (by search): places that state what changed.
- WAY-437 takes the next free number; `git fetch` showed no new commit on `origin/foundations`.

## Working copies

My helper scripts, saved diffs, check outputs and the decision index stood in `.runs/author/` of the worktree. I removed all of them after writing this report. I made no worktree and no clone.

## Unread material

- The index of the selected decisions (206 decisions of the parts task-cycle, project-level, installation and decisions; 219534 bytes): I read only its first 3000 characters. In its place I searched the whole log by the words of the change, and, after the first commit, the binding sentences for the request items the change touches, which led to WAY-287 and WAY-289, both then read. A collision that no such word shows may be left.
- Every foundation entry the handoff names was read whole. WAY-113, WAY-407, WAY-408 and WAY-430 reached me truncated at first and I read them whole only after the first commit.
- Changed files read only in the changed passage and around it: `installation/README.md`, `README.md`, `task-cycle/plan/SKILL.md`, `task-cycle/skill/planning.md`, `task-cycle/review/SKILL.md`. The other changed files were read whole, `foundations/decisions.md` excepted (by entry).

## Searches not found or unclear

none

## Problems observed

- A first version of my rewrap helper merged `*Rejected:*` lines into the paragraph above; the foundation check reported it and I applied the edits again from a clean tree.
