# Fix report: the review of the whole change

**Status:** done

Commit `2efea09d` on `task/styleguide-screens-from-code`, fix range `ca72e7ad..2efea09d`. Not pushed.

| File | + | - |
|---|---|---|
| `elements/decisions/template.md` | 4 | 2 |
| `foundations/decisions.md` | 11 | 8 |
| `product-guidelines/styleguide/template.md` | 13 | 6 |
| `task-cycle/skill/foundation_step.md` | 13 | 9 |
| `task-cycle/skill/request_template.md` | 6 | 3 |

## Findings

- **I1, fixed.** The sentence of `foundation_step.md` now splits a part *of the decision* that can change on its own, "the new sentence or one the decision already holds", carries both prohibitions (no meaning of the other sentences dropped, no binding sentence moved to *Verification*, *Rationale*, a pair of examples or a file of guidelines) and keeps the kept-row case. The condition on asking now reads "no part of the decision that can change on its own". It was moved before the clause on a row's meaning, which removes the dash followed by a comma; the long line is wrapped. Check: read beside WAY-05's third paragraph.
- **I2, fixed.** The required form has a required rule `### Sections of screens` after `### The kitchen-sink page`, and the item of "What each section carries" is now that rule: its text, in the product's file, tells whoever changes the user interface the two forms, the turn in the finishing change and the move at the second screen. *Decision*: the product's decision adopting the template; *Invariant*: `none`. The screens' own sections follow the product's further rules. Check: read through; no test reads the form. A product gets the rule in its file when its styleguide is written or refreshed by this template.
- **M1, fixed.** Item 6 of `request_template.md` lists a decision split off under WAY-05, a kept row written as one included, and excepts it from "rows are not here".
- **M2, fixed.** WAY-19 *Rejected* no longer says the rejected sketch was held by tests or gives "no test checks the use of a role" against it; its reason is the source's. WAY-422 *Rejected* names the option's condition, a guideline file that passes the reading limit by itself.
- **M3, fixed.** The bullet of the decisions' template says the reasons and rejected ways held for the moved part move with it, and the rule on the *Rejected* of a decision marked `the cycle's` excepts them from `unknown`.
- **M4, contested.** WAY-422 keeps *Based on* `none`. Its binding sentences rest on the human's answers and on the product's own growth; none of the research findings, if it stopped being true, would call them into question. The form "not X but Y", which the finding about prohibitions bears on, stands in the styleguide template and not in the decision. A finding about agents would also have to enter as an environment fact (`elements/decisions/template.md`, *Based on*), a new entry per source that neither the task asks nor a Minor fix should add, resting on pages I have not read.
- **M5, fixed.** The *complies* of WAY-422 says "moves the rule of a number so joined to the general rules"; the three long lines are wrapped. The pair of WAY-422 in the request now reads, word for word:

```
  - complies: the change that builds the last part of a screen replaces its description with the
    numbers of its decisions, the screen's file with its layout to look for, and one rule that a
    column is at least 12em so that the narrowest area holds two; a change that gives a second
    screen a number joined to its unit moves the rule of a number so joined to the general rules;
  - violates: a finished screen keeps the description of its states beside its code; a change that
    builds a first part of a screen turns its whole section; one rule stands in the sections of two
    screens; a reviewer holds a change to what the code of a screen happens to do as if it bound.
```

The pairs of WAY-05 and WAY-19 and the binding sentences of all three entries are unchanged.

## Checks

Run after the last edit and before the commit, unless the row says otherwise.

| Command | Exit | Result |
|---|---|---|
| `python -B elements/common/foundation_check.py` (on `2efea09d`) | 0 | `0 errors` |
| `python -B gate/run_tests.py product-guidelines` | 0 | 14 tests OK |
| `python -B -m unittest discover -s installation -p test_styleguide_installation.py` | 0 | 2 tests OK |
| `python -B gate/run_tests.py task-cycle` | 0 | 642 tests OK, 2 skipped |
| `python -B task-cycle/private_paths_check.py <file>`, once for each of the 5 changed files | 0 each | clean |
| `git diff --check` | 0 | no whitespace errors |
| `git diff --check ca72e7ad HEAD` (after the commit) | 0 | no whitespace errors |

Not run: the whole gate (the handoff excludes it). No test written or changed.

**Walk:** not made; a fix reports none.

## Choices

- **I2 as a required rule**, not a line carried by each screen's description: one place holds the rule, a built screen's section keeps no instruction text, and the second-screen move is covered too. Cost if wrong: one more required rule that a product drops by a decision.
- **M3's exception also in the rule on *Rejected***: with the clause in the new bullet alone, the template would say two things.

## Other places that state what changed

Searched: the required rules of the styleguide (`kitchen-sink`, `required rules`, `three such`, `adopting the/this template`, `rules of the template`), `the cycle's` with `unknown`, `entries written from the spec`, `a screen's section`, over the tracked files or over `product-guidelines/styleguide`, `project-level/task` and `task-cycle`. Changed: the places in the file list. `product-guidelines/styleguide/settle.md:8` names the decision adopting the template and stays true.

## Defects left uncorrected

none

## Reaches beyond the dispatch

`task-cycle/change/fix.md`, which the method names for a fix.

## Working copies

`.runs/author/` held two edit scripts and test output. Removed.

## Unread material

none

## Searches not found or unclear

none
