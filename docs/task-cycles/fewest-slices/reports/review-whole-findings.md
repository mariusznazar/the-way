# Findings for the fix — Minor findings of the review of the whole change

In the words of the reviewer.

## Minor

1. `foundations/decisions.md:7421` (WAY-440, second paragraph) and `task-cycle/plan/SKILL.md`,
   section 3, "Do not join", second item: "such as joining the main branch with another task". The
   task says "dołączenie gałęzi głównej z innym zadaniem": the main branch, which holds another
   task's change by then, is merged into the task's branch. The English says that the main branch is
   joined with a task. In the same passages "join" is the word for making two slices one, so the
   example is hard to read. The rule itself, "something has to happen that no slice does", stays
   clear, hence Minor. Proposed words: "such as merging the main branch with another task's change
   into the task's branch, or an action of a human".
2. `foundations/decisions.md`, WAY-136, *Rejected*, "the time they would save is small beside the
   whole cycle": the task gives no such judgment, and the figures in the same sentence give about a
   fifth of the cycle (2:42 of 12:48, 2:41 of 13:25, 1:40 of 7:37). A reader can doubt that this is
   small. The conditions of the measurement stand beside it and no general bound is given, so WAY-05
   is met. Proposed: say that the time saved is at most what the measurement gives, before the cost
   of merging, and leave out "small".
3. `task-cycle/plan/SKILL.md`, section 3, first new item: "(WAY-440)" stands after the first sentence,
   while the decision carries the rest of the item and the list "Do not join" too. The rule "The
   identifier of a decision" of `guidelines/prose.md` puts it at the end of the passage. No reader is
   led to a wrong act by it.

