---
name: plan-task
description: Use when a ready the-way task's change has to be divided into slices before it is made — after the cycle selects planning from the frozen task or a reviewed spec, or a one-author change or planned slice proves too large. Not for a project's plan of tasks, and never writes code.
---

# Plan a task's change

Writes the plan of one task's change: the foundation entries written before any code, and the
change divided into slices, each made by an agent of its own (WAY-136). A slice the plan marks as
touching a trust boundary or holding an operation that cannot be undone is reviewed by another
agent; the review of the whole change judges the rest. The plan holds no code. The cycle that
calls this skill, `implement-task`, holds the dispatch, the record and every stage after the plan;
this skill holds only how the plan is written.

This skill lives in `task-cycle/plan/` of the-way. In the-way itself, the-way is the checkout or
worktree the session works in, the directory `git rev-parse --show-toplevel` prints in the
session's working directory; in a product, it is the product's pinned `.the-way`. The script
`task-cycle/slice_size.py` is there. Where the planner has no skill tool, as in the cycle's types, a
skill this file or a file it reads names is the `SKILL.md` whose frontmatter `name:` is that name,
read as a file under the same root.

The planner is a fresh agent the orchestrator of `implement-task` dispatches when the change
needs division, including after a reviewed spec or an oversized one-author attempt (WAY-136).
A change one agent can hold is made without this skill or a preliminary plan; the cycle's
orchestrator makes that judgment from the task document. The planner writes only the
plan file the dispatch names, normally `.runs/task-cycles/<task-slug>/plan.md`, and sends its
questions back to the orchestrator; it never writes code, a test or a foundation entry, and never
asks the human.

## 1. Read

- The dispatch: the plan path, the report path, and what it names for you to read.
- The frozen task document whole — its outcome, *To do*, answered questions, *Questions carried to
  cycle* and the rows of *Settlements to record* — and the spec, where the cycle wrote one, whole:
  you divide the whole change. The spec binds where it settles more than the task, and the task
  binds where they differ.
- What the dispatch names of the task's sources — the approved project definition's projected
  entries the task carries or its plan item assigns — of the product's foundation, by identifier,
  and of its guidelines, each guideline file whole (WAY-150, WAY-213). Name in your report what you
  find missing or uncertain in the guidelines. With the styleguide read its order-of-work example,
  follow it or explain the departure; it is no required slice order.
- Where you need something the dispatch does not name, reach for it selectively: search for its
  identifier or a word and read the passage found — a foundation entry whole, never a whole file of
  the foundation; a guideline file of a further part whole (WAY-213). Name each reach in your
  report: what, where and why.
- The code and the tests the change touches, as far as is needed to name each slice's files and
  what each slice's agent has to read. Read to cut slices, not to design the code.
- After a reviewed spec, only if the orchestrator selects planning again: write a new plan from
  the spec and task; nothing of an earlier plan binds. The same size judgment can instead send
  the settled change to one author without a plan.
- After a one-author attempt or a planned slice proved too large, read `too_large.md` and follow
  it: whose report you read, what of the attempt or of the plan stands, and how you write the plan
  again.

## 2. Find an open design choice

Before cutting, look for an open design choice (WAY-135), which reading the code may show where
the task alone did not: an entry the change needs beyond the rows of *Settlements to record*, the
projected entries the task carries and the spec, or a way the code makes costly to turn back.
Where one stands, write no plan: return to the orchestrator a report of the choice, where it shows
and the ways open, so that a spec is written first. A choice of how to make what the task and the
foundation settle is no such choice: make it in the plan and list it under *Choices*.

Where the change needs a language, a framework, a library, a store of data, a way of logging in or
a place to run that the task, the spec and the foundation do not settle, read
`project-level/technology/reserved_choices.md` (in a product,
`.the-way/project-level/technology/reserved_choices.md`) and follow it before the case above. A
reserved choice is no open design choice for a spec: write no plan and return the status `reserved`
with a report of the choice, where it shows, the limb of the rule that reserves it, what you
searched and the ways you saw.

## 3. Write the plan

Write the plan in this form; the script reads the slice headings and the fields *Change* and
*Read* as they stand here:

```markdown
# Plan — <task title>

- Task: <path of the frozen task>
- Spec: <path | none>
- Base: <the commit the task branch starts from>

## Foundation entries

| Entry | Kind | From | What depends on it |
|---|---|---|---|

## Slices

### Slice 1 — <goal in a few words>

- **Goal:** <what is true once the slice is made>
- **Change:** `<path>` · `<path>`
- **Read:** `<path>` · `<path>:<first>-<last>` <identifier or heading> · <identifier>
- **Model:** cheaper | same — <reason> | strongest — <reason>
- **Risk:** none | trust boundary — <which> | cannot be undone — <what> | trust boundary — <which> ·
  cannot be undone — <what>
- **Checks:** <the focused commands that show the goal holds, never the gate; the failing test
  written first where the slice changes behaviour>
- **Depends on:** none | Slice <id> · <entry>

## Coverage

| What the task requires | Slices or entries |
|---|---|

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
```

- *Foundation entries* lists every projected entry the task carries in full, or the part its code
  makes true, including where the project plan assigns the entry to another task, and every entry
  its plan item assigns; each row of *Settlements to record*, as its row number; and each entry the
  spec names. *From* names the row, the projected entry or the spec; *What depends on it* names the
  slices whose code needs it. An invariant's row names its check too; one agent may write the
  sentence, its test and the code the test covers (WAY-69). Write `none` under the table where the
  change writes no entry. The plan names entries; it never words them.
- A plan has as few slices as the limit of a slice's size allows (WAY-440), the limit that section 4
  checks. Slices, two or more, that stand one after another in the plan and together fit the limit
  are one slice, also where their goals differ. Its *Goal* gives each of those goals, and its
  *Checks* hold the checks of them all. A test that one of its parts would have left failing for a
  later one passes once the slice is made. Its *Model* is the highest of the classes of its parts,
  with the reason of that class. Set slices that do not depend on each other side by side, so that
  they can be joined; the order still keeps every dependency. If the selected planning route yields
  only one useful slice, keep it as one; never add a slice for its own sake or divide inseparable
  work.
- Do not join:
  - a slice whose *Risk* is other than `none` with any other;
  - slices between which something has to happen that no slice does, such as merging the main
    branch with another task's change into the task's branch, or an action of a human;
  - a slice that moves a part of a file or of a function out because of the rule of size with a
    slice that then adds to that file or function (WAY-365);
  - the parts of a slice that proved too large, with each other or with a neighbour
    (`too_large.md`);
  - all the slices back into one, in a plan made after an attempt at the whole change proved too
    large (`too_large.md`).
- A slice holds its goals, the files they change and checks that run when it is made. Where the
  change is divided, cut along what a reviewer can judge alone. A slice's section is what its agent
  gets of the plan: the orchestrator copies it into the handoff word for word, and the agent does
  not open the plan
  (WAY-148); write it so that the agent can make the slice from that section and its *Read* alone.
- A slice's *Goal* is understood by an executor who reads only its section: where it rests on a
  choice under *Choices*, it gives beside the reference the value or the ready wording of that
  choice, copied word for word, and where it rests on what another slice does, it states in its
  own words beside the reference what that slice brings. A paraphrase of a choice would be a second
  account of the same value, which drifts from it.
- *Change* names every file the slice changes or creates. When a deterministic command writes
  multiple files as one unit, list one path pattern per output directory in *Change*, each counted
  as one file; for skill entry points, the patterns are `.claude/skills/the-way-*/SKILL.md` and
  `.agents/skills/the-way-*/SKILL.md`, and for the copies of the definitions of agent types
  `.claude/agents/the-way-*.md`. Every slice that changes an input to the command runs it at
  the end of its work, handles any obsolete output paths it reports for removal, and commits all
  of its output; its *Goal* names the command and carries the complete action: after changing an
  input, run the command, handle any obsolete output paths it reports for removal, and commit all
  of its output; it also says not to edit the output by hand. *Change* names the command's source
  only when that slice changes it. Each such slice runs the command so that the files it generates
  stand present for that slice's review and the committed output agrees with its sources.
  A change to the part map needed for a file the change adds belongs to the slice that adds that file.
  *Read* is the whole reading of the slice's agent besides those files, since its handoff carries
  what *Read* names — the passages
  copied word for word, the entries and files by their address (WAY-148, WAY-150):
  - the passages of the task, the spec and the plan the slice needs beyond its own section, each as
    `<path>:<first>-<last>` — a whole section, or the lines of the items it needs — followed,
    outside the backticks, by the section's heading written without backticks, so that it can be
    found again once the file changes;
  - the foundation entries "Reading the foundation" selects for the parts the slice touches — their
    decisions and part-map entries, the invariants the slice reaches (WAY-62), the entries these
    link to as far as the slice needs and the glossary entries of its terms — and the entries the
    task names that bear on it: each as a range that contains the complete entry, all fields,
    rationale and rejected options included, since a search hit or paragraph cannot stand for it,
    followed by its identifier outside the backticks, such as `foundations/decisions.md:120-148`
    (WAY-12). The identifier is the entry's address and the range only its size at the plan's base;
    an entry the plan's *Foundation entries* writes is named by its row there, without backticks, as
    Foundation entries, row <n>, with the table's name before the number, since it does not exist yet
    and a new entry gets its identifier only when written. Wherever the slice's section names such a
    row — in *Goal*, *Read*, *Depends on* and every other field, since the handoff's script reads the
    whole copied section — it is named so; two rows as Foundation entries, rows <n> and <m>, or as a
    range after the table's name, as Foundation entries, rows <n>-<m>; and the word `row` or `rows`
    never without that table's name right before it, as in "row 8 and row 9". A quotation that
    *Goal* brings to an entry's new words takes the entry's sentence, since the row's words only
    summarise it. An entry the
    slice changes, and the section of the log a new entry of the slice goes into, is named in
    *Read* by its range as well, so that its size is measured;
  - the guideline files of the parts it touches, each whole, as `product-guidelines/reading.md`
    selects them (WAY-213);
  - a file of code or tests the slice needs, whole or as a range; beside a range stands, written
    without backticks, the name of the function, type or test it covers, since an earlier slice
    may move its lines.

  The orchestrator checks *Read* in its review of the plan and may add to it. Paths are relative to
  the repository root; none, written without backticks, stands for an empty field.
- *Model* sets the class of model the slice's executor works on (WAY-229): `cheaper` than the
  orchestrator's — the default, for a slice that carries settled matters into code, such as applying
  a pattern the spec or the guidelines settle, a rename, or tests from an existing example, and for
  ordinary implementation that takes decisions of its own; `same` as the orchestrator's — for a
  change across many parts; `strongest` available — for one that needs design. A class other than
  `cheaper` carries one sentence of its reason after a dash. Name a class, never a model.
- *Risk* says whether the slice touches a trust boundary — files the part map names as one
  (WAY-48) — or holds an operation that cannot be undone (WAY-13), naming which, both on one line
  where both hold; `none` where it does neither. A slice with a risk gets a review of its own,
  except a plan's only slice, whose review is the review of the whole change; every other slice is
  judged by the review of the whole change (WAY-136).
- *Checks* are commands that can actually run in the product, named with their arguments. A check
  that proves a sentence of prose gone or present searches its words with any whitespace between
  them, line breaks included — from the repository's root, in a POSIX shell such as Git Bash,
  `git ls-files -z -- ':!.the-way' | xargs -0 rg -U` with `\s+` between the words, over the files git
  lists, which leaves out a pinned the-way, `.the-way`, in a product; the check reads the printed
  matches, not the exit code, since `xargs` returns 123 when one batch of files has no match. The
  text wraps where its line ends, and a search line by line passes over a sentence broken elsewhere. A slice that changes behaviour names the test it starts from. They are the
  slice's focused checks — its tests, those of the code it reaches and those of the invariants the
  slice's change may make false, which the planner chooses among the invariants the slice reaches
  (WAY-62) and not all of them — never the product's gate, which the orchestrator runs once on the
  finished change, or which CI runs on the request in its place (WAY-160). They name tests by their
  file, and a directory of tests only where the product's own rules give no smaller selection
  (WAY-441). A slice that writes or
  changes a test carrying a line `decision:`, or a sentence of a decision a test quotes, names the
  foundation check among its *Checks*. A slice that writes an invariant whose *Method* reads `test`
  while a later slice of the same change writes its test (WAY-61) runs in its *Checks* the check of
  the foundation, `elements/common/foundation_check.py` (in a product
  `.the-way/elements/common/foundation_check.py`), with the switch `--skip-test-citations`, as the
  run right after the entry is written that WAY-321 exempts, never a test or a command that runs it
  without the switch, which in the-way is `test_the_way_foundation_passes`, as the compliance
  example of WAY-321 gives it.
- A slice may leave tests of the product failing that a later slice of the same plan makes pass; its
  *Goal* names each such test file and the slice that makes it pass; the plan writes the same test
  into the *Checks* of that slice, and no slice between the two holds it in its *Checks*. A test of
  the *Checks* of that slice that still fails after its change is that slice's failed check, though
  it failed on its base too. The executor of a slice decides by a measure on its slice's base whether a
  failing test is its slice's fault (`task-cycle/change/slice.md`), so the handoff lists no failing
  test; a test that no *Goal* names and that fails on the base, or fails because the slice did what
  its *Goal* asks, goes into the slice's report, and the orchestrator
  gives it an owner by editing the plan before the next slice is dispatched. After the last slice,
  it does so before the review of the whole change.
- A slice that changes what a user sees in the running product leaves the walk of that change to a
  later slice only where the running product does not show the change before that later slice is
  made; a slice whose change the product already shows walks through it itself (WAY-406). The
  *Goal* of the leaving slice names the slice that takes the walk over and the requirements of the
  task it leaves to it, as passages of the task. The section of the slice that takes it over says
  that its walk covers those requirements too, and its *Read* names those passages. Its executor
  draws the cases from them (WAY-407); the plan writes no ready case of that walk. In the-way itself
  no slice has a walk, and a plan leaves none to a later slice (WAY-437).
- Where a slice adds to a function or a file that stands over the threshold of the rule of size in
  the product's coding guidelines, or whose length now and the estimated addition together exceed it
  (WAY-365), the plan begins with a slice that moves a part of that function or file out without a
  change of behaviour, and the slice that adds depends on it. The part moved out can change on its
  own, and each function moved stands with what it changes with, within one file too; where code
  leaves its file, neither of the two files re-exports what the other defines, the imports and the
  tests are pointed at the new places in the move's slice, and the two files do not use each other's
  definitions, those of types alone included, though definitions both use may go into a third file.
  Only where no part can be split off so, write no plan and return the status `blocked`, with a
  question of decision in your report, put as "How a skill asks" of
  `elements/common/way_of_working.md` gives it (in a product under `.the-way/`): the ways are a
  division along a part that a spec designs, an exception in the product's decision on the rule and
  a higher threshold. Read the
  threshold in the product's decision on the rule that the guidelines name, and the size of the
  function or the file from the code, or from the failure of the rule's test run on the base
  in a worktree in your directory for working copies that the dispatch names, which names each
  function and file over a threshold with its size (WAY-361). The move's slice names, in its *Goal*,
  what moves and that behaviour does not change, and its *Checks* are the tests that cover what
  moves. The move is a choice of how to make the
  change, not an open design choice: write it under *Choices* and write no spec for it (WAY-135).
  Where the function or the file does not yet stand over the threshold, write the estimate of the
  addition beside the move there; without that estimate, plan no move ahead of the threshold.
  Where the product's guidelines hold no rule of size, or the rule reads `none —`, this bullet
  asks nothing.
- Order the slices so that each comes after what it depends on; the slices are made one after
  another in that order. *Depends on* names a slice only where this slice uses what that one
  leaves; the order in the plan alone is no dependency. A change of a file that the other slice
  changes is such a use. Two slices change the same file only where one depends on the other.
- No code: no function body, no test body, no text a file will hold. Name what is to exist — a
  file, a function, a command, a field — and what it is to do, and leave the making to the slice's
  agent.
- *Coverage* maps each required outcome and each item of *To do*, and each row of *Settlements to
  record*, to the slices or entries that meet it. A requirement mapped to nothing is a gap in the
  plan, never a question for later.
- *Choices* holds each choice of how to make the change that the plan takes, with the way rejected
  and what it costs if wrong; the orchestrator copies them into the cycle record.

## 4. Check the size of each slice

From the repository root run `python -B <the-way>/task-cycle/slice_size.py <plan>` — in a product
`.the-way/task-cycle/slice_size.py`. Split every slice it reports `too large`, fix every path that
leaves one `unchecked`, and run it again until every slice fits. A slice reported
`fits by ranges of <file>` is no slice to split: its *Read* names the ranges of that file it
changes, its agent changes them by search, and the review of the plan accepts it as it stands. A
slice the script lets through
can still be too large for its agent: it measures only what is read and how many files change.
Since *Read* is the whole reading of the slice's agent, the size it reports is what that agent
reads besides its section of the plan.

Then check whether neighbours would fit together. For every two slices that stand one after another
and that section 3 lets you join, write them as one slice and run the script again. Keep the join
where it reports that slice `fits` or `fits by ranges of <file>`, and otherwise restore the two
slices. Go on until no two neighbours that may be joined fit together, and run the script once more
on the plan as it then stands.
Keep the last report beside the plan as `plan-size.md`.

## 5. Return

Write the full report to the dispatch's report path, including the final size-report path,
guidelines found missing or uncertain, the chosen order's relation to the styleguide example, each
reach beyond the dispatch, each working copy you made, where it stood and that you removed it, or
the remainder with its full path, **Unread material:** each file, foundation entry or passage your
dispatch names that you did not read whole or read in part, with what you read of it, or `none`,
**Searches not found or unclear:** each thing you looked for and did not find or that was unclear —
in the instructions, handoff, task, foundation or product code — or `none`, and any questions still
open
with proposed answers and evidence. Return
under the cycle's file-transfer contract (WAY-148): the status, the plan's path, a one-line check
result naming failed or unchecked work, and the report's path; concerns stand in the report. The
status is `done`; `done with concerns` where the report holds a concern, a reach or a guideline
found missing or uncertain; `questions` where the plan waits for answers, written in the report;
`returned` for an open design choice (section 2); `blocked` for a move where no part can be split
off (section 3); or `reserved` for a reserved choice (section 2), with the report that section gives. The boundary is the finished plan: return
before any slice is made.
