---
name: make-change
description: Use to make the code of one change in a the-way task cycle — as the one author of a change without a plan, as the executor of a planned slice, as the agent fixing a review's findings, or for a correction after the human's remarks on the request. Covers reading, tests, the own-work check, when to return without code, commits and the report.
---

# Make a change

Makes one change of a task for the cycle `implement-task`: the whole change where one author holds
it, one slice of a plan, the fix of a review's findings, or a correction for the human's remarks on
the open request. Another agent reviews the result with
`review-change`; the cycle decides what follows. This skill holds only how the change is made and
reported.

This skill lives in `task-cycle/change/` of the-way. In the-way itself, the-way is the checkout or
worktree the session works in; in a product, it is the product's pinned `.the-way`.

## 1. Read

Your dispatch says which of these you make; read for it as its row gives.

| You make | Read |
|---|---|
| the whole change as the one author | As the one author of a change without a plan, the frozen task document whole, and the spec where the cycle wrote one: you make the whole change. |
| a slice, or the retry of a slice | `slice.md`, for how to read the plan and the task, how to read the failed executor's report, how to decide by a measure on the slice's base whether a failing test is the slice's fault, and what to do when the plan and the code disagree. |
| the fix of a review's findings | `fix.md`, for the findings file, what is not yours to fix, the walk through the running product that a handoff asks of it, the check of each part of a decision's sentence that the fix writes or alters, a finding of a reserved choice or one the return step took over, and what the report of a fix holds. |
| a correction for the human's remarks | For a correction, the human's remarks on the request; each remark binds. Where it alters behaviour a user sees in the running product, `walkthrough.md`, or `ui_check.md` where it alters the look alone. For a correction, the report holds each remark as made, and how. |

Read what your dispatch names; the orchestrator has selected it for your work (WAY-150).

- The dispatch: what you make — the change, a slice by its number, a fix or a correction — the
  worktree, and the report path.
- The foundation entries the dispatch names by identifier, each whole, an entry running to the next
  heading (`###` in the decision log, `##` in the other foundation files), and the guideline files
  it names, each whole (WAY-213). Where you write a foundation entry by following an element's
  `SKILL.md`, as `task-cycle/skill/foundation_step.md` gives, that file selects the reading the entry
  needs.
- Every file you change, whole, before you change it — of a file of the foundation, the entries you
  change and the section a new entry goes into, by the ranges your dispatch names; of a file your
  handoff says the plan's measure fits only by its ranges, those ranges, and you change it by
  search: find each place your change touches by its words and read the passage around it before you
  change it.

Where your change alters what a file states — a count, a name, a list, a path — search the whole
repository for the other places that state it, so that none is left saying the old thing (WAY-420).
Search a phrase of prose with any whitespace between its words, line breaks included: from the
repository's root, in a POSIX shell such as Git Bash, `git ls-files -z -- ':!.the-way' | xargs -0 rg -U`
with `\s+` between the words, over the files git lists; read the printed matches, not the exit code,
since `xargs` returns 123 when one batch of files has no match. Not `git grep`, which reads one line
at a time, since the text wraps where its line ends and a phrase broken across two lines is otherwise
passed over. Where what changed is a rule or a principle and not a count, a name, a list or a path,
other places state it in other words: search by each of its distinctive words alone — the words that
carry the rule, not those every entry uses — in each language the repository writes, and read the
hits, rather than by the phrases you guess it takes. A list of such places that the task, the spec
or the plan gives is where the search starts, not its result.
In a product the search leaves out the pinned the-way, `.the-way`, which the product does not
change. A place counts where it states it as what holds today, an example of a rule of today
included, such as one in a decision's *Verification*; the records of earlier cycles, the
*Rationale* and *Rejected* of decisions and quotations of the old text stay as they are. Report the
search as section 6 gives, and change the places it finds as far as what you make allows:

- the whole change as the one author, or the return step of a planned change: every such place;
- a slice, or a plan's *Foundation entries*: the places in the files of your *Change*, which for
  the entries are the files you write them in; name each other one in your report with its file
  and place, and change it only where the orchestrator sends you back to it;
- the fix of a review's findings, or a correction: every place that states what your fix or
  correction itself altered, and no other the search shows. Another defect you meet, in the search
  or beside it, you do not correct; you name it as section 6 gives.

Code that your change takes over from code that exists goes the same way, as a second case of it
(WAY-420). Merge it, in the same change, with the code you took it from and with every other place
holding the same code that you find; that the merge changes files outside the task does not excuse
you. Code that is similar and deliberately different you leave apart, and where a repeat has
drifted from its source, name the difference in your report before you merge. A file built on the
exemplar of its kind may repeat its shape; repeated code — a function, a helper, a block of
statements — that the part *The rest of the exemplar* of that kind's coding guidelines does not
list as repeated on purpose is code taken over, in such a file too. Where you hold that something is
to repeat and the part does not list it, add it there in the same change. Who merges:

- the whole change as the one author, or the return step of a planned change: you, wherever the
  repeats lie;
- a slice, or a plan's *Foundation entries*: you, where the files of the merge are in your *Change*;
  otherwise name the repeat in your report with each of its files and places, and merge it only
  where the orchestrator sends you back to it;
- the fix of a review's findings, or a correction: you, for the repeat your fix or correction itself
  added.

Where you need something the dispatch does not name — a decision, an invariant, a passage of the
task, the guidelines of a part it did not cover — reach for it selectively: search for its
identifier or a word and read the passage found, a foundation entry whole, never a whole file of
the foundation, and a guideline file whole (WAY-213). Name each such reach in your report — what,
where and why — so that the orchestrator sees the gap in its selection. Where what is missing
still changes what the work means after that reach, return with the status `questions` instead of
guessing (section 6).

When a value in the task, spec or plan does not pass your own reckoning — an example number, a
boundary, a command — say so in your report instead of bending the code to it; the expected value
of a test that the requirement contradicts, or a test you cannot pass by general code, is the case of
section 2. When reading stops
yielding, make an exploratory edit where the change starts, follow what breaks, and revert the edit
before you commit.

As the one author, where the change adds to a function or a file that stands over the threshold of
the rule of size in the product's coding guidelines, or whose length now and your estimate of the
addition together exceed it, make the first commit that changes the code a move of a part of that
function or file out, with no change of behaviour and the tests that cover it passing, and add after
it (WAY-365). Name the move among your choices in the report, with the way rejected and, where the
threshold was not yet exceeded, the estimate beside it; without that estimate written, move nothing
ahead of the threshold. A slice of a plan that needs such a move has it as the slice before it; the
plan gives it.

Whatever you make of section 1 — the whole change, a slice, a fix or a correction — every move you
make because of that threshold takes out a part that can change on its own, and each function moved
stands with what it changes with, within one file too. Where code leaves its file, neither of the
two files re-exports what the other defines, the imports and the tests are pointed at the new places
in the same step, and the file the code left and the file it went to do not use each other's
definitions, those of types alone included; definitions both use may go into a third file
(WAY-365). No move is made ahead of the threshold without a written estimate of the addition: as the
one author you write it, as the paragraph above gives, and a slice, a fix or a correction that
another agent makes moves ahead only where the plan wrote that estimate beside the move. Only where
no part can be split off so, commit what you have and return the status
`blocked`, with a question of decision in your report, put as "How a skill asks" of
`elements/common/way_of_working.md` gives it (in a product under `.the-way/`): the ways are a
division along a part that a spec designs, an exception in the product's decision on the rule and a
higher threshold. Where the product's guidelines hold no rule of size, or the rule reads `none —`,
nothing of this and of the paragraph above applies.

## 2. Tests

- **Test first where it fits.** Where you can name the first failing test in one sentence — a rule,
  a calculation, a contract, a bug to reproduce — write it before the code. Where you cannot —
  configuration, formatting, wiring, prose — write the code and the tests the behaviour needs.
- **A failure is an assertion failing for the expected reason.** A test that stops on a missing
  module, file or function has not failed yet: create the empty function or file first, so the
  test reaches its assertion and fails there. Then make it pass.
- **An invariant's test is seen failing once**, with the command that later shows it passing;
  record both runs as command and exit code. Run it before the code that satisfies it; where the
  code already has the behaviour, break that behaviour for a moment in the worktree, see the test
  fail, and restore the code before you commit.
- **Name the break each test catches.** Before writing a test, name the change in the code that
  should make it fail, and whether that change would be a bug or a deliberate decision. A test only
  a deliberate decision can fail — a constant's value, a message's wording — checks nothing worth
  keeping; test the behaviour that depends on the decision.
- A test whose break is code going against a sentence of a recorded decision holds that sentence,
  and carries the line `decision:` that `elements/decisions/template.md` gives in "Verification"; a
  test that only stands on the sentence — a precondition it asserts, a fixture — holds nothing of it.
  After you write or change such a line, or a sentence of a decision that a test quotes, run the
  foundation check (`elements/common/foundation_check.py`, in a product
  `.the-way/elements/common/foundation_check.py`), as your slice's *Checks* name it where they do;
  an error it shows on your slice's base too is not your slice's, as `slice.md` gives for a
  failing test.
- **Derive expected values without the code under test**: literals and hand-checked examples, the
  input and expected value written out. An expectation the code or its helpers compute passes
  whatever the code does.
- **Test behaviour, not text.** A script is run on chosen inputs and its output or exit code
  asserted; a text that instructs agents is tested by what an agent does with it; prose for people
  gets no test.
- **Exercise the real thing.** Replace only what is slow or outside; never assert on the
  replacement itself.
- Before you finish, mutate the code in your head — a wrong constant or branch, a missing side
  effect, an empty return, unchecked empty or hostile input. A mutation no test catches is behaviour
  left unprotected. Skip this for a part whose mutation tool the product's testing guidelines
  adopt: the reviewer of your change runs the tool there (WAY-253).
- Never weaken an assertion, skip a test or relax a lint rule to make a check pass.
- **A test the requirement contradicts, or one you cannot pass by general code.** Where a test
  expects what the requirement of the task rules out, or you cannot make it pass by code that meets
  the requirement for every input, write no code for the input of the test and change neither the
  test nor its expected value: commit what you have and return the status `questions` (section 6),
  with a question that names the test, quotes the requirement and says what you tried, and the
  answer you recommend. A branch, a returned value or a comparison made for the test's input passes
  the test and leaves the requirement unmet, and the review looks for it (WAY-409). A test that
  checks behaviour the task expressly changes is no such contradiction: change it, and name the
  cause, which lies in the requirement, in your report. The orchestrator answers from the task, the
  spec, a decision or the sentence of an invariant, or the cycle stops for the human (WAY-410).

## 3. Check your own work

- Name the requirement of the task — for a slice, of your slice read against the passages of the
  task your dispatch gives — that your work most likely does not meet, write the check that would
  catch it, run it and report what it showed (WAY-164).
- Before you finish a change that alters what a screen shows, read `ui_check.md`.
- Before you finish a change that alters behaviour a user sees in the running product — a screen,
  an answer of an API, a command in a terminal, data the product shows — or a slice whose section
  leaves a walk to a later slice or takes one over, read `walkthrough.md`. The one author, the
  executor of a slice and the agent of a correction read it; the fix of a review's findings reads
  nothing of it (WAY-406). In the-way itself there is no walk (WAY-437): the same file says what
  stands in its place, and you read it also where your change alters a script that reads the records
  of cycles, the records of sessions or the register of problems.
- A working copy you make to check something — a worktree, a clone, a script, a prepared input —
  stands in your directory for working copies that the dispatch names, and goes before you return,
  as the dispatch's paragraph on working copies gives.
- Run the focused checks of your change. Of the product's tests, you run on the cycle's own system
  only those named by their file (WAY-441):
  - the test files you change, those you write among them;
  - the files that your slice's *Checks* names;
  - a test that failed in a run of CI or of the gate and that you are to fix;
  - where you have no *Checks*, as the one author, the agent of a fix or of a correction or the agent
    of the return step, also the test files of the code you change.

  Run no directory of tests and no pattern that takes a whole directory, such as `tests/sim/*`. This
  holds for the state before your change too. Only where the product's own rules give a directory as
  the smallest selection of tests may you run one, as `python -B gate/run_tests.py <directory>` in
  the-way. Where a plan's *Checks* or your handoff names a directory in another product, do not run
  it, and report that as a mismatch. An agent that merges the target branch into the task branch runs
  the test files in which it resolved a conflict and the test files of the code in which it resolved
  one.
- Run your checks after `git add` of every file your change creates: many checks,
  the foundation check among them, list only the files git tracks, and a run before that passes
  without seeing the new file. The full suite is the cycle's run, its own before the request or CI's
  on the request; do not run it, also
  where a plan's *Checks* or your handoff names it — report that as a mismatch (WAY-160).
- A command that may run longer than your harness keeps its prompt cache — five minutes by default
  for a subagent in Claude Code — runs in the background, and you wait for it in stretches of under
  about four minutes, reading its output between them, and you end your turn only after it has
  ended and you have read its result (WAY-255). A run that has not ended 30 minutes after it
  started you stop and report as unfinished, with its command and the last lines of its output, in
  place of waiting on; the check it stood for is a check that did not run (WAY-255, WAY-160). The
  30 minutes start when the command itself starts, so the time it waits in a queue of the product
  does not count. Where your handoff names a longer limit for a command, that limit holds for that
  command; it gives the time the command took in an earlier run and where that time stands, and is
  at most twice that time. Where that run was stopped, the handoff says so and gives the time it
  ran. Note the time when you start a command that may run long, so that the time your report gives
  for it is read and not guessed.
- Do not wait for a long measurement on whose result your next change does not depend (WAY-441). A
  measurement is long where it runs longer than your harness keeps its prompt cache, as in the point
  above. Leave it to the orchestrator, also where your slice's *Checks* names it: do not start it, and
  write its command and what its result has to show into your report. Where you tune numbers by
  the result, run the measurement yourself and wait for it as the point above gives. Do the same where
  the product gives no place in which the orchestrator can order it.

## 4. When the plan and the code disagree

Where you make a slice, this section stands in `slice.md`.

## 5. When you return without code

Where the work needs a language, a framework, a library, a store of data, a way of logging in or a
place to run that the task, the spec and the foundation do not settle, read
`project-level/technology/reserved_choices.md` (in a product,
`.the-way/project-level/technology/reserved_choices.md`) and follow it before the cases below, also
where the need looks like a choice of how to make the change. A reserved choice is no such choice:
take no part of it and return the status `reserved`, with a report that holds the choice, where it
shows, the limb of the rule that reserves it, what you searched and the ways you saw, and no code
and no diff. Leave the branch for the cycle to reset, the commits of earlier slices included.

Return a report that holds no code and no diff, with the status `returned`, and leave the branch
for the cycle to reset, when:

- the change needs a choice the task, the spec and the foundation do not settle — for a slice, one
  you searched the task and spec for, as section 1 gives, and found unsettled — the choice,
  where it shows, the ways open and what you found (WAY-135); a choice of how to make what they
  settle is yours to make and to name in the report;
- the change or your slice is more than you can hold — where the size lies (WAY-136).

A test that the requirement contradicts, or that you cannot pass by general code, is no third such
case: section 2 gives it, with the status `questions` and your commits left in place.

Where the work cannot go on for a missing fact or permission, it is not returned: commit what you
have made, set the status `blocked` and name the smallest fact or permission missing. The committed
work stays for the cycle to resume or, for a slice's retry, to reset.

## 6. Commit and report

Commit your work before you return; never return an uncommitted change. Do the work yourself;
never dispatch a subagent.

Write the full report to the dispatch's report path:

- **Status:** `done`, `done with concerns`, `questions`, `returned`, `reserved` or `blocked`
  (section 5); the report of `reserved` holds what section 5 gives and no code;
- the files changed, with added and removed line counts, and the commits;
- each check you ran as its command and exit code, the failing run of each test written first and
  of each invariant's test included; each check you did not run, with the reason;
- for each check command that ran longer than 15 minutes, or that you stopped unfinished at its
  limit (section 3), the command, its time and what you saw of whether it can run in parallel,
  such as a switch of its own or the number of cores it used, or that you saw nothing of it: the
  request puts a long check before the human with a proposal to shorten it (WAY-421);
- each long measurement you left to the orchestrator (section 3): its command and what its result has
  to show (WAY-441);
- the own-work check of section 3: the requirement, the check and what it showed; when a check
  failed and passed when run again, both runs as command and exit code, since the passing rerun
  alone would hide the failure from the orchestrator, which relies on the report instead of
  rerunning focused checks;
- as the one author, the executor of a slice or the agent of a correction, for a change that alters
  behaviour a user sees in the running product, the walk of `walkthrough.md` (the fix of a review's
  findings reports no walk): the plan of cases with the verdict of each, where each was checked (the
  system, the browser, the address), what fell wrong, what you corrected and with which test, what
  you did not check and why, the requirements you left to a later slice, and each error outside the
  task's scope; or, where the change alters no such behaviour, that it alters none, with one
  sentence why. In the-way itself, in place of all this: one sentence that the-way has no walk and,
  for a script that reads records, the result of its run on a real record or why it was not run
  (WAY-437);
- each reach beyond the dispatch (section 1): what, where and why;
- each working copy you made: where it stood and that you removed it, or the remainder with its
  full path and the reason it stayed;
- **Other places that state what changed:** the search of section 1 — what you searched for,
  what you found, what you changed and what you only named, each with its file and place, a place
  outside your *Change* named as such, and one you changed there because the orchestrator sent you
  back to it named as changed outside your *Change* — or `none` where your change altered nothing
  a file states. A search that succeeded, one that found no other place included, stands here and
  not under **Searches not found or unclear:**, whose items go word for word into the process
  remarks of the cycle;
- **Other places that state what changed** also holds, where your change took code over, each
  repeat: what you searched for, where each lies, what you merged and what you only named, and the
  difference of a repeat that had drifted;
- as the fix of a review's findings or a correction, **Defects left uncorrected:** each defect
  beside your findings or remarks that you met and did not correct, with its file and place and
  what is wrong, or `none`; the orchestrator carries each into the request's findings outside the
  task's scope (WAY-420);
- **Unread material:** each file, foundation entry or passage your dispatch names that you did not
  read whole or read in part, with what you read of it, or `none`;
- **Searches not found or unclear:** each thing you looked for and did not find, or that was
  unclear, wherever it arose — in the
  instructions, handoff, task, foundation or product code — or `none`;
- with the status `questions`, every question you can already see, each with the answer you
  recommend, a question about a test as section 2 gives it;
- every choice you made with the way rejected and its cost if wrong, every adaptation of section 4,
  and a changed invariant test, named;
- problems as observed, with their evidence; a cause only where you verified it, and how; a guessed
  cause marked as a guess.

Return to the orchestrator only the status, the commits, a one-line check result naming what
failed or did not run, and the report path (WAY-148). Where the work cannot proceed without an
answer, do not guess: commit what you have, write every question you can already see into the
report in one batch, each with the answer you recommend, return with the status `questions`, and
wait to be resumed with the answers. The questions stand in the report, so they survive an
interrupted session. The status `blocked` is for a missing fact or permission (section 5), for a
question the cycle's foundation step leaves to the human, for the question of a move where no
part can be split off (section 1) and for code that proves wrong at a finding the return step took
over (WAY-162).
