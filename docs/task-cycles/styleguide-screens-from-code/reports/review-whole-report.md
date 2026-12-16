FAIL ca72e7ad9df72f18d3b7489aacf52b5692e94ffe

# Review of the whole change: styleguide-screens-from-code

Range `1bc75435..ca72e7ad` (one commit, `ca72e7ad`), branch `task/styleguide-screens-from-code`.
`git rev-parse HEAD` in the reviewed worktree gives `ca72e7ad9df72f18d3b7489aacf52b5692e94ffe`, the
head of the dispatch. No plan, so no finding comes from a slice; each blocking finding below comes
from the one commit of the one author.

Counts: blocking 2 (Important 2, Critical 0); Minor 5, all within the task; out of scope 0.

## Critical

none

## Important

### I1. `task-cycle/skill/foundation_step.md:49-52` restates the new paragraph of WAY-05 more narrowly and without its qualification

The new sentence reads: "Where a part of a sentence that does not fit can be split off, a row's
sentence included, the writer asks nothing: it moves that part into a new decision marked `the
cycle's`, as "Binding sentences" of `elements/decisions/template.md` gives, in place of the decision
a row's column names where that one cannot hold it (WAY-05)."

WAY-05's new third paragraph (`foundations/decisions.md:705-712`), which this change writes, says
"the agent writing the entry moves a part that can change on its own (WAY-19) into a new decision".
That part is any part of the decision that can change on its own, the decision's existing sentences
included. Its own *complies* example (`foundations/decisions.md:737-740`) says "moves the part of the
decision that can change on its own". The template bullet (`elements/decisions/template.md:150-157`)
says the same. The skill sentence differs in two ways:

- **Narrower.** It speaks of "a part of a sentence that does not fit". That is the new sentence, or
  the row's sentence, and not the decision. A cycle's writer who follows the step may split only
  from the new sentence. Where the new sentence is itself no part that can change on its own, the
  writer stops the cycle with a question. Under WAY-05, the writer would instead move out an existing
  part of the decision that can change on its own. This is the case the task was opened for: in the
  target product, the decisions at their limit hold old uses that can be moved out, while the new
  sentence often cannot.
- **Without the qualification.** The sentence drops "that can change on its own (WAY-19)" as the
  condition of the split. It keeps the condition only in the clause on asking two lines earlier
  (`:41-42`). It also drops, from the skill's own text, the two prohibitions of the paragraph: no
  meaning of the other sentences dropped, and no binding sentence moved to *Verification*,
  *Rationale*, a pair of examples or guidelines. It leaves them to the pointer.

This is the file that the cycle's writer of entries follows (it is named in `implement-task`'s
foundation step). WAY-263 grades a changed file that restates an entry the change writes
"differently, including more broadly or without a qualification" as Important. The same edit also
leaves `the task commands —,` (`:41`), a dash followed by a comma, and an unwrapped line of 151
characters (`:42`).

Evidence: the quoted lines, read side by side with `foundations/decisions.md:705-712` and `:736-743`.

Contradiction: yes — WAY-05, its third paragraph, which this change writes (task *Settlements to
record* row 3).

### I2. The rule that the change finishing a screen turns its section reaches no agent of a product's ordinary cycle

`product-guidelines/styleguide/template.md:150-170` holds the rule well. Until the code holds a
screen whole, its section is a description. "The change that finishes the screen turns the section,
in that same change". "The change that gives a second screen a rule of that list moves the rule to a
general rule". WAY-422 (`foundations/decisions.md:10078-10125`) says the same. Neither text reaches
the agent that has to act on it:

- In a product, the only readers of the-way's styleguide template are two. The first is the skill
  `maintain-styleguide`, which reads it at its step 2
  (`product-guidelines/styleguide/SKILL.md:82`). The second is the author of a *styleguide* task,
  whom `product-guidelines/styleguide/task_document.md:4-5` points to it. The author of a feature
  task that builds the last part of a screen reads the product's styleguide file whole (WAY-213) and
  the product's foundation. That author reads neither the-way's template nor the-way's decision log.
- The required form gives the product's file no place for the rule. Every other "— rule." item of
  "What each section carries" matches a required `### ` heading, which is how its text gets into the
  product's file. The new item matches `### <one section for each screen>` (`template.md:49`). That
  heading gives each screen its section but carries no text about the two forms, about turning the
  section at the finishing change, or about moving a rule at the second screen. A product's
  styleguide written by this template therefore holds screen sections and no sentence that tells a
  later author to turn them.
- Review catches nothing in its place. The review compares a product's guidelines with the
  template only "where the change writes or changes a product's guidelines"
  (`task-cycle/review/SKILL.md:77-82`). A change that finishes a screen and leaves the styleguide
  alone is exactly the case where the section is not turned.
- WAY-173 says a decision of the-way on a template "binds the template and the skill, never a
  product's screens or code directly". So WAY-422 does not reach the product's agents by itself
  either.

Consequence: once the target product has trimmed its sections, its next cycle that finishes a screen
leaves that screen's full description in place. The styleguide then grows with every screen again,
which is the problem the task's *Need* names ("problem rośnie z każdym nowym ekranem"). *To do* 2
requires that "zmiana, która kończy ekran, zamienia jego opis na tę postać w tej samej zmianie". The
change states that requirement only in a file that the change that finishes a screen does not read.
The author named this under *Concerns* as "observed, not tested". A concern does not lower the grade.

Possible fixes, for the author to choose: a required rule in the required form, for example
`### Sections of screens`, placed before the screens' sections, whose text carries the two forms,
the turn at the finishing change and the move at the second screen. Or a line that the description
form of each screen's section must carry, saying that the change finishing the screen turns it.
Either way the rule stands in the product's file, which every agent changing the user interface
reads whole.

Evidence: `git grep -n "styleguide/template.md\|<discipline>/template.md" -- task-cycle project-level product-guidelines`
finds only `product-guidelines/styleguide/SKILL.md:13,82`, `product-guidelines/styleguide/task_document.md:5`,
`product-guidelines/template.md:71` and `task-cycle/review/SKILL.md:80-81`. No step of `implement-task`'s
change or of the walk of a user-interface change points the author to the template.

Contradiction: no

## Minor

### M1. `task-cycle/skill/request_template.md:321-333` lists no decision split off under WAY-05, and excludes the row case from item 6

Within the task (WAY-420: a place that states which entries are marked `the cycle's`). Item 6 lists
the kinds of `the cycle's` entries: "entries written from the spec or by the return step,
corrections the search of the whole foundation made, the part of a projected entry the code makes
true, and a precedence between two decisions the cycle recorded". A decision split off because a
sentence did not fit is not among them. The item also says "Entries written whole from rows of
*Settlements to record* … are not here". A row written as a new split decision is both written whole
from a row and marked `the cycle's` (WAY-05, `foundation_step.md:49-52`). That gives the writer of the
description two opposite instructions. WAY-05 says the mark is there "so that the human sees it at
the merge (WAY-114)", and WAY-114 puts that acceptance in the section for the human's decisions. The
human still sees the entry, marked, in the lower list (`request_template.md:540-543`), so the effect is
small. The author's search for other places did not name this file.

### M2. Two rejected options misstate their source

Within the task (the review's check of fidelity to the task's sources).

- WAY-19 *Rejected* (`foundations/decisions.md:970-972`): "a rule of this kind only for meanings on
  screens, held by the tests — it leaves out decisions such as which controls the screens build on,
  and no test checks the use of a role in its meaning". The source of row 2 keeps this option as
  "szkic … tylko o znaczeniach na ekranach, z poprawką „trzymają testy” → „recenzja”". The sketch
  that was not chosen was already held by review, not by tests. The clause "no test checks the use
  of a role" is the reason the Source line gives for dropping the words "since the tests hold it" from
  the chosen wording. It is no reason against the sketch. `elements/decisions/template.md:100` says
  that a way the writer derives never enters *Rejected*.
- WAY-422 *Rejected* (`foundations/decisions.md:10109-10112`): "a styleguide too long for a slice's
  reading read by sections, as an exception in the plan's reading — the styleguide alone does not
  pass the limit, only with the rest of the reading". The source's option is a guideline file that
  passes the limit *by itself* ("plik wytycznych, który sam przekracza limit"). Without that
  condition, the reason "the styleguide alone does not pass the limit" no longer answers the option.

### M3. A split-off decision's *Rationale* and *Rejected* are left unsaid

Within the task. The new bullet (`elements/decisions/template.md:150-157`) and WAY-05's paragraph
mark the split-off decision `the cycle's`. The template's rule for such a decision
(`elements/decisions/template.md:106-107`) gives it *Rejected* `unknown` "unless a statement of the
human names the ways weighed". When the moved part comes from an approved decision, that decision's
*Rationale* and *Rejected* may hold ways weighed for exactly that part. Nothing says that they move
with the part. A writer who reads `:106` literally writes `unknown` and leaves them behind in the old
entry. "With every meaning kept" (`foundations/decisions.md:737-740`) covers the binding sentences,
not the reasons. One clause in the new bullet would settle it: the reasons and rejected ways of the
moved part move with it.

### M4. WAY-422 *Based on* reads `none` (`foundations/decisions.md:10090`)

Within the task; a matter of judgment. The task's *Context* lists the research of 2026-12-13 as "tu
źródła, na których stoją pytania". Among them are findings about agents: an agent reads a referenced
file when it needs it, and prohibitions do better paired with an alternative. Both bear on the form
of a finished screen's section ("not X but Y", a file with what to look for in it).
`elements/decisions/template.md:56-61` and `:69-71` ask *Based on* to name each outside source the
decision rests on, or to read `TODO — …` where the source is silent, never `none`. The author
answered this under *Choices*: the choice rests on the human's answers, and the author did not read
those sources. That answer is defensible. With `none`, however, a later change to those findings
finds nothing pointing to WAY-422.

### M5. Wording and layout

Within the task.

- WAY-422 *complies* (`foundations/decisions.md:10095-10096`): "a change that gives a second screen
  a number joined to its unit moves that rule to the general rules". "That rule" reads back to the
  12em rule named just before it. A clearer wording is "moves the rule of a number joined to its
  unit".
- Lines joined without re-wrapping: `foundations/decisions.md:773` (130 characters) and `:973` (152),
  and `task-cycle/skill/foundation_step.md:42` (151, also named in I1). The-way sets no width for
  Markdown, so this is polish only.

## Declined to judge

- WAY-134 carries its new exception only through WAY-05's `narrows`, so a reader of WAY-134 alone
  does not see it (author's concern 2). The task's *Decisions in play* settles that placement under
  WAY-25. This is no finding.
- The counts from the target product's cycles (32, 15, 10, 11, 5, three rows) in WAY-05's
  *Rationale* and *Rejected*: I checked them against the task document only. The product's records
  are outside this repository and outside the dispatch.
- Trimming the target product's styleguide and splitting its decisions: outside the task, as its
  *Out of scope* says.
- Whether later handoffs of the cycle name the guidelines files (AIR-845): the task's *Context*
  leaves that check for after the merge.
- How a first styleguide of a product whose screens already exist gathers a finished screen's list
  of its own rules (`product-guidelines/styleguide/starting_rules.md:18-23`, `audit.md`): the task
  does not settle it, and it goes beyond *To do* 1.

## Checks

| Check | Exit | Result |
|---|---|---|
| `git rev-parse HEAD` in the reviewed worktree | 0 | `ca72e7ad…`, the dispatch's head |
| `git diff 1bc75435..ca72e7ad`, `git log --stat 1bc75435..ca72e7ad` | 0 | one commit, 5 files, +153 −11 |
| `python -B instruction-files/check_instructions.py` (reviewed worktree, head) | 0 | 0 error, 0 warn, 5 info |
| `python -B elements/common/foundation_check.py` (head) | 0 | 0 errors; the changed decisions are within WAY-05's limits and held |
| `python -B task-cycle/change_file_sizes.py 1bc75435 ca72e7ad` | 0 | 5 Markdown files changed, +142 lines; no code file |
| `python -B gate/run_tests.py product-guidelines` | 0 | 14 tests OK |
| `python -B gate/run_tests.py elements/common` (19:39:23–19:42:05) | 0 | 317 tests OK |
| `python -B gate/run_tests.py elements` | 1 | "no test found in elements"; I had the wrong directory, so this is no failure of the change; replaced by the run above |
| `python -B task-cycle/private_paths_check.py <file>` for each of the 5 changed files | 0 each | nothing listed |
| `git diff 1bc75435..ca72e7ad \| grep -i "loop2\|D-[0-9]\|mapy\|Mariusz\|AIR-"` | 1 | no product name, product decision or private name in the diff |
| `git grep -n -i "each screen\|every screen\|describe.*screen\|screen.*descri\|messages the user"` and searches for `the cycle's`, the limits (`600`, `300 words`, `limit`, `does not fit`), and readers of `styleguide/template.md` | — | searches for other places that state what changed; they found `request_template.md:321-333` (M1) and the readers named in I2 |
| Manual: each *To do* item, each row of *Settlements to record*, and each *Not chosen* against WAY-05, WAY-19, WAY-422 and the templates | — | *To do* 1–4 are written; rows 1–3 are written in the places their column gives; fidelity faults in M2; the reach of *To do* 2 is in I2 |
| Manual: the number WAY-422 against the log and `origin/foundations` | — | next free number; the entry stands at the end of the section "Product guidelines and their rules" (WAY-18) |
| Manual: WAY-422's pair of examples against WAY-12 | — | the pair covers each part of the sentences; no test holds them |

- Structure of the code: the change touches no code. The-way's rule of size (WAY-385) covers scripts,
  so no test of size applies and no worktree of base or head was needed.
- No invariant test was changed. No reserved choice is taken. No trust boundary is touched. No
  screenshot is in the range, and none was taken.
- The author's walk ("alters no behaviour a user sees in a running product") agrees with the
  change, which is text for agents.
- The author's own-work check: the author checked word limits, which do hold (the foundation check
  passes). The weakest points of the change are elsewhere: whether the rule reaches the agent who
  must apply it (I2), and whether the skill restates WAY-05 faithfully (I1). The author's check could
  not catch either.
- No check ran longer than 15 minutes.
- The whole gate was not run, as the handoff says.

## Reaches beyond the dispatch

My own selection, as the reviewer of the whole change. Each item was read for the finding or check
named:

- `task-cycle/skill/request_template.md:310-339, 530-551`: how the request shows entries marked `the
  cycle's` (M1).
- `product-guidelines/styleguide/SKILL.md`, `task_document.md`, `audit.md`: who reads the styleguide
  template in a product (I2).
- `product-guidelines/template.md` whole and `product-guidelines/reading.md` whole: the form of a
  rule, and the selection of guidelines.
- `project-level/task/template.md:222-243`, `project-level/task/skill/find_settlements.md:1-25`: whether
  they state the changed behaviour of a row. They remain true.
- `installation/README.md:76-87`: the command of the instruction files' check.
- `foundations/part_map.md` whole; the glossary entries "binding part", "binding sentence",
  "guidelines", "user interface" and "exemplar". The change uses "pattern" for the screen's code, and
  "exemplar" stays WAY-198's term.

## Working copies

- `.runs/review-whole/` held the list of the
  log's sections, the index of the selected decisions and the output of the foundation check. It was
  removed with `rm -rf` on its full path before this report was written. No worktree was made.

## Unread material

9 decisions of the index of my selection were read whole: WAY-05, WAY-12, WAY-18, WAY-19, WAY-25,
WAY-168, WAY-225, WAY-263 and WAY-422. The index lists 35 decisions in full and 169 by heading.

Decisions that bear on the change and were not read whole, with what I read of them:

- WAY-134: binding sentences, fields, *Verification* and the *Rationale* up to "for a decision";
  the end of the *Rationale* and its *Rejected* were not read.
- WAY-420: binding sentences and *Verification* up to the start of its *violates*; *Rationale* and
  *Rejected* not read.
- WAY-114, WAY-30, WAY-173, WAY-213, WAY-312, WAY-293, WAY-198, WAY-172, WAY-174: their binding
  sentences, in the index only.

Guideline files: none selected. The change writes no code and no test, so by
`product-guidelines/reading.md` no file of `guidelines/` applies. None was left unread.

## Searches not found or unclear

none
