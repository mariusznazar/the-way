# Findings of the review of the whole change (e964a999), in the reviewer's words

The blocking finding first, then the Minor findings within the task.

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
