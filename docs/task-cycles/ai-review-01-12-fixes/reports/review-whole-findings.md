# Findings of the review of the whole change (`reports/review-whole-report.md`, `FAIL 6ccbb12e`, range `45802dc2..6ccbb12e`), in the reviewer's words

## Blocking

### Important

**I1 — WAY-406 sets a looser condition for leaving the walk than the plan skill and the plan
review do.** `foundations/decisions.md:7311-7313` (WAY-406, second paragraph of its binding
sentences, written by this change) against `task-cycle/plan/SKILL.md:204-206` and
`task-cycle/skill/planning.md:18-20`.

The entry says: "A slice of a plan leaves the walk of requirements of the task to a later slice only
where the running product does not show its change before a later slice is made; its *Goal* then
names the slice that takes the walk over …". The second "a later slice" is any later slice, not the
slice that takes the walk over. The plan skill says: "leaves the walk of that change to a later
slice only where the running product does not show the change before that later slice is made", and
the plan review checks "the leaving slice changing something the running product does not show
before the later one is made". The two are different rules. Take slice 1, which adds data; slice 3,
which adds the screen that shows the data; and slice 5, which adds another screen. A plan that leaves
slice 1's walk to slice 5:

- meets WAY-406, because the product does not show slice 1's change before *a* later slice (slice 3)
  is made;
- fails the plan skill and the plan review, because the product shows that change before slice 5 is
  made.

The stricter reading is the one the change means. The WAY-406 pair says "data which only the screen
of a later slice shows … leaves the walk … to that slice". Its rationale says "The leaving stops where
the product already shows the change, since otherwise the cases gather on a late slice whose agent
did not write the code". The task's *Context* rejects leaving without a condition because "wszystkie
przypadki spadłyby na ostatni kawałek widoku" (every case would land on the last slice of the
screen). Only the binding sentence, the one text that binds, says less. The source is no help here:
row 1 and *To do* 3 both say "przed późniejszym kawałkiem" (before a later slice), which in Polish
can be read either way.

Why it matters: this task exists to close exactly this kind of gap (AIR-765), where an instruction
says two different things in two places. As it stands, a later change of `plan/SKILL.md` that
loosens the bullet to match WAY-406 passes any review that compares it with the decision, and the
case that results is the one the rationale rejects: requirements whose screen already exists wait
for a slice whose agent did not write their code. WAY-263 grades it Important, since the change's
files restate the entry differently. The fix is one word in the entry, "before that slice is made",
or the same reading said another way. That is the reading the plan skill, the plan review, the pair
and the rationale already take.

Evidence: the three quoted lines above, read on the head `6ccbb12e`.

Contradiction: yes — WAY-406, second paragraph of its binding sentences (the entry this change
writes), against which `task-cycle/plan/SKILL.md:204-206` and `task-cycle/skill/planning.md:18-20`
state a narrower rule.

## Minor findings of the review of the whole change, within the task

- **M1 — `foundations/decisions.md:7585-7586`** (WAY-420, last paragraph of its binding sentences):
  "In this area this decision prevails over WAY-229: the class of a slice that the orchestrator adds
  so, the orchestrator sets, by the measure of that decision." The word order is inverted and "adds
  so" leans on the paragraph before it, so a reader has to parse the sentence twice before seeing
  that the orchestrator sets the class of the slice it adds at the end of the plan. A plain order
  says the same thing in one reading: "In this area this decision prevails over WAY-229: the
  orchestrator sets the class of a slice it adds at the end of the plan, by the measure of that
  decision." The meaning is not misread, only slowed down, so Minor.
- **M2 — `foundations/decisions.md:7330-7331`** (WAY-406, *Verification*): "an agent compares the
  author's or executor's report, the review and the request with the decision". The change added
  two violating examples that only a plan shows: "a slice leaves a walk to a later slice while its
  *Goal* does not name that slice and the requirements left" and "a plan writes into the *Goal* or
  the *Checks* of a slice the ready cases of a walk left to a later slice". The material named for
  the comparison lacks the plan, so an agent that compares only what the field lists cannot see
  either violation. Adding "the plan" to that list closes the gap, as WAY-420's *Verification* does
  ("the agent's report, the plan, the diff and the cycle").
- **M3 — `task-cycle/change/SKILL.md:132-133`**: "a command in a terminal, data the product shows —,
  or a slice whose section leaves a walk …". The comma after the closing dash is stray punctuation.
  Closing the aside with the dash alone, or recasting the bullet into two sentences, reads cleanly.
