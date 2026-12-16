PASS 2efea09dc67014105419ed2549f53d27a9f49ef6

# Review of the fix: styleguide-screens-from-code

Fix range `ca72e7ad..2efea09d`, one commit, `2efea09d`. `git rev-parse HEAD` in the reviewed worktree
gives `2efea09dc67014105419ed2549f53d27a9f49ef6`, the head of the dispatch. The findings file
`reports/review-whole-findings.md` bounds this review (WAY-161, WAY-162).

## Findings of the findings file

| Finding | Verdict | Evidence |
|---|---|---|
| I1 | fixed | below |
| I2 | fixed | below |
| M1 | fixed | below |
| M2 | fixed | below |
| M3 | fixed | below |
| M4 | contested; withdrawn | below |
| M5 | fixed | below |

### I1 — fixed

`task-cycle/skill/foundation_step.md:39-56` on the new head:

- The condition for asking now reads "no part of the decision that can change on its own can be
  split off (WAY-05)".
- The split sentence reads "Where a sentence, a row's included, does not fit its decision and a part
  of the decision that can change on its own can be split off, the writer asks nothing: it moves that
  part, the new sentence or one the decision already holds, into a new decision marked `the cycle's`,
  drops no meaning of the other sentences and moves no binding sentence into *Verification*,
  *Rationale*, a pair of examples or a file of guidelines".
- The kept row keeps its case: "a kept row that the decision its column names cannot hold within the
  limits is written as such a new decision".

Read side by side with WAY-05's third paragraph (`foundations/decisions.md:705-712`, unchanged), the
skill now says the same:

- the part is part of the decision, existing sentences included;
- the qualification "that can change on its own" holds;
- both prohibitions stand in the skill's own text.

The dash followed by a comma is gone, and the clause on asking is wrapped.

### I2 — fixed

`product-guidelines/styleguide/template.md` now carries the rule into the product's file:

- The required form has a required rule `### Sections of screens` after `### The kitchen-sink page`,
  before the product's further rules and the screens' own sections (`:48-50`).
- Its item under "What each section carries" (`:151-178`) is marked "— rule". It says that its text
  tells whoever changes the user interface what a screen's section holds and when it changes. It
  also gives the reason: "the author of the change that finishes a screen reads the product's
  styleguide, not this template (WAY-213)".
- Its *Decision* is the product's decision adopting the template and its *Invariant* is `none`, as
  with the other required rules that no test decides.
- The text carries the two forms, the turn in the finishing change and the move to a general rule at
  the second screen, as before.

A required rule stands in the product's file, or reads `none — <PREFIX-NN>`, so the agent of a
product's ordinary cycle now reads the rule in the styleguide it reads whole. This depends on the
product's styleguide being written or refreshed by this template. The task leaves that to the
target product's own preparatory task, which runs through `maintain-styleguide`, and that skill reads
this template whole (`product-guidelines/styleguide/SKILL.md:82`).

### M1 — fixed

Item 6 of `task-cycle/skill/request_template.md:321-339` now names two things:

- among the kinds, "a decision split off because a sentence did not fit within the limits of a
  decision, one a kept row is written as included (WAY-05)";
- the exception in the exclusion: "Entries written whole from rows of *Settlements to record*, save
  one written as a decision so split off, … are not here".

The writer of the description no longer gets two opposite instructions.

### M2 — fixed

- WAY-19 *Rejected* (`foundations/decisions.md:971-973`): "a rule of this kind only for meanings on
  screens — it leaves out decisions such as which controls the screens build on, which a product's
  next step is to divide, so it gives less than that step needs". This renders the source's reason
  ("nie obejmuje decyzji typu D-44 (kontrolki), którą następny krok … ma dzielić; daje mniej, niż
  wymaga ten krok"). The attribution to tests and the reason derived by the writer are gone.
- WAY-422 *Rejected* (`foundations/decisions.md:10111-10113`) now names the condition "a guideline
  file that passes the reading limit by itself", and its reason follows ("so the exception never
  applies").

### M3 — fixed

- The bullet in `elements/decisions/template.md:151-159` says "The reasons and the rejected ways that
  the old entry holds for the moved part move with it".
- The rule on the *Rejected* of a decision marked `the cycle's` (`:106-108`) now excepts "ways that
  move to it from another entry with a part of that entry" from `unknown`.

The template no longer says two things.

### M4 — contested; withdrawn

The author's evidence:

- the binding sentences of WAY-422 rest on the human's answers;
- none of the research findings, were it to stop being true, would call those sentences into
  question;
- the form "not X but Y", which the finding on prohibitions bears on, stands in the styleguide
  template and not in the decision;
- naming the findings would take new environment-fact entries resting on pages nobody of the cycle
  read.

The rule on *Based on* (`elements/decisions/template.md:56-61`) asks only for a source that, "once it
stopped being true, would call the decision into question". On that reading `none` holds. I graded the
finding as a matter of judgment in the first place, and I withdraw it.

### M5 — fixed

- The *complies* of WAY-422 (`foundations/decisions.md:10096-10097`) now reads "moves the rule of a
  number so joined to the general rules".
- The three joined lines are re-wrapped (`foundations/decisions.md:773-774`, `:974-975`,
  `task-cycle/skill/foundation_step.md:39-43`). A few changed lines run to 101–103 bytes. The excess is
  the bytes of em dashes; the-way sets no width for Markdown.

## New findings in the fix diff

none. I read each hunk of `git diff ca72e7ad..2efea09d` for what it might break:

- The binding sentences of WAY-05, WAY-19 and WAY-422 are unchanged; the foundation check below
  confirms they still pass.
- The pair of WAY-422 changed in one word group; the author's report quotes it whole for the request.
- The new required rule changes no test, no invariant and no other list of the styleguide's required
  rules. A search for the lists of required rules in `product-guidelines`, `installation`,
  `task-cycle` and `project-level` finds only the coding and testing templates and the shared
  template.
- The addition to `elements/decisions/template.md` restates no sentence of WAY-05 differently. It
  adds what WAY-05's paragraph leaves unsaid about the reasons, and contradicts nothing in the entry.

## Declined to judge

- Whether the target product's existing styleguide gains the new required rule before its next screen
  is finished: that is the product's preparatory task, outside this task (*Out of scope*).

## Checks

| Check | Exit | Result |
|---|---|---|
| `git rev-parse HEAD` | 0 | `2efea09d…`, the dispatch's head |
| `git diff ca72e7ad..2efea09d`, `git log ca72e7ad..2efea09d` | 0 | one commit, 5 files |
| `python -B elements/common/foundation_check.py` (head, 19:50) | 0 | 0 errors |
| `python -B gate/run_tests.py product-guidelines` | 0 | 14 tests OK |
| `python -B -m unittest discover -s installation -p test_styleguide_installation.py` | 0 | 2 tests OK |
| `python -B instruction-files/check_instructions.py` | 0 | 0 error, 0 warn, 5 info |
| `git diff --check ca72e7ad 2efea09d` | 0 | no whitespace errors |
| `git grep -n -i "kitchen-sink\|required rules\|A screen's section" -- product-guidelines installation task-cycle project-level` | 0 | no other list of the styleguide's required rules |
| Manual: each finding read against the new head, and I1 against WAY-05's paragraph 3 | — | as in the table above |

No check ran longer than 15 minutes. The whole gate was not run, as the handoff says.

## Reaches beyond the dispatch

- `task-cycle/review/fix.md`, which the method names for the review of a fix.

## Working copies

None made. `.runs/review-whole/` was not created for this review. The copy of the review of the whole
change was removed before that report was written.

## Unread material

none

## Searches not found or unclear

none
