FAIL e964a999480b738caf9dd2e5be443209fa683626

# Review of the whole change

Range 829b05d3f1cfefe7d5989f0adc33475828d86b9a..e964a999480b738caf9dd2e5be443209fa683626, one author, no plan, no spec.

## Critical

none

## Important

1. **Contradictions between sources are kept from the human, which neither WAY-155 nor the task says.**
   - Place: `project-level/lead/conversation_template.md:130-132` (field *Searched*), `project-level/lead/skill/SKILL.md:165-166`, `project-level/task/skill/orchestrated_mode.md:23-25`.
   - What is wrong: the change puts two things into the field *Searched*: where the refiner looked for an answer, and "each contradiction between sources with both passages". It then says of the whole field "never shown to the human", and the project orchestrator is told "Show the human nothing of the field *Searched*". WAY-155 hides only the first: the refiner "says with each where it looked for an answer, which the project orchestrator and the critic read and the human is not shown"; the contradictions stand in the next sentence, which has the refiner record them and the critic verify them, with no word on hiding them. The task says the same: "Przy każdym pytaniu podaje też, gdzie szukał odpowiedzi. [...] człowiekowi się tego nie pokazuje", its settled question asks only whether the human sees where the refiner looked, and row 8 has the contradictions recorded and verified only.
   - Why it matters: in a round of one task, two approved documents that say different things about the product are a main reason to ask the human. No instruction tells the refiner to put the contradiction into *Human question* as well, and the orchestrator, who reads it in *Searched*, is forbidden to show it. The human can then choose without knowing that the choice goes against one of two documents. The files restate the entry more broadly than it stands (WAY-263).
   - Evidence: the three passages above read against the second paragraph of WAY-155. A search for `Searched` over `project-level`, `elements` and `task-cycle` finds no passage that brings a recorded contradiction to the human.
   - A fix: limit the ban to where the refiner looked, and have a contradiction that bears on a question stand in the question to the human, or in a field without the ban.
   - Contradiction: yes — WAY-155, and the task's settled question "Czy człowiek widzi przy pytaniu, gdzie agent doprecyzowujący szukał odpowiedzi?"

## Minor

1. **"The same rule" points at no clear rule.** `project-level/lead/skill/SKILL.md:159-160`: "Check the same rule for a required-behavior answer the refiner closed by a quotation." The sentences just before speak of a complete question and of a passed-over source; the rule meant, that a required-behavior answer is a sourced document quotation and never code or inference, stands several sentences earlier, among the duties for a round with an answering agent. A reader can take it for the check of completeness. Name the rule in the sentence. Within the task.
2. **The sentence on the-way splits the rule on a leaving slice.** `task-cycle/plan/SKILL.md:214-216`: "In the-way itself no slice has a walk, and a plan leaves none to a later slice (WAY-437)." stands between the rule on when a slice leaves its walk and "The *Goal* of the leaving slice names...", so "the leaving slice" follows a sentence that says there is none. Move it to the end of the item. Within the task.

## Coverage of the task

- *To do* 1: met. WAY-406, the walkthrough, the author's skill, the look check, the correction, the review and the request template agree. The rule on an unseen conflict change stands in item 4 of the request template and `correction.md` only points to it. The audit condition left the binding sentences and its reason stands in *Rationale*.
- *To do* 2: met. WAY-437 is a decision of its own, narrows WAY-406 and binds the-way alone. Each exemption in the files is worded "In the-way itself" or "in the-way", so a product finds none to apply to itself.
- *To do* 3: met except for Important 1.
- *To do* 4: met in WAY-34, `installation/README.md` and `README.md`.
- *Settlements to record*: rows 1-9 are each written in the entry their column names. Row 9 stands in *Rationale*, as the row asks.
- Acceptance criteria 1 and 2: met by my own search (below). Criterion 3 concerns the time before the cycle; I did not judge it.
- The author's own-work check fits a weak place of the change and its search holds when repeated. It would not have caught Important 1.
- Walk: the-way has none, no script changed, and the report says so. That is complete under WAY-437.
- No invariant test changed. No reserved choice is taken.

## Declined to judge

- WAY-407 and WAY-408 still name only "the author or the executor": the task lists both as touched and not changed, and WAY-406 brings the agent of a correction under the author's method.

## Parts neither checked nor named

none — *Verification* of WAY-34, WAY-154, WAY-155, WAY-406 and WAY-437 each says that no invariant and no test checks any part of the decision. The one example altered, in WAY-34, was replaced by one that holds the new sentence.

## Structure

No code changed. `python -B task-cycle/change_file_sizes.py` on the range: 15 files, all Markdown, +174 lines in all, the largest `foundations/decisions.md` (13198 to 13291). The test of the rule of size covers scripts only, so I did not run it on the base and the head: no `.py` file is in the range.

## Checks

| Check | Result |
|---|---|
| `python -B elements/common/foundation_check.py` | 0 errors, exit 0 |
| `python -B instruction-files/check_instructions.py` | 0 error, 0 warn, 6 info, exit 0 |
| `python -B task-cycle/change_file_sizes.py 829b05d3f1cfefe7d5989f0adc33475828d86b9a e964a999` | exit 0 |
| `python -B -m pytest -q -p no:cacheprovider elements/common instruction-files task-cycle/test_request_check.py agent-instructions` | 573 passed, 5 skipped, 192 subtests passed, 158 s; output read through `tail`, so the exit code was not captured; I did not read why 5 were skipped |
| `git diff --check` on the range | no output |
| Added lines with an em or en dash, by `git diff -U0` and `grep` | 4 lines: 3 old sentences broken anew and the heading form of WAY-437 |
| Search of the tracked files other than the decision log and scripts for the walk, the answering agent and the move of the pin | no remaining exemption of a correction in a product, no unconditional order to run the answering agent, no remaining ban on a move for one change |
| Comparison by hand of each changed passage with the task and with WAY-34, 154, 155, 406, 437 | the findings above |

Not run: the gate, as the handoff sets. No check ran longer than 15 minutes.

## Reach beyond the dispatch

- `task-cycle/review/fix.md`, `task-cycle/change/fix.md`: whether the review of a correction reaches the walk and the fix stays out of it.
- `task-cycle/skill/SKILL.md`, steps 12-13 and the renumbering: how a merge of the target branch reaches the request.
- `elements/common/way_of_working.md`, "How a skill asks" and "Reading the foundation"; `product-guidelines/reading.md`: the method of the selection and the form of a question.

## Working copies

`.runs/review-whole/` of the worktree held the index of decisions, the list of sections and a copy of the base decision log. I removed the directory. I made no worktree and no clone.

## Unread material

I read whole 17 of the 208 decisions of my index: WAY-05, 34, 113, 114, 154, 155, 164, 287, 289, 406, 407, 408, 419, 426, 427, 430 and 437. I read the index itself whole: 69 decisions with their binding sentences and 139 by their question alone. No decision that bears on the change stayed unread to my knowledge.

- Guidelines: `guidelines/prose.md` read whole. `guidelines/coding.md`, its kinds and `guidelines/testing.md` not read, since the range changes no code and no test.
- Invariants: read by a search that cut long sentences short, so the longest were not read to their end.
- Glossary: read by its headings and a search only; the change writes no entry.
- Part map: the entries from `decisions` to `product-guidelines` read; the later entries on surfaces read in part.

## Searches not found or unclear

none
