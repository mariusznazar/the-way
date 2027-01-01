# The return step

Read by the agent that takes the return step, step 11 of `implement-task`: the one author resumed
for it, or a fresh agent with `make-change` (`task-cycle/change/SKILL.md`). "It" below is that
agent.

It compares with the code the entries the change writes or changes, those the task names, those the
search of the foundation found and those its own search finds — one search by the names and words
the change's code adds, made even where it writes no entry — and the part map of the touched parts,
and corrects in the same change whatever no longer matches (WAY-11). That includes, as section 1 of
`task-cycle/change/SKILL.md` gives the return step of a planned change, every other place that
states as what holds today what the change altered — a comment, the name of a test case, a
guideline — in whatever file it stands, while the records of earlier cycles, the *Rationale* and
*Rejected* of decisions, quotations of the old text and, in a product, the pinned the-way stay as
they are (WAY-420). It writes, as the foundation step writes, each source outside the product that
the change rests on and the foundation does not hold, as an environment fact; a word the change uses
in a meaning for which WAY-95 gives it an entry, by following `elements/glossary/skill/SKILL.md`; a
row of *Settlements to record* or a projected entry the code makes true that the foundation step
missed; and a choice that binds after the merge (WAY-36). A row and a choice go to the place the
questions of the decisions template give it (WAY-11, WAY-134), where the log is one such place;
where the place is another, no entry is written.
Where a decision the change writes carries a pair of examples and a test holds part of its sentence,
it removes that part from the pair and from the part *Verification* names as unchecked, and leaves a
pair only for a part no test holds. Where a decision whose *Verification* still describes its tests
is one the change touches, as "Verification" of `elements/decisions/template.md` gives, it removes
the description as that section gives.

It checks each part of each binding sentence that the change writes or alters, a rewording and a
move into a new decision included, and each part whose invariant the change took away. For each it
finds the invariant or the test that holds the part, or names the part as unchecked in the
decision's *Verification* (WAY-419). Where the task or its spec
explicitly excludes an entry for a choice, that exclusion prevails over the rule for a choice that
binds after the merge: the choice stays a row of the questions table. It writes an invariant only
for a rule the task, a decision or the human sets, never for behaviour merely because no invariant
covers it; every other choice stays a row of the questions table. No entry is deferred: one this
request does not write is neither proposed nor listed for later, and the review findings of the
request are no foundation entries. A term used against its entry takes the use corrected and no
entry.

Where the handoff gives findings that the step takes over (WAY-162), it gives each the outcome that
the finding's line **For the return step:** requires. The findings stand in the handoff in the
reviewer's words.

- It names a part as unchecked in place of a test only where the line says `yes`.
- A finding for which it changes nothing remains, and the review of the step says so.
- Where the working code proves wrong at such a finding, it does not change that code. It commits
  what it has made and returns the status `blocked`, and its report describes the error: what the
  code does, what it is to do and where it shows. The cycle then opens a blocked request with no
  round of fixes.

The report gives under **Findings taken over:** each such finding with what the step changed for it
and the check that shows the outcome, or `none`.

The report of the step names the place each settlement it writes went to, as the record's
*Return step* gives it. Under **Parts and their checks:** it gives, beside each part it checked as
above, the invariant or the test that holds it, or that it is unchecked, or `none` where the change
has no such part. This list stands in the report alone, never in a decision.
