# Findings of the review of the whole change (d4770acb..d4f8ec41), in the reviewer's words

Blocking findings first, then the Minor findings within the task.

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

