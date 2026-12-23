FAIL d4f8ec41e025d0eba94a02ade7543017a051ac08

Review of the whole change, `d4770acb..d4f8ec41`. One author without a plan, so no finding comes from a slice.

## Findings

### Critical

none

### Important

1. **Three skill files still propose the human's preferred tool without the condition that this change writes into WAY-251.**
   - Place: `product-guidelines/coding/starting_set.md:8-9`, `product-guidelines/styleguide/starting_rules.md:10-11`, `product-guidelines/testing/starting_set.md:9-10`; against WAY-251 (`foundations/decisions.md:10941`) and the three `new_tools.md`.
   - What is wrong: each of the three files says "A tool the human prefers is the one proposed, and no other is offered in its place." The change makes WAY-251 say that the preferred tool remains the proposal "where it reaches the goal (WAY-113)", and makes `new_tools.md` say "Keep the human's preferred tool as the recommendation where it reaches the goal." The three files restate the rule more broadly, without the condition.
   - Why it matters: an agent of a guidelines skill reads the starting file at step 2, before `new_tools.md`. For a preferred tool that does not reach the goal it is told to propose it and to offer nothing else, and two steps later it is told not to recommend it. This is the kind of contradiction the task removes, and the answer to "Czy narzędzie, które woli człowiek, jest rekomendacją, gdy nie osiąga celu?" is "nie". WAY-263 grades it Important.
   - Evidence: `git grep -nE 'human prefers|other is offered|preferred' -- '*.md'` lists the three passages. The author's report says that its search for "preferred tool" and for a preference with a proposal found only the three `new_tools.md` and WAY-251; the wording "A tool the human prefers is the one proposed" escaped it.
   - Contradiction: yes — WAY-251, WAY-113 and the answer under *Questions to settle* on the tool the human prefers

2. **WAY-114 now collides with WAY-287, and no precedence is recorded.**
   - Place: `foundations/decisions.md`, WAY-114, last binding sentence; WAY-287, first binding paragraph (`foundations/decisions.md:8774`).
   - What is wrong: the new sentence of WAY-114 says that an entry no row and no projected entry carries, altered only by naming an unchecked part or by removing the description of its tests, "takes no item in the section for the human's decisions". WAY-287 says that the same section holds "the foundation entries the human did not see at the task document", with no exception. Such an entry is one the human did not see there, so the two decisions give opposite answers. *Relations* of WAY-114 reads `none`, and its sentence names no area in which it prevails over WAY-287. Before the change the two decisions agreed.
   - Why it matters: WAY-25 has the decision that prevails name the other as `narrows` and state the area. Without it an agent that meets both has to stop and ask, and an agent that reads WAY-287 alone shows the human those entries again. That is the harm *To do* 17 describes for WAY-114. *To do* 17 gives the outcome, so the change can record the precedence itself, with the passage quoted in the request.
   - Evidence: the two sentences quoted above; the `- **Relations:** none` line of WAY-114. The author's report says "no new collision between decisions that I saw beyond the concern above".
   - Contradiction: yes — WAY-25, WAY-287

### Minor

3. **The exclusion in WAY-30 reaches further than the settlement.** Place: `foundations/decisions.md`, WAY-30, second paragraph, last sentence, and *Rationale*, "so both keep the approval". "This does not reach a change after which a part of a binding sentence loses its only check" applies to the whole paragraph, so also to removing the identifier of an invariant, which needed no approval before this change. Row 8 and *To do* 16 set the condition only on the removal of a description of tests and on naming a part unchecked, and say that what holds today stays for the rest. For the removal of an identifier the approval is therefore new, not kept. It is Minor because the loss of an only check blocks in the review anyway (WAY-419). Tie the exclusion to the two new kinds of change. Within the task.

4. **Kind 19 does not say what the answer "change the goal" runs, and no variant row covers a request blocked on the goal.** Place: `task-cycle/skill/request_template.md:321-325`; the table of variants near line 618; `task-cycle/skill/correction.md:114-126`. The template says that what "do it in this request" runs "for each kind of item stands under that kind below and in `correction.md`". Kinds 4, 8, 9, 14 and 16 have such a line and kind 19 has none, so the writer of the description falls back on the general sentence of `correction.md`. The table of variants has a row for every other question of kind 2 that has a cause of its own. Within the task.

5. **WAY-251 has no `unknown` line in *Rejected* for the condition the cycle wrote on its own.** Place: `foundations/decisions.md`, WAY-251, *Rejected*. WAY-428 has a sentence the cycle writes on its own add a line saying that what was weighed for it is `unknown`; the change does this in WAY-113, WAY-114, WAY-174 and WAY-300. The *Rationale* of WAY-251 gives no reason for the condition either: it still says only that "research informs its use rather than replacing it". A departure of form, so Minor (WAY-364). Within the task.

6. **"An agent compares a work with it" is not correct English.** Place: `foundations/decisions.md`, *Verification* of WAY-114, WAY-138 and WAY-251. The earlier text read "compares the work with the decision". Write "the work". Within the task.

7. **The identifier WAY-138 stands twice in one passage, and "leads that" lost what it points to.** Place: `project-level/definition_template.md:261-266`. "(WAY-138)" ends two neighbouring sentences that the same decision carries, against the rule "The identifier of a decision" of `guidelines/prose.md`. "`settle-technology` leads that." followed the sentence on the tests and now follows the sentence on a choice with no recommendation. The same repetition stands in `project-level/task/skill/find_settlements.md`, where "(WAY-134)" closes the sentence before the new passage and then the passage itself. Within the task.

## The task, item by item

| Item | Result |
|---|---|
| 1 | met: WAY-361 (binding, pair, *Rationale*), `whole_change.md` |
| 2 | met, the wording word for word: WAY-113, `way_of_working.md`, kind 19 and kind 2; see finding 4 |
| 3 | met: `task-cycle/review/SKILL.md`, `product-guidelines/reading.md` |
| 4 | met |
| 5 | met: WAY-300, `SKILL.md` step 13, `long_checks.md` |
| 6 | met: both skill files, and the words in WAY-100, WAY-134, the decisions template and `task_variant.md`; no old wording left |
| 7 | met; `elements/invariants/examples.md` still agrees |
| 8 | met in one sentence; WAY-229 unchanged |
| 9 | met: the *Scope* of WAY-27, WAY-100 and WAY-102 is identical to that of WAY-09; WAY-34 unchanged |
| 10 | met |
| 11 | met; the same sentence under "Tests without value" stands |
| 12 | met: WAY-174, `coding/SKILL.md` |
| 13 | met in the three `new_tools.md`, which are identical; finding 1 for the files beside them |
| 14 | met: `SKILL.md`, WAY-403 *Rationale* |
| 15 | met: `settle.md` steps 5 and 6, WAY-138 with its pair, *Rationale* and *Rejected* |
| 16 | met, with finding 3 |
| 17 | met in WAY-114, in agreement with `foundation_step.md`; finding 2 |

- Rows of *Settlements to record*: rows 1 to 7, 9 and 10 stand with their meaning; row 8 with finding 3.
- Changes outside the places the task names: WAY-251, `project-level/definition_template.md`, `project-level/task/template.md`, kind 2 of the request template, and the precedence of WAY-113 over WAY-123. Each follows from a settlement of the task and none adds another rule. The precedence rests on *To do* 13 and 15 and row 7, which give its outcome (WAY-25).
- Changed invariant tests: none. The sentence of the invariant `return-step-record`, whose method is review, changed as row 5 gives.
- Reserved choice: none. Trust boundary and irreversible operation: none touched.
- The author's own-work check fits the word limit of WAY-134 and would catch it exceeded. It does not reach the weakest place of the change, the other places that state an altered rule (finding 1).
- The author's statement that no walk is due and that no script changed is right.

## Structure

The change touches only Markdown files (22, all modified), none of which the rule of size covers, so I did not run the test of that rule (WAY-361). The largest growth is `project-level/technology/settle.md`, 85 to 95 lines, and `foundations/decisions.md`, 13291 to 13359. No code was moved, repeated or left without a user, and no comment changed.

## Declined to judge

- What the technology step does once the human changes the goal of a choice with no recommendation, such as whether research starts again: outside the task, which settles only that the human may change it.
- The rough reading of "or, in its cycle, in the request, through a blocked draft request" in WAY-113: the task gives this wording word for word.

## Parts neither checked nor named:

none. For WAY-30, 100, 113, 114, 134, 138, 174, 251 and 361 *Verification* says that no invariant and no test checks any part, and a search finds no line `decision:` naming them. For WAY-300 I opened the tests with a line `decision:`: they hold the count, the nearest tag, the start of history, the merges left out and the threshold, which the removed clause `tests:` described, and *Verification* names the rest as unchecked. No part lost a test or a pair that the base gave it.

## Checks

- `git rev-parse HEAD`: `d4f8ec41`, the head given; the worktree was clean before and after.
- `python -B instruction-files/check_instructions.py`: exit 0, `0 error, 0 warn, 6 info`.
- `python -B elements/common/foundation_check.py`: exit 0, `0 errors`.
- `python -B task-cycle/change_file_sizes.py d4770acb d4f8ec41`: 22 files modified, +114 lines.
- `python -B gate/run_tests.py task-cycle`: exit 0, 649 tests, 2 skipped, 157 s.
- `python -B gate/run_tests.py project-level`: exit 0, 331 tests, 152 s.
- `python -B gate/run_tests.py product-guidelines`: exit 0, 14 tests.
- `python -B gate/run_tests.py agent-instructions`: exit 0, 53 tests.
- `python -B gate/run_tests.py elements/part-map`: exit 0, 40 tests.
- `cmp` of the three `new_tools.md`: identical. Checksums of *Scope* of WAY-09, 27, 100 and 102: equal.
- Manual: the added lines read against each rule of `guidelines/prose.md`; the dashes I saw in them stand in sentences the change kept or wrapped anew, or in list forms the entry already had.
- Manual: searches for the old wordings and for other places that state each altered rule ("leaves out", "preferred", "human prefers", "you choose", "backlog", "one after the other", "cheaper than", "change of code", the goal).
- Unverified: `python -B gate/run_tests.py elements/common`. I stopped my run after 110 seconds with no result, so the only word on it is the author's report (exit 0, 329 tests).
- Not run: the whole gate, which the handoff leaves to CI. No check ran longer than 15 minutes.

## Reaches beyond the dispatch

none: this review selects its own reading.

## Working copies

`.runs/review-whole/` held the index of the selection, extracts of decisions and a small script that printed entries. No worktree or clone was made. The directory was removed.

## Unread material:

- 28 of the 91 decisions of the index of my selection were read whole: WAY-11, 25, 27, 30, 34, 44, 100, 102, 113, 114, 123, 134, 138, 140, 150, 168, 174, 213, 227, 229, 251, 287, 300, 361, 402, 403, 419 and 434. I read the index itself whole, and ran through the questions of the 157 decisions outside its sections.
- Decisions that bear on the change and stayed unread: none.
- Guideline files not read whole: none. `guidelines/coding.md`, `guidelines/testing.md` and `guidelines/prose.md` were read whole; the files of the kinds of code do not match the change, since no code changed.
- The invariants were read as their sentence, method and part, without *Rests on* and *Derives from*, and one long sentence (`skill-entry-points`) was cut.

## Searches not found or unclear:

- WAY-30: the task says that for a change after which a part loses its only check "obowiązuje to, co dziś". It does not say what holds today for the removal of an invariant's identifier with that effect, which WAY-30 let pass without approval (finding 3).
