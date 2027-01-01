# The description of a request

Read by the orchestrator of `implement-task` wherever it writes or rewrites a request's
description, in step 13, `blocked_stop.md`, `reserved_return.md` and `correction.md`, and by the
agent leading a change to the-way that `agent-instructions/README.md` sends here. Every request of a cycle, blocked, reserved or corrected, has this one skeleton
(WAY-287). The skeleton puts the same thing in the same place in every request, so the human finds
it without reading the rest.

## Write, check, publish

1. Write the description into `.runs/task-cycles/<task-slug>/request.md`, beside the record.
2. Before the form check, read each item of *Needed from you* and of *Fix or let through* against
   the four parts "What an item carries" gives for an item in which the human chooses, and an item
   for a check the human can do by hand against its fifth part as well, and write what is missing.
   The script cannot do this, since it judges no content.
3. Check its form, from the worktree's root — in a product, the path starts with `.the-way/`:

   ```
   python -B task-cycle/request_check.py .runs/task-cycles/<task-slug>/request.md --task <frozen task>
   ```

   `--task` is the frozen task document of the record. The script checks the headings, the three
   groups of *For you to decide*, content or `none` in each section and the block's language, and
   judges no content. The check runs before the request opens, since an agent writing from the
   template can lose or move a section or a group, and nobody would notice until the human reads
   the request; the content is left to the agent that writes it, since a script cannot judge
   whether it is complete and true.
4. Exit 1 lists each problem as `line <n>: <what is wrong and what to write>`. Correct the file at
   each line and run the form check again, until it exits 0. Exit 2 is no error of the form: fix
   the call, or the file that could not be read.
5. Check the same file for private paths (WAY-308, WAY-309):

   ```
   python -B task-cycle/private_paths_check.py .runs/task-cycles/<task-slug>/request.md
   ```

   It lists, as `<file>:<line>: <kind>: <text>`, each absolute path (a drive letter, a home
   directory) and each note link written in double square brackets, the block in the task
   document's language included, and judges nothing else. Exit 1: replace each listed place by the
   path from the repository's root, or by a description of what the note or the place is, the whole
   path to the end of the phrase that names it (a path with a space in it is printed to the
   space), and run both checks again, until both exit 0. Exit 2 is no listing: fix the call, or the
   file that could not be read. Commit messages are not checked.
6. Publish the file that passed, with `gh pr create --body-file` or `gh pr edit --body-file`, or the
   host's equivalent. Each later edit of the description — the record's link by its SHA, a
   correction — is checked again by both checks before it is published. The edit that adds the
   record's link also fills in *Checks* with the runs of the checks on the record and its copy,
   which did not exist when the description was first written. Record the last run of
   each, command and exit code, with the number of runs, in the record's *Request handoff*
   (*Description*). Make each later edit as an edit of the part that changes, not a rewrite of the
   whole file. Where a script or a command has changed `request.md` since your harness last read
   it, read the file again before you edit it — your harness can refuse a write to a file changed
   outside it.

**An error you hold wrong.** The language measure can read a correct block, or a task document
full of quoted English names, as English, and the script itself can err. Where you hold a reported
error wrong, with evidence you can name:

1. Do not change the description to silence it: never write `none` into the block, and never put
   the block into English, on a language error you hold wrong. A cycle that corrected until the
   script passed would remove the block the human reads with nothing saying so, or would never
   open the request.
2. Run the script once more on the final file, so that the error stands as the check's result.
3. Publish that file; the request opens, or stays, a draft. The first line reads
   `**State: draft** — the form check reports an error the cycle holds wrong`, or keeps `blocked`
   where the request is blocked for another cause.
4. Add to *You accept by merging* one item of kind 15: what the script reported, in plain words,
   and why the cycle holds it wrong.
5. Name the check under *Checks*: its command, its exit code and its reported line. A failed check
   is named, never passed (WAY-160).
6. Copy the case into the record's process remarks: it is a matter of the-way's script, not of the
   product.

## The skeleton

The headings stand in this order and at this level; the script holds the same list. A section
with no content reads `none`, and never disappears. The one exception is the heading of the task's
own sections, which is omitted where the task has none (the skeleton's `## <…>` heading). The
three group headings stand in *For you to decide* in every request, each with its items or `none`;
only where no group has an item does the section read `none` alone, with no group heading.

```markdown
**State: <ready|draft|blocked>** — <why, in one sentence>

## What you will see

<the whole change in plain words, what the task announced included>

### Underneath

<one or two sentences on what is under the change>

## For you to decide

### Needed from you

<numbered items, or none>

### Fix or let through

<numbered items, or none>

### You accept by merging

<the sentence that merging accepts these items, then numbered items, or none>

## Cost

<time, models and tokens, review rounds, link to the table of stages>

## How to merge

<the merge that keeps the commits, and why; a line for each long check that an open task speeds up; the reminder of a review of the foundation, where the count asks for it and the backlog holds no open line of the review>

<details>
<summary><"In your language", in the task document's language></summary>

<the state line and the four sections above in the task document's language, their headings
translated; none where the task document is in English>

</details>

## Technical changes

<…>

## Checks

<…>

## Foundation entries

<…>

## Minor findings

<…>

## Findings outside the task's scope

<…>

## <…>

<each of the task's own sections under its own heading, here and only here. Where the task has no
sections of its own, omit this heading altogether: it is not written with `none`>

## Course of the cycle

- **Task and sources:** <…>
- **Process pin:** <…>
- **Spec:** <…>
- **Route:** <…>
- **Plan:** <…>
- **Choices:** <…>
- **Blocking findings left:** <…>
- **Record:** <…>
```

## The two parts and the language

- The whole description is in English. Its **top part** — the state line through *How to merge* —
  is written for the human in plain words, with no file names and no identifiers of entries. The
  **block** repeats the top part in the task document's language, the headings
  translated, the three group headings of *For you to decide* among them, directly after *How to
  merge*; where the task document is in English, the block holds only `none` after its summary
  (WAY-288).
- The **lower part** — *Technical changes* through *Course of the cycle* — holds the evidence for
  agents and for a human who checks closely. Each of its items opens with a sentence a human
  understands without the code: what it concerns, what was not checked or what can break, and how
  much that matters; the places in the code and the identifiers follow.

## The top part

**The state line.** The first line, no heading. `ready` for a request marked ready for review;
`blocked` for a blocked draft, whatever the cause; `draft` for a draft left so for another reason
the line names. After the dash, why, in one sentence; for `ready`, whether any item of *Needed from
you* or *Fix or let through* below waits for the human's answer; what the human only accepts by
merging waits for nothing.

**What you will see.** The whole change in plain words, what the task announced included: in a
product, what its user sees; in the-way, how the work with the process changes. Where the change
alters what a screen shows, the screenshots that the author or the reviewer shows the human stand
here as images, each from the place the product's foundation settles for screenshots, which the
reports name; no file of the repository or of the record's copy is linked as an image (WAY-316).
Where the foundation settles no such place, no screenshot is shown, and *For you to decide* says so.
Of the artifacts of the check only screenshots reach the description: describe motion in words, and
leave logs and outputs in the reports, the cases and verdicts of the walk of an author, of the
executor of a slice or of the agent of a correction through the running product among them. A
screenshot is read at a glance in the description, while logs and outputs are read in the reports by
the agents and the humans who check closely, where they already stand. *Underneath*: one or two
sentences on what is under the change.

**For you to decide.** Everything whose merge needs the human's yes, and nothing else, in three
groups under headings of their own (WAY-287). The three groups stand in every request, in this
order, and a group with no item reads `none`; where no group has an item, the section reads `none`
alone, with no group heading, and that `none` means that nothing below waits for a yes. The items
are numbered in one run from 1 through the three groups, and the numbering does not start again in
a group. Each item says in plain words what the human is asked to accept or answer; an item whose
evidence stands in the lower part ends with a pointer by section and number, such as "(Minor
findings, 3)", never a file name or an identifier. The groups:

- **`### Needed from you`.** Without the human's answer or action the request cannot go on.
- **`### Fix or let through`.** Something the cycle did not do, or did not fix, and that can still
  be done in this request. The human answers: do it in this request, make a task of it, or let it
  through. What "do it in this request" runs for each kind of item stands under that kind below
  and in `correction.md`. Where the thing cannot be done in this request, and for whatever a
  correction left unfixed or undone, the item carries only the question "Make a task of it?"; the
  human who makes no task lets it through by merging (WAY-289). A long check that no open task
  speeds up stands here too, with that question alone (item 18, WAY-421).
- **`### You accept by merging`.** What the cycle did within its authority. The merge is the
  human's agreement, and no item waits for a separate answer. Where the group holds an item, it
  opens with one sentence saying that merging accepts these items and that the human says which
  one does not suit; a group with no item reads `none` alone, without that sentence.

**The kinds of items.** Each kind has a number, and other files name a kind by that number, such as
"item 8 of the template". The number of a kind is not the number of an item in a description, which
runs from 1 in the description. The records of corrections name a kind by its number too, so a
number stays with its kind, and 10 names none today. A kind stands in the group below, and the items of a
group come in the order of their kinds.

*Needed from you*

- **1.** *What a blocked request needs to go on*, from the cause that blocked it (the variants
  below), and the stages the cycle did not run because it stopped there — the return step, the
  reconciliation, the slices not made, the review of the whole change, and any other its variant
  names. They stand here, since they cannot be run until the human decides, and kind 4 does not list
  them again.
- **2.** *Questions*: only those the foundation step allows, which
  `task-cycle/skill/foundation_step.md` says, a reserved choice, a question about a test that no
  source settles (WAY-410), a question of the goal where the code cannot proceed without a change of
  it (WAY-113), and the question of a move where no part can be split off (WAY-365), each put as
  "What an item carries" gives for an item in which the human chooses, from the report of the agent
  that returned `blocked`, `reserved` or `questions`; the recommendation, with its weak point,
  stands where that report holds one.
- **3.** *Human actions*: each action the task document places in the cycle, as the document names
  it, and each effect outside the repository the cycle found that the document does not name, for
  the human to place (WAY-140); from the task's *Human actions*, the Events and the reports. The
  item says what to do, why the request needs it and what happens without it.

*Fix or let through*

- **4.** *Skipped steps and unrun checks*, from the record's *Verification*, Events and *Return
  step*: a stage the cycle skill requires for this change that did not run or was skipped - the
  return step, a review, the reconciliation with the target branch, a slice not made, the gate; a
  check of the final gate run that failed or did not run, save one that fails on the base state too
  (`SKILL.md`, step 10), which stays in *Checks*; a
  check that the reviewer of the whole change lists as not run under **Checks the product gives
  this review:**; a check the change needed that an author reports as not done - a screenshot
  unchecked, a missing state check, a missing own-work check (WAY-164), or a walk through the running
  product
  not performed or a case of it left unchecked, each with its reason, as the report of the author,
  of the executor of a slice or of the agent of a correction gives it, for the state after the
  correction in a description after one (WAY-406); in the-way no walk is due, so none stands here
  and no part of the description speaks of its lack (WAY-437). Where the foundation settles no way
  to the running product, a screenshot unchecked and a walk not performed for that reason stand as
  one item, not two. A check the skill does not call for this change is none, and a check that
  failed and passed again stays in *Checks* (WAY-261). The stages a blocked request did not run
  because it stopped are kind 1's, not these. The answer "do it in this request" runs the step or
  the check that was left out. Where the check an author reports as not done is one the human can do
  by hand, the item carries the steps for it that "What an item carries" gives as its fifth part. A
  check command that an agent stopped unfinished at the limit that held for it (WAY-255) is one of
  these unrun checks. So is a measurement the orchestrator ordered that gave no result before the
  request opened (WAY-441). An item for a run of CI that gave no result (step 12 of `SKILL.md`) says that CI did not
  answer. For a check that had started it says instead that CI gave no result in 30 minutes and how
  long the check had run, whether or not that is long. Where such a command, or a check of CI that
  had started and gave no result, is long (`SKILL.md`, "Long checks"), its item carries what
  `task-cycle/skill/long_checks.md` gives for a check that did not run, and no item 18 and no line
  of *How to merge* stands for it (WAY-421).
  One item of this kind stands in *You accept by merging* and not in this group, and asks no
  question (WAY-406): where resolving a conflict with the target branch, in a cycle or in a
  correction, changed what a user sees in the running product, its look included, the item says that
  no one has seen it in the running product, and names the screen and the place on it, or otherwise
  where to look. Judge it from the conflicts the merge resolved and the reports on that merge. It is
  not written of a part that a case of the walk of a correction made after that merge checked, and
  never in the-way (WAY-437).
- **8.** *Unfixed findings the user or the human will feel, and errors the walk found outside the
  task's scope* (WAY-289, WAY-408): read each Minor finding that no fix made and each finding outside the task's scope, of the review of the whole change and of
  every later review, each defect a fix or a correction left uncorrected and named (WAY-420), and
  each Minor finding and new serious finding of a reverted fix, and judge
  from the whole record — the reports of the walk through the running product and the screenshots
  included — whether the product's user or the human working with the process will feel it. Restate
  each such finding in plain words, with the question whether to fix it in this request, make a task
  of it or let it through; one answer may cover the whole list. The answer to fix it runs a
  correction with one fix and one review of that fix (`correction.md`). In the description after
  that correction, a finding it left unfixed carries only "Make a task of it?", or stays in the
  lower part, as anything else a correction left undone does. The finding stays in its list below,
  with its kind and grade; the judgment decides no fix and no block. Also in this item, with no
  judgment of what is felt, since WAY-408 prevails over WAY-289 here: each error outside the task's
  scope that the walk through the running product found and its author, executor or agent of a
  correction reported instead of correcting, restated in plain words with only the question "Make a
  task of it?", which the human who makes none lets through by merging; it stands in *Findings
  outside the task's scope* below.
- **9.** *Decisions of the task's own sections*: each item of those sections that waits on a yes,
  such as a proposal not applied. The answer "do it in this request" applies the proposal.
- **14.** *An incomplete reading by the review of the whole change* (WAY-287), from the
  **Unread material** of that review's report and of its fix review's, and from the record: where
  the reviewer did not read the index of its whole selection, or itself named a decision concerning
  the change as unread, and the gap was not closed on the way, by the reviewer or a fresh one
  reading what stayed unread: in plain words how many of the decisions of its index it read whole,
  such as "The review of the whole change read 40 of 151 selected decisions whole, and did not read
  the index of the other 111". The answer "do it in this request" has a fresh reviewer read what
  stayed unread. A reviewer that read the index of its whole selection, opened whole the decisions
  concerning the change and named none unread gives no item, since that reading is the practice
  (WAY-150).
- **16.** *Something an entry stands on that the foundation does not hold yet* (WAY-71, WAY-287),
  from the invariants file and the decision log of the tree after the change: each descriptive
  `TODO` — `TODO — <the fact, with its source>` in an invariant's *Rests on*,
  `TODO — <the decision, and where it is expected>` in an invariant's *Derives from* or in a
  decision's *Relations*, `TODO — <what is missing, with its source>` in a decision's
  *Based on* — that stands there; the
  change writes it, keeps it or does not remove it. A `TODO` that closes a value after known entries
  (`<fact> · TODO — …`) is the same gap: one item, naming what is missing alone, not the known
  entries. One item for each gap, in plain words: the rule the invariant states or the question the
  decision answers, and what is missing. The answer "do it in this request" has the missing fact,
  decision or source written in this request; "make a task of it" leaves the gap standing; letting it
  through accepts it on the main branch. A request therefore carries one such item for as long as an
  old gap stands.
- **18.** *A long check that no open task speeds up* (WAY-421; `SKILL.md`, "Long checks"): one item
  for each such check, as `task-cycle/skill/long_checks.md` gives: which check it is, how long its
  longest run in the cycle lasted, how many other gate runs went beside it, and the proposal of a
  task that speeds it up, which says which check is long and whether it can run in parallel. The
  question is "Make a task of it?" alone, which the human who makes none lets through by merging.
- **19.** *A goal the cycle holds not worth its cost* (WAY-113), where the code can be made without a
  change of the goal: in plain words what the goal costs and what it gives, from the reports and the
  record. The question, put as "What an item carries" gives, is whether to change the goal. A merge
  with no answer keeps it. The answer to change the goal runs a correction (`correction.md`); an
  answer to keep it needs none. Where the code cannot be made without the change, the question is
  one of kind 2 instead.

*You accept by merging*

- **5.** *Choices of the cycle beyond the task's content*: a choice the task document, its sources
  and the foundation do not settle, where another answer would change what the product's user sees
  or does, what the human meets when working with the process, or what the foundation binds. Look in
  the spec's *Decisions*, the answers to the task's *Questions carried to cycle* among them; in the
  rows of the questions table answered by an autonomous choice, or by a ruling that reads an item of
  the task wider or narrower than its words; in the departures from the task's wording an agent's
  report names; in a choice of how to make the change whose result the user or the human will see or
  feel, such as the look of a screen the task does not fix; and in a kept row tied to an entry
  already stated, which writes no entry (WAY-134). A row a binding source answered is none, and so
  is a choice of how to make what the task settles, unless its result shows as above; these are the
  count under **Choices**.
- **6.** *Foundation entries the human did not see at the task document*: each with one plain
  sentence of its meaning, repeated in the block in the task document's language (WAY-114) — those
  the foundation step's and return step's reports mark `the cycle's`: entries written from the spec
  or by the return step, corrections the search of the whole foundation made, the part of a
  projected entry the code makes true, a decision split off because a sentence did not fit within
  the limits of a decision, one a kept row is written as included (WAY-05), and a precedence between
  two decisions the cycle recorded, which gives beside its sentence the passages of what the human
  accepted that give the outcome,
  quoted from the report of the step that wrote it (WAY-25). An entry marked `the cycle's` because
  of a pair of examples that its writer added — a *complies* and a *violates* the row or the
  projected entry does not give, which agents will compare later changes with — says so in its
  sentence here, and the pair stands word for word under the entry in *Foundation entries*, as
  that item gives it; a pair kept only until a test of the same change holds the sentence, and a
  link in *Relations*, make no such mark. Entries written whole from rows of
  *Settlements to record*, save one written as a decision so split off, and projected entries written
  whole as approved, are not here; they stand
  under *Foundation entries*. Also here: a guidelines rule with no decision that the cycle found
  itself, named as a rule whose *Decision* reads `none`, with one plain sentence of what it asks for;
  the human accepts it at the merge (WAY-172). Also here: each guidelines rule whose reason the
  change wrote as `reason unknown`, with the reason the agent would give, marked as the agent's
  guess, as a question the human may answer in the review of the request or leave; the question
  blocks nothing, and a rule left unanswered keeps `reason unknown` (WAY-168, WAY-29).
- **7.** *Changed invariant tests, surfaces and Violated marks*, in plain words (WAY-03, WAY-51),
  from the changed files read against the invariants file and the part map, and from the
  record's *Return step*. The writer of this description runs
  `python -B elements/common/foundation_check.py` (in a product,
  `.the-way/elements/common/foundation_check.py`) on the finished change, without
  `--skip-test-citations`, since the gate's run is not kept for it, and reads its `listed:` lines.
  Each invariant listed there for a corrected sentence is named in plain words: what the sentence
  now says, and that the test that checks it was left as it was. Each test that holds a sentence of
  a decision by a line `decision:`, where the change adds, drops or alters the test or its line, is
  named as a changed invariant test is (WAY-03).
- **11.** *Additions to a product's logging scope*: the author finds them in the diff of the change
  to the product's logging-scope rule (WAY-274); each item the change adds to the list of what the
  product logs, in plain words — what it is and which log line carries it. A change that adds
  nothing to that list has no such item.
- **12.** *A relation line the cleaning rewrote* (`SKILL.md`, "The record before it is committed",
  WAY-308), where the check of private paths listed the `Task relation:` line of the record or the
  `Project relation:` line of the task copy and the cycle cleaned it: in plain words which of the
  two lines it was, never its text, and that the reader of a project plan's state may now report a
  conflict for this task.
- **13.** *No screenshot of a changed screen* (WAY-316), where the change alters what a screen
  shows, the author inspected a screenshot, and the product's foundation settles no place for
  screenshots, so the request shows none: in plain words that the screen was looked at and is not
  shown, and that the product has settled no place for screenshots. A screenshot left unchecked for
  want of a settled way to the running product stands in item 4, with the walk not performed for the
  same reason, and takes no item here.
- **15.** *A form error held wrong* ("An error you hold wrong", above): in plain words what the
  script reported and why the cycle holds it wrong.
- **17.** *The cause of a correction* (WAY-287), in the description after a correction: one
  sentence, from the pairs `source · kind` of the correction's line in the record, that says in
  plain words what started the correction — your remarks, your answer to an item of this request,
  or only the refreshing of the target branch — and whether the cycle judged that the task or the
  foundation required what the correction changed, or did not, so that you see that judgment at
  the merge. For `target-branch · none` the cycle judged nothing, and the sentence says so, such as
  "This correction only refreshed the branch from the target branch at your request; nothing else
  changed, and the cycle made no judgment of whether the task required anything." Where a correction
  has two sources, the one sentence carries each pair once, such as "This correction answered your
  remark, and the cycle judged that the task required what the remark asked to change; it also
  refreshed the branch from the target branch at your request, which the cycle judged nothing
  about."

**What an item carries.**

- An item in which the human chooses — each item of *Needed from you* and of *Fix or let through*
  but one that asks for an action outside the repository — has four parts, and the agent that
  writes the description checks every such item against them and fills what is missing before it
  checks the form:
  1. what happens, concretely: who will feel it — the product's user or the person working with the
     process — when and in what situation; with no name of a step of the process and no number of
     an entry, and a name that cannot be avoided followed, at its first mention, by one sentence on
     what it is;
  2. each way open, one by one: what happens once it is chosen, what it costs — time, a round of
     correction with its review, the risk that stays, and what undoing it later costs, in one word
     where it costs nothing — and where it can show up later;
  3. the recommendation, with its reason in one sentence and its weak point in one sentence, as
     "How a skill asks" gives it for a question of decision;
  4. the question, with the answers to choose from.
- An item of kind 4 for a check the agent did not run that the human can do by hand has a fifth part
  after the question: three to six numbered steps for the human — where to go, what to do and what
  the human should see — each in plain words, with no file name and no identifier of an entry, as
  the top part asks. A step may give a command to type, written without the name of a
  file of the repository; where the place or the command cannot be told without such a name, the
  step describes it in words and the item ends with its pointer to the lower part, where the name
  stands. The answers of the item stay the three of "Fix or let through", and the human who checks
  by hand writes a remark after the check. An item for a check the human cannot do by hand has no
  steps. The steps stand in the item so that the human has them where the request asks the
  question, and does not have to ask the agent or look for them in the lower part.
- An item of *Needed from you* that asks for an action outside the repository (kind 3) says what to
  do, why the request needs it and what happens without it.
- An item of *You accept by merging* says what the cycle chose or wrote and why, in plain words,
  and where it had another way, in one sentence why it did not take it.

A bad item and a good one. The bad item leaves the human to ask what happened, who will feel it,
what each answer costs and what the writer would do:

> 1. The return step was skipped on your instruction; merge without it?

The good item, with its group around it, for a change to the restore instruction of a product's
server:

```markdown
## For you to decide

### Needed from you

none

### Fix or let through

1. Some parts of the new restore instruction were never tried: the way back after a failed check,
   a second attempt after a failed one, and the use of the old encryption key. If one of them is
   wrong, whoever restores the server finds out on the day of a real failure, not before. Trying
   them now costs another session on the test server and a round of review; undoing it, nothing.
   Making a task of a separate trial costs a later session; undoing it, nothing. Merging now costs
   nothing today, and the instruction marks each untried part in its own text; undoing it, nothing.
   I recommend letting it through, since the common path was tried from the first step to the last.
   Its weak point: the untried parts are the ones read under pressure on the day of a failure, so a
   mistake in one costs most when it shows. Try them in this request, make a task of a separate
   trial, or let it through?

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. The instruction takes the newest backup by the time of its file, not by the backup log: on a new
   server the log is gone, and that is when someone restores. The price is fetching up to seven
   backups instead of one.
```

The fifth part, for an item about a check the human can do by hand, stands after the question:

```markdown
1. The new page for editing a profile was never opened in a running copy of the product, since the
   agent could not start the product here. If saving fails, whoever edits a profile loses the change
   on the first day. Running the check in this request costs a session with a product that starts
   and a round of review; undoing it, nothing. Making a task of it leaves the page unchecked until
   someone opens it; undoing it, nothing. Letting it through accepts that risk; undoing it, a
   correction after someone has lost a change. I recommend running it in this request, since the page is the one thing the change added. Its
   weak point: the agent could not start the product here, so the session may fail the same way and
   cost a round for nothing. Run it in this request, make a task of it, or let it through?
   The steps of the check by hand, whose result you write down as a remark:
   1. Start the product and open the profile page from the menu.
   2. Change the display name and press Save.
   3. The page should show the new name, and it should still show it after you reload the page.

   (Checks, 2)
```

**Cost.** The time, the models and the tokens from `stages.md`, the number of review rounds, and
the link to the table of stages in the committed record. For a blocked request, the cost so far.
Where an agent could not remove a working copy (`SKILL.md`, "Working copies"), one plain sentence
that a copy of an agent's check stayed in the ignored working directory of the task, that nothing
waits for it and that it is removed by hand or goes when the task's directory goes; the paths stand
in *Checks*. Where the script of step 4 of `SKILL.md` left directories of earlier tasks standing
(the record's item *Directories of earlier tasks kept*), one plain sentence that directories of
earlier tasks still stand because the script could not tell they were no longer needed, that
nothing in this request waits for them and that the human may remove them by hand; their names,
branches and reasons stand in *Checks*.

**How to merge.** A merge that keeps the commits, since the link to the record survives only then;
where the product's rules squash or rebase, that limitation named. For a blocked request, what to do
instead of merging.

Where an open task of the backlog speeds up a long check (`SKILL.md`, "Long checks"), *How to merge*
carries one line for that check, as `task-cycle/skill/long_checks.md` gives, before the reminder of a
review where one stands (WAY-421). The line is no item of *For you to decide*, as it asks for no yes
to the merge, and it repeats in the block like the rest of *How to merge*.

Where the count of `SKILL.md` step 13 reads `reminder: yes` and the backlog holds no open line of the
review of this repository, or the cycle could not read the backlog, *How to merge* ends with the
reminder (WAY-300), in plain words. It says:

- that the foundation has waited for a review through the number of merges the script gives since
  the tag of the last review, or since the start of the history where the script gives no tag;
- that the review is the skill `the-way-review-foundation`, started in a session in this repository;
- that nothing in this request waits for it;
- that the human is asked to add the task of the review to the backlog, and what the task's name
  holds: the name of the skill `review-foundation` and the name of the repository, taken as `SKILL.md`
  step 13 gives it, as in "Review of the foundation of <repository> (`review-foundation`)";
- where the backlog could not be read, that it could not be read.

The reminder is no item of *For you to decide*, as it asks for no yes to the merge, and it repeats
in the block like the rest of *How to merge*. Where the line stands, or the count reads
`reminder: no`, nothing is written about a review of the foundation.

## The lower part

**Technical changes.** What changed and why, by commit or by group of files; the fix for Minor
findings among them, and where the cycle reverted it, its commits and the revert commit (WAY-162).
Each blocking finding that the return step took over and fixed has one line here: what was wrong, its
place and what the return step made for it, such as the test it wrote (WAY-162). The line asks the
human nothing, and the finding takes no item in *For you to decide*.

**Checks.** The gate's command and exit code — where the final gate is the CI run on the last head,
that run, said to be the final gate, and no command of the cycle's own — and, where the gate ran on
the cycle's own system because CI gave no result (step 12 of `SKILL.md`), one sentence that CI
did not answer and the gate ran on the cycle's own system (where a check that started had not ended,
the sentence says, in place of CI not answering, that CI gave no result in 30 minutes and how long
each such check had run), with that run's command and exit code; each check that failed or did not
run by name, and
for a check that failed and passed when run again the number of cycle runs in which it failed and
passed and its rerun's result (WAY-160, WAY-261); where the gate was red, the result of the run of
its failing checks on the base state, with each check that fails there too, which the cycle does not
fix (step 10 of `SKILL.md`); what each own-work check showed (WAY-164); in the-way, where the change
alters a script that reads the records of cycles, the records of sessions or the register of
problems and no real record was there to run it on, one sentence that the script was not run and
why, with no question (WAY-437); where CI runs on the request, its run on the last head, with the
link to the run and each check by name, its conclusion and its time from its start to its end and,
for a red run, the tests that failed, a run that did not report named as a check that did not run
(step 12 of `SKILL.md`, WAY-160), and in a request left blocked for unfinished code, that the result
of the run stands on the request's page and was not waited for; the user-interface states and the
screenshot evidence, a screenshot unchecked for no settled way or the failure of a settled one
included; the form check's last run; the check of private paths' last run on the description and its
last run on the copy of the record, each with its command and exit code (WAY-309); the image check's
last run on the copy of the record, with its command and exit code (WAY-316); the remarks check's
last run on the original and on the copy (WAY-294); the last run of the check of unread material on
the original (WAY-442); each working copy an agent could not remove,
with its agent and its path from the repository's root; each directory of an earlier task that the
script of step 4 of `SKILL.md` left standing, with its name, its branch and its reason, and no
absolute path; each long run of a check (`SKILL.md`, "Long checks"), as
`task-cycle/skill/long_checks.md` gives its evidence.

**Foundation entries.** Each foundation entry the change writes or changes, by its identifier and
one English sentence of its meaning, marked `row <n>`, `projected` or `the cycle's`, save an entry
that takes no mark, as `task-cycle/skill/foundation_step.md` gives; under an entry
marked `the cycle's` because of an added pair of examples, the pair word for word, the *complies*
and the *violates* sentence each as the entry holds it (WAY-12, WAY-114); each topical
section of the decision log that the change opens, with its heading and its one sentence (WAY-18);
each kept row tied to an entry already stated, with that entry (WAY-134); each invariant test the
change alters (WAY-03), each surface it alters and each *Violated* mark it sets or clears (WAY-51).
Each invariant that the foundation check lists for a corrected sentence stands here too, as the top
part's *You accept by merging* gives it, and each test that holds a sentence of a decision by a line
`decision:`, where the change adds, drops or alters the test or its line (WAY-03, WAY-12).
Under each decision stand its unchecked parts: each part of a binding sentence that the change wrote
or altered, or whose invariant it took away, and that no invariant and no test checks (WAY-419). Take
them from **Parts and their checks:** of the reports of the return step and of any later fix. Where no
return step ran, take them from the decision's *Verification*. They ask the human nothing and take
no item in *For you to decide*. A guidelines rule with no decision that the cycle found itself
stands here too, named as a rule whose *Decision* reads `none` (WAY-172).

**Minor findings.** The Minor findings that no fix made — those of the review of the whole change
that its fix left or did not take in, those of every later review, and those a reverted fix tried —
each with the reviewer's words and its place in the code, or a note that the reviewer names none
(WAY-161). Beside them, the new Critical or Important finding of a reverted fix, marked with its
grade and as found by the review of the reverted fix, with the reviewer's words and its place in
the code (WAY-162).

**Findings outside the task's scope.** The findings the reviewers marked outside the task's scope,
each the same way, for the human to choose which become new tasks and to create them (WAY-161),
each defect that a fix or a correction named under **Defects left uncorrected** of its report,
with the report's words and its place, once where the list holds it already (WAY-420), and
each error outside the task's scope that the walk through the running product of an author, of the
executor of a slice or of the agent of a correction reported, with its words and where it showed
(WAY-408); beside them, each check whose file belongs to a part outside the task's parts that failed
in a cycle run and passed again, with its file path, its rerun's result and its counts, and the task
that fixes it, or the proposal of one where none exists (WAY-261).

**The task's own sections.** Each section the task document keeps of its own, under its own heading,
here; what in it waits on a yes also stands in *For you to decide*.

**Course of the cycle.** The labels, in this order:

- **Task and sources:** the task's goal and relation, the source revisions it used.
- **Process pin:** the pin, or where the task moved it, from and to which commit, with the gate on
  that commit.
- **Spec:** whether a spec was written and why, with its link.
- **Route:** the route and its reason; after a discarded attempt, its reason and the agent's report.
- **Plan:** the plan's link and its slices, where one was written.
- **Choices:** the number of the cycle's other choices, with the link to the questions table.
- **Blocking findings left:** each blocking finding left after the review of its fix, with its
  place in the code, its reason and what the fix tried (WAY-162). A finding that the return step took
  over and fixed is not among them; its line stands in *Technical changes*. Each error in the code at
  a finding the return step took over stands here, and so does each finding taken over that no
  review gave as gone or fixed.
- **Record:** the link to the record by the SHA of the commit that adds it.

## The variants

Every variant keeps every heading, save the heading of the task's own sections where the task has
none; a section with no content reads `none`, and a group of *For you to decide* with no item
reads `none` under its heading.

| Variant | First line | *For you to decide* | Lower part |
|---|---|---|---|
| A blocking finding remains (`blocked_stop.md`, WAY-162) | `**State: blocked** — a review finding remained after its one fix` | in *Needed from you*, each remaining finding in plain words, with "Fix it as the finding says, or keep the code despite it?"; what has not run on that code — the return step, the reconciliation, the slices not made | **Blocking findings left**: each with its place, reason and what the fix tried; *Cost* the cost so far with the rounds; *Checks* naming what has not run |
| The code is wrong at a finding the return step took over (`blocked_stop.md`, WAY-162) | `**State: blocked** — the code is wrong where a review had found it right` | in *Needed from you*, the error in plain words: what the code does, what it is to do and who will feel it, with "Fix it, or keep the code despite it?"; what has not run on that code: the rest of the return step, with the other findings it took over, its review, the reconciliation | **Blocking findings left**: the error with its place, and each other finding taken over that no review gave as gone or fixed; *Cost* the cost so far with the rounds; *Checks* naming what has not run |
| A slice failed twice (step 9.4) | `**State: blocked** — a slice failed with two agents` | in *Needed from you*, what failed, in plain words, and what the cycle needs to go on; the stages not run — the review of the whole change, the return step, the reconciliation | **Route**: both failures with the classes tried, each slice made that no review judged |
| A reserved choice (`reserved_return.md`, WAY-269) | `**State: blocked** — the cycle met a technology choice only you make` | in *Needed from you*, the choice, by what the product needs it for; the ways seen, marked as not researched, with no recommendation; what happens next: close the request, and refinement takes the choice as its note | *Technical changes* `none`; *Foundation entries* `none`; *Checks*: each stage not run with why, the gate among them; **Route**: where it showed (stage, task item), the limb of the rule, what was searched, the discarded attempt and its report; *How to merge*: do not merge, close |
| Human actions in the cycle (WAY-140) | `**State: blocked** — waits for your actions outside the repository` | in *Needed from you*, each action as the task names it; each found effect, for the human to place | as an ordinary request |
| A question from the foundation step | `**State: blocked** — needs your answer` | in *Needed from you*, the question as kind 2 gives it | as an ordinary request |
| A question about a test that no source settles (`SKILL.md`, "A question about a test is answered otherwise", WAY-410) | `**State: blocked** — a test contradicts the requirement, or no general code passes it, and neither the task, the spec, the decisions nor the invariants settle which holds` | in *Needed from you*, the question of the agent, in plain words: what the test expects, the sentence of the requirement it contradicts or, where the agent saw no contradiction, the requirement it could not meet by general code, and what the agent tried; the ways open — for a contradiction, the requirement stands and the test changes, or the test stands and the requirement changes; for a test that no general code passes, the requirement is read another way, or the test changes — each with its cost; the agent's recommendation with its weak point; the stages not run — the review of the whole change, the return step, the reconciliation, the slices not made | **Route**: where it showed (stage, slice), the test's name and place, the agent's report and its commits, which no review has judged; *Technical changes*: the code made so far; *Checks*: the gate's run on the cycle's own system and each stage not run with why; *How to merge*: do not merge, answer the question |
| A question of a move where no part can be split off (WAY-365) | `**State: blocked** — no part can be split off a function or file over the size threshold, or about to pass it` | in *Needed from you*, the question of the agent, in plain words: what the code that was to grow does and why no part of it can be split off; the ways open — a division along a part that a spec designs, which discards the code made so far and starts again from the spec, an exception in the product's decision on the rule, a higher threshold — each with its cost, that of undoing it included; the agent's recommendation with its weak point; the stages not run — the review of the plan, the plan's *Foundation entries*, the review of the fix or of the correction that asked, the slices not made, the review of the whole change, the return step, the reconciliation | **Route**: where it showed (stage, slice), the function or file and its place, the agent's report and its commits, which no review has judged; *Technical changes*: the code made so far, `none` where none was made, as where the planner returned the question; *Checks*: the gate's run on the cycle's own system and each stage not run with why; *How to merge*: do not merge, answer the question |
| A question of the goal where the code cannot proceed without a change of it (WAY-113) | `**State: blocked** — the code cannot be made without a change of the goal` | in *Needed from you*, the question as kind 2 gives it; the stages not run | **Route**: where it showed (stage, slice), the agent's report and its commits, which no review has judged; *Technical changes*: the code made so far, `none` where none was made; *Checks*: each stage not run with why; *How to merge*: do not merge, answer the question |
| An impossible task | `**State: blocked** — <the smallest missing fact or permission>` | in *Needed from you*, that fact or permission; never partial work presented as complete | **Route**: the ways tried |
| A correction (`correction.md`) | the state after the correction, with what started it in the why, named from the sources of the pairs that item 17 gives: "corrected for your remarks" only where a remark started it, "corrected for your answer to an item" where an answer did, "refreshed from the target branch at your request" where only that did, and with two sources each in its words | the items as they stand after the correction, each in its group, its new choices included, and the pairs of the correction as item 17 in *You accept by merging*; a remark is no item, since it binds; what a correction left unfixed or undone, whether it ran on an answer to item 8, 4, 9, 14, 16 or 19, carries only "Make a task of it?" | *Course of the cycle*: each correction with the link to its remarks and its reset base; *Cost* across all sessions |
| A correction met a reserved choice | `**State: blocked**`, as for a reserved choice | as for a reserved choice | *Foundation entries* as in the request's previous description |
| A form error held wrong (above) | `**State: draft** — the form check reports an error the cycle holds wrong`; a request blocked for another cause stays `blocked` and gains only the item | in *You accept by merging*, item 15: the reported error in plain words and why the cycle holds it wrong | *Checks*: the form check's command, exit code and reported line |
| A draft for another reason | `**State: draft** — <reason>` | the reason as an item of the group it belongs to, such as a skipped step (item 4) in *Fix or let through*, written as "What an item carries" gives | as an ordinary request |
