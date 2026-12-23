# The task variant

In task mode, when `refine-task` calls `find-foundation-entries` with a task document as the
source: the values the caller gives and the lines for steps 1, 2, 4 and 5, which you carry out at
those steps.

## What the caller gives

`refine-task` gives the task document, the conversation that refined it and the material the task
started from as the source; the task's cycle as the next reader; and rows of the document's section
"Settlements to record" as the mode (WAY-134). In this mode the skill hands no row to another skill
and no entry is written.

## Step 1 — read

- Read in `project-level/task/template.md` the section "Settlements to record" and its rule under
  "What each section carries" in full.
- Read in `elements/decisions/template.md` the bullet **Where it goes:** under "Decision or
  invariant": the questions that give the column *Goes to*.
- Read the projected entries the task's *Decisions in play* carries, so that no candidate repeats
  one.

## Step 2 — build the table

- Take each item of "Need", "To do", "Acceptance criteria" and "Out of scope", each answer under
  "Questions to settle" and each answer of the human in the conversation. A candidate is a
  settlement that the questions of "Where it goes:" place; a candidate that is a decision passes
  those questions in their order before its row, and its first "yes" gives its column *Goes to*,
  written in the form the paragraph "Settlements to record" of the template gives.
  A change of the part map is never a candidate.
- Its settlement is in the human's words, and the last column names what the task's cycle would do
  or choose without it.
- A candidate that adopts a practice from outside the product (WAY-100) and repeats a choice the
  human made between ways shown is built `accepted`, as any such row is. Its *Source* names a
  question whose *Not chosen* keeps the parts of the practice the human turned down, or holds them
  itself. Where the source keeps none, the question of "How a skill asks" in `way_of_working.md`
  shows the parts of the practice the decision leaves out as ways before the table closes, and the
  parts the human turns down go into the row's *Source*, with the cost or the reason, as step 4
  gives for a question against a choice, so that the decision's *Rejected* takes them (WAY-134).
- A candidate that adopts a practice from outside the product, that you derived from the material or
  from the human's loose words and whose decision would leave out parts of the practice, gets that
  question too, before the table closes. Its answer settles the row, which starts `accepted` or
  `rejected` as the answer gives, with no second question about its acceptance, and the parts the
  human turns down go into the row's *Source*. Where the decision would leave nothing of the
  practice out, there is no such question, and the row starts `waiting` as every row you derived
  does (WAY-134).
- Write the table under "Settlements to record" with a column *State* after the template's
  columns: proposed rows start `waiting`, a row that repeats a choice the human made between ways
  shown starts `accepted` and is marked as the human's choice (`build_table.md`), and rows with no
  concrete next-reader consequence start `rejected`. Show the whole table, including the source and
  next-reader column, with a reason for each rejected row.
- The task's cycle makes the one search of the whole foundation when it writes each kept row
  (WAY-33, WAY-134).

## Step 4 — in place of row by row

An accepted row stays a row, and the task's cycle writes its entry (WAY-134). In place of step 4, a row
that carries a choice the human made in the task's refinement, which the cycle will bring into a
binding part without asking, gets the question against the answer that "How a skill asks" in
`way_of_working.md` gives for refinement, only where the choice contradicts a sentence the human
said earlier, quoted, and unless an exception there covers it, at most three questions at a time (the
looser rule of refinement holds only until the task's cycle starts, WAY-315);
write each answer into the row, with the ways that question showed and the human did not take in
the row's *Source* as `project-level/task/template.md` gives, before the next question (WAY-113,
WAY-134).

## Step 5 — close

Once no row is `waiting`, take out the rejected rows and the column *State*, and write above the
table the line `Candidates: <rows shown> shown, <rows accepted> accepted — YYYY-MM-DD`, as
`project-level/task/template.md` gives it, renumbering the rows that stay; with no row accepted,
`none` stands below the line in place of the table. Tell `refine-task` how many rows of each place
(*Goes to*) were kept.
