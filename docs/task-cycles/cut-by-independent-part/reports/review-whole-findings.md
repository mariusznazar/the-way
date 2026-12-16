# Findings for the fix of the whole-change review

Copied in the reviewer's words from `reports/review-whole-report.md`: the blocking finding, then the Minor findings within the task.

## Blocking findings

### Important

1. **The blocked request of a move question takes the variant of a foundation-step question, which
   leaves out the stages not run and gives the lower part of an ordinary request to code no review
   has judged** — `task-cycle/skill/request_template.md:601`, with
   `task-cycle/skill/SKILL.md:344-353` and `task-cycle/change/SKILL.md:114-118`.

   What is wrong: the change gives the stop of WAY-365 its route by widening the row "A question from
   the foundation step" to "A question from the foundation step, or of a move where no part can be
   split off (WAY-365)". That row puts under *For you to decide* only "in *Needed from you*, the
   question as kind 2 gives it" and gives the lower part "as an ordinary request". A foundation-step
   question comes before any code. A move question does not: the one author and a slice's executor
   "commit what you have and return the status `blocked`" (`task-cycle/change/SKILL.md:114`), the
   orchestrator opens the request "as the paragraph above gives for a question about a test, the
   branch not reset" (`task-cycle/skill/SKILL.md:351-352`), so the request carries the agent's
   commits, which no review has judged, and the stages not run — the review of the whole change, the
   return step, the reconciliation, the slices not made. That is the situation of the row for a
   question about a test (`request_template.md:602`), whose *For you to decide* names the stages not
   run and whose lower part gives **Route** with "the agent's report and its commits, which no review
   has judged", *Technical changes* "the code made so far", *Checks* "each stage not run with why" and
   *How to merge* "do not merge, answer the question". Under the row the change chose, *How to
   merge* is the ordinary one (`request_template.md:483`, "A merge that keeps the commits, …"), and
   the template, which is what the orchestrator writes the description from, gives no place to the
   stages that `SKILL.md:338-340` says are named as not run. Two texts the orchestrator follows at
   once disagree, and the one that shapes the description is the wrong one.

   Why it matters: the human meets the stop the task requires (row 1 of *Settlements to record*:
   "cykl zatrzymuje się pytaniem w prośbie `blocked`") on a request whose description tells how to
   merge partial, unreviewed code and does not say which stages did not run. The author saw the risk
   (Choices, row 4: "its lower part may need more than 'as an ordinary request' for unfinished code")
   and left it.

   Evidence: the two rows side by side, `request_template.md:601` and `:602`; the instruction
   "the description in the variant of the template for the question of a move",
   `task-cycle/skill/SKILL.md:352-353`; the requirement of WAY-287 quoted below. Fix: give the move
   question a row of its own, or join it to the row of a question about a test, with the stages not
   run under *Needed from you* and the lower part of that row (for a planner that wrote no plan,
   *Technical changes* `none`).

   Slice: none — one author without a plan.

   Contradiction: yes — WAY-287, "A blocked request keeps the same skeleton, with `blocked` in its
   first sentence and what the cycle needs, in plain words, and the stages it did not run because it
   stopped, under *Needed from you*".

### Critical

none

## Minor findings

All within the task unless said otherwise.

1. `guidelines/coding.md:90` with `:99` — the *Bad* line says "one of which passes on the functions
   of the other", while the binding text of the same rule says "re-exports what the other defines".
   Two words for one thing in one section: an agent that reads the examples first, as the task's
   answer on the examples expects ("Przykłady to pierwsze, co agent czyta"), does not see that the
   *Bad* line is the condition of line 99. The author named this in Choices, last row. Write
   "re-exports" in the *Bad* line, or "passes on (re-exports)".

2. `guidelines/coding.md:94-102` and `:87` — the rule now repeats the three paragraphs of WAY-365
   almost word for word, a fourth copy of the cut conditions beside WAY-365
   (`foundations/decisions.md:7195-7216`), `task-cycle/change/SKILL.md:108-119` and
   `task-cycle/plan/SKILL.md:219-240`. `product-guidelines/template.md:90-97` (WAY-312) holds that a
   rule "repeats neither a decision of the product's log", since "a sentence that repeats a decision
   … is a second copy that drifts from the first". The task mandates it — item 4 of *To do*: "mówi
   to samo co WAY-365 w nowym brzmieniu" — so this is a defect the task asks for: today the four
   copies agree (checked side by side), and each later change of WAY-365 has four places to keep in
   step. Beside it, *Decision* (line 87) names WAY-385 alone though *Good* and *Bad* now illustrate
   WAY-365, whose identifier stands only in the body; the template's *Decision* names "at least one
   decision … that carries the rule's choice", so this is no breach, only a weaker pointer.

3. `task-cycle/change/SKILL.md:103-105` with `:108-119` — "without that estimate written, move
   nothing ahead of the threshold" stands only in the paragraph addressed "As the one author"; the
   paragraph for a slice, a fix and a correction says how every move cuts but not that no move is
   made ahead of the threshold without a written estimate, which WAY-365 states for every move
   ("Without an estimate so written, no move is made ahead of the threshold",
   `foundations/decisions.md:7201-7202`). An executor or a fix agent that sees its addition will
   cross the threshold has no word on whether it may move first, or where it would write the
   estimate. WAY-365 itself names only the plan and the author as the places of an estimate, so the
   gap starts in the entry; graded Minor for that reason.

4. `task-cycle/skill/SKILL.md:350-351` — "The question of a move gets no retry, since a stronger
   class does not make a part separable". The reason is borrowed from WAY-410 ("a stronger model
   does not remove a contradiction in the requirement", `foundations/decisions.md:7687-7688`), where
   the fact lies in the task; here whether a part can be split off is the judgment of the agent that
   looked, an executor on the cheaper class by default (WAY-229). The cycle then stops for the human
   on that judgment alone, close to the way WAY-365 rejects, "sending a cut whose sense cannot be seen
   to a spec or to the human — further stages or a stop at each such addition"
   (`foundations/decisions.md:7269-7270`). The author recorded the cost ("a retry that might have
   found a part is not made", Choices, row 3). The stop is reversible — the human may answer with a
   cut — so Minor; the sentence's reason is the part to correct.

5. `product-guidelines/coding/settle.md:78-79` — "a change that adds to one already past it begins
   by moving a part out" shows the human the rule of size by its effect and still says only the old
   reach of WAY-365. It stays true, but no longer whole: a change that the estimated addition takes
   over the threshold now begins with a move too. The author's report says `settle.md` states "the
   price of a size rule and no move"; line 79 states a move. Add "or that the addition would take past
   it".

6. `task-cycle/skill/planning.md:11-12` — the planner's dispatch lists what the orchestrator does
   when the planner returns an open design choice or `reserved`, and not the new `blocked` of
   `task-cycle/plan/SKILL.md:282`. The route stands in `task-cycle/skill/SKILL.md:344-353`, so
   nothing is lost, but the orchestrator on the planning route reads `planning.md` for the planner's
   returns and finds two of three there. A clause "and where it returns `blocked` for a move, as
   `SKILL.md` gives for `blocked`" closes it.
