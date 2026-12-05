# Findings of the review of correction 1 (task cycle `long-check-alarm`)

Reviewed head `f502cffcd0619c207629e92eec295a52e91b1f59`; report's first line `FAIL f502cffcd0619c207629e92eec295a52e91b1f59`.
The findings, in the reviewer's words, follow.

### Critical

none

### Important

1. **WAY-160's binding sentence now extends "wherever it speaks of that run" to a run none of whose
   checks started, which the remark did not ask for, the author's stated meaning does not hold and
   the instructions do not carry out.** (within the task)

   Place: `foundations/decisions.md:2991-2994`, against `task-cycle/skill/SKILL.md:775-778`,
   `task-cycle/skill/request_template.md:254-256` and `:513-516`, and the meaning the correction
   report gives for the request.

   The sentence as reworded: "the description says that the gate ran on the cycle's own system and,
   wherever it speaks of that run, that CI did not answer or, where a check that started has not
   ended, that CI gave no result in those 30 minutes and how long each such check had run". The
   clause "wherever it speaks of that run" stands before the disjunction, so it governs both
   alternatives: for a run that never started, or stood in a queue, or whose host did not answer,
   the description must now say "CI did not answer" in every place that speaks of that run, an item
   4 of *For you to decide* among them. Before the correction the sentence asked only that "the
   description says that CI did not answer", which *Checks* alone meets.

   The files do not do what the new sentence requires for that case:
   - step 12 (`task-cycle/skill/SKILL.md:775`) has the orchestrator "write into *Checks* that the
     gate ran on your own system and that CI did not answer", and gives "in the same words wherever
     the description speaks of that run" only for the started case;
   - the request template's item 4 (`request_template.md:254-256`) gives words only for "a check of
     CI that had started and gave no result", and its *Checks* paragraph (`:513-516`) gives the one
     sentence of *Checks*;
   - the README (`agent-instructions/README.md:123-126`) says only "say in the description".

   The author's own account says the plain case is unchanged: the report's meaning for the request,
   "of a check that had started and not ended it says that CI gave no result in those 30 minutes and
   how long the check had run, the same wherever it speaks of that run, and not that CI did not
   answer", and "A run that does not start, stands in a queue or whose host does not answer keeps
   'CI did not answer' … I judge that the change goes no further than the remark". The meaning the
   human is to accept at the merge (WAY-114) is therefore narrower than the binding text, and the
   report's claim that the change reaches only the case the remark speaks of is false of the
   sentence's grammar.

   Why it matters: a later reviewer compares a cycle with WAY-160's binding sentence; a cycle that
   follows step 12 and the template exactly — *Checks* says "CI did not answer", an item 4 names the
   never-started check as not run without those words — reads as a violation of WAY-160, while
   step 12 reads as complying. That is the change's files restating the entry it changes more
   narrowly, and an entry that changes the meaning of an approved decision beyond what the remark
   carries without the question WAY-114 and WAY-30 ask for. The pair of examples matches the narrow
   reading (its complying plain case speaks only of "the description says that CI did not answer"),
   so the binding sentence also says more than its own examples. Graded Important by the paragraph
   on WAY-263 of section 3 of the method.

   Evidence: the lines quoted above; `git diff --word-diff 9ab95ff9..f502cffc -- foundations/decisions.md`
   shows `[-CI did not answer and that-]` removed and `{+system and, wherever it speaks of that run,
   that CI did not answer or, where a check+}` added, the clause placed before both alternatives.

   A fix of one phrase either way: move the clause into the second alternative ("… that CI did not
   answer or, where a check that started has not ended, that CI gave no result in those 30 minutes
   and how long each such check had run, wherever it speaks of that run"), which is what the report
   says was meant; or keep it and have step 12 and the template say the same of the plain case.

   Contradiction: yes — WAY-160 (the binding sentence the change itself rewrites, against step 12
   and the request template), and WAY-114 (an approved decision's meaning changed beyond the
   remark without a question).

### Minor

none
