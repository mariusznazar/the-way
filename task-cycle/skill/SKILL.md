---
name: implement-task
description: Use to take one ready the-way task to a reviewable pull or merge request — through a spec where the task leaves an open design choice, one author without a plan where the change fits one agent or a plan of slices made one after another, review by agents that did not make the change and the product's full tests — or to apply corrections for the human's remarks to its open request. Requires subagents. The human reviews the request, not intermediate steps.
---

# Implement one task

Drive one task from `ready for cycle` to a reviewable pull or merge request. You are the
orchestrator: you dispatch each stage to an agent of its own, keep the cycle record, and run the
loop of slices and the end of each code review yourself. The agents use the-way's methods of their
stages — `write-spec`, `plan-task`, `make-change` and `review-change` (WAY-125). Answer their
questions from the task, its sources, the product's current foundation and code, and keep every
answer and its evidence in the record. The person who requested this cycle has delegated
intermediate choices to you; never label your answer as that person's approval.

The cycle has one ordinary human contact: the request. Do not pause for design, spec, plan,
implementation or review questions. Stop early only when the required outcome cannot be made under
the available evidence, capabilities and binding rules, when a blocking finding survives the one
fix a code review allows and the return step does not take it over, or the code proves wrong at a
finding it took over ("The end of a code review"), when a slice's executor fails after its
one retry (step 9), when an agent's question about a test that contradicts the requirement, or
that it cannot pass by code that meets the requirement for every input, is settled by no source
(WAY-410), or when the question of a move made for the rule of size, where no part can be split off,
is settled by no source (WAY-365). A slow step, a failed test or an unclear way to make the change is work to resolve,
within that one retry for a slice, not a reason to ask the human, save the question about a test
or of a move that no source settles. Where a binding rule
reserves a decision to a human and the code cannot proceed without it, open a blocked draft request
with the evidence and stop.

## Inputs and authority

1. Read the task document in full. Require `Status: ready for cycle` and every human action its
   *Human actions* places before the cycle done (WAY-124); those it places in the cycle step 4
   takes up. Its `Project relation:` sets the sources: an independent task needs no project; a plan
   member requires its approved plan item, dependencies and assignments; a source-only task uses
   the approved project settlements it names without taking plan work. Its *Decisions in play*
   names the decisions it touches, and its *Settlements to record* what its refinement settled for
   the foundation (WAY-134). If a source changed since the task was accepted, reconcile the task
   against it and record the effect; stop only when the required outcome can no longer be
   established.
   Before a plan member's cycle starts, read `task-cycle/skill/plan_member.md` and follow it.
2. Name the task `<task-slug>` first: for a task of a project plan, its name in the plan (WAY-147);
   for any other, the name the cycle gives it. Every gate run of the cycle, the first included, writes
   its times to the record directory of that name, so the name is known before the first run.
   Read the product's `AGENTS.md`, verify that the pinned the-way checkout matches the product's
   gitlink, and follow the product's git and test rules. Where the task moves the pin to a commit
   it names, move it now, before anything else of the cycle (WAY-34): create the task branch and
   record its base as step 4 gives, clone the-way at that commit into
   `.runs/pin/` of the worktree, run the installer from that clone as `installation/README.md`
   gives, and commit the gitlink with everything the installer rewrote, and the removal
   `installation/README.md` asks for, as the task branch's first commit; then delete the clone, as
   "Working copies" below gives. No author makes that commit and no slice holds it. Then read this
   skill again from the worktree's `.the-way` and go on under the new pin: every later reading,
   dispatch and script of the cycle comes from it. The skills of the-way read `.the-way` from the
   directory their agent works in, so each handoff has the agent work from the worktree's root and
   names its stage's method by its path in the worktree's `.the-way`. Run the product's gate on that
   commit on your own system, as step 10 gives its local run, through `task-cycle/gate_times.py`, at
   once, since no request stands yet and CI cannot stand for it. Where that run is red, run its
   failing checks on the base state, as step 10 gives. A check that passes on the base state is work
   the task carries, made under the new pin:
   step 4's judgment counts those checks, and steps 8 and 9 hand them on with the task and check
   their coverage as they check its items. Every reset of the task branch to its base stops at that
   commit. The review of the whole change checks that commit: it holds only the gitlink, at
   the commit the task names, and what the installer owns: the `the-way-*` entry points in
   `.claude/skills/` and `.agents/skills/`, the `the-way-*.md` definitions of agent types in
   `.claude/agents/`, in `AGENTS.md` the block between its markers, and the
   removal of `.claude/rules/the-way.md` where an older pin installed it.
   Read the foundation by "Reading the foundation" in `elements/common/way_of_working.md`, and of
   the product's guidelines what `product-guidelines/reading.md` gives the orchestrator: the header
   of every file and the kind index, and a file whole only where a judgment or a question of the
   cycle turns on its content. Both are for the parts the task's required behaviour changes: you
   select from them what each agent reads (WAY-150, WAY-213), and they serve the judgments of step
   4. A finding of the guidelines' reading takes the route the procedure names.
3. Require a harness that can dispatch subagents, and the methods of the stages in the pinned
   the-way, four files: `task-cycle/spec/SKILL.md` (`write-spec`), `task-cycle/plan/SKILL.md`
   (`plan-task`), `task-cycle/change/SKILL.md` (`make-change`) and
   `task-cycle/review/SKILL.md` (`review-change`). The name labels its method here and in the
   record; an agent reaches the method by its file's path, never by calling a skill. Each stage
   agent reads the `SKILL.md` of its stage's method whole, and a file the method names, one beside
   that `SKILL.md` included, only when the step or
   variant that names the file comes; you read this skill and no method you do not conduct. Without
   subagents this cycle cannot run in that harness.

The cycle writes only in the task's worktree, the working copies of its agents included ("Working
copies" below), and changes nothing outside the product repository, except the fast-forward of the
checkout and the removal of the directories of finished tasks, both in step 4, the account of the
request named below, the screenshot shown to the human, which goes to the place the product's
foundation settles for screenshots ("Working copies" below), and the registry of running gates that
`task-cycle/gate_times.py` keeps in the user's `~/.the-way/`, a directory of empty files that holds
no content of the cycle; reading
outside it stays with the agent (WAY-140). A remark about the-way,
the user's agent instructions or another repository goes into the record's process remarks, never
into the request. The remarks stand in the one form `task-cycle/record_template.md` gives. Before
every commit that adds the record, "The record before it is committed" below has a script add to them
what the stage reports give under **Searches not found or unclear** (WAY-260, WAY-294), and cleans and checks the copy it commits (WAY-308, WAY-309, WAY-316). The
account of its request is the cycle's own: in the task's line in the backlog
the product names (WAY-107), found as `project-level/backlog_place.md` gives, the cycle may add the
request link and set the task's state.

## Start and record

4. Answer two questions about the change the task requires, recorded under *Two questions at
   start* (WAY-13):
   - Does it touch a trust boundary — files the part map names as one, which take in data from the
     network, keys, the deployment or files from outside (WAY-48)? Then every code review of the
     cycle is told so, and checks crafted input at that boundary.
   - Does it hold an operation that cannot be undone? Then the cycle prepares it and never performs
     it, every code review checks that the change only prepares it, and the human performs it after
     deciding at the request. Treat a security-sensitive action the same way where the product's
     rules reserve its authorization to a human; where it is needed to finish the task, the request
     opens blocked.

   A yes adds the reviews aimed at that risk, those of the slices the plan marks with it included;
   neither answer removes anything: every change, whatever its size, gets the product's tests and a
   review by an agent that did not make it. Only a human sets a task to return knowledge instead of
   a change.
   In the same reading, settle whether the task leaves an open design choice (WAY-135). A row of
   *Settlements to record* or a projected entry the task carries settles its entry, an invariant's
   included; an entry that follows from the change with no way left open, such as a part-map line
   for a file the change adds, is no choice. Judge first whether such a choice is a reserved choice,
   as "Design and execution choice" gives: then no spec is written, no route is judged, and once
   this step and step 5 have set up the branch and the record, `task-cycle/skill/reserved_return.md`
   takes over. Where any other open design choice stands, the cycle writes a spec (step 6).
   Otherwise judge from the task document, and from the checks the move of the pin broke where step
   2 moved it, whether one agent can hold the change (WAY-136): if so, select one author without a
   plan and set its class of model by the measure a planner uses for a slice (WAY-229) — `cheaper`
   than yours by default, ordinary implementation that takes decisions of its own included; `same`
   as yours for a change across many parts; the `strongest` available for one that needs design —
   recording a class other than `cheaper` with its reason under *Author*; if it needs division,
   select planning (step 8). Record the finding, the route and their reasons; write no preliminary
   plan and run no slice-size script to judge.
   An effect outside the product repository is made only by a human, through a human action
   (WAY-140): for those the task document places in the cycle, prepare what the repository allows
   and list them in the request, which opens as a blocked draft; an effect the cycle finds that the
   document does not name joins that list for the human to place, and opens the request the same
   way.
   In the-way itself, first bring the checkout the session works in up to the remote target branch,
   one of the two changes the cycle makes to checkouts outside the task's worktree: fetch,
   and where it stands behind, fast-forward it when it is on that branch with a clean tree and no
   local commits, then start again from the entry point that started the cycle; where it cannot
   fast-forward, stop and say so. A cycle started from a copy that stands behind its remote reads an
   older skill and entry point with nothing to show it, so a copy that cannot be brought up to date
   is shown to the human instead of being worked from.
   Then remove the working directories of finished tasks, the other of the two changes (WAY-375), in
   the-way itself after that fast-forward and in a product at once: run `python -B
   task-cycle/remove_merged_worktrees.py --apply --target <target branch>` from the root of the
   repository (in a product, the path starts with `.the-way/`), `<target branch>` being the remote
   branch the request merges into, named without the remote. The script removes a directory only
   where its tree is clean, every commit of it is on the remote, its branch is merged and it belongs
   to a cycle, and it removes no branch; a correction after review does not run it. Record in the
   Events its command and exit code. An exit code other than 0 stops nothing: 1 says a removal
   failed, 2 that the script itself failed, as when its fetch did; record the message and go on.
   Take from its output the lines under "Directories of cycles that stay for a human decision", each
   a directory of a cycle that it kept, with its name, its branch and its reason and with no
   absolute path, and hold them until step 5 makes the record: they go to the record's item
   *Directories of earlier tasks kept* and, as `task-cycle/skill/request_template.md` gives, to the
   description, the way a remainder of an agent's working copy goes (WAY-373). A directory outside
   every cycle shows only in the script's output.
   Create a task branch from the current target branch under the product's git rules, in an
   isolated worktree where its instructions and tools allow; only a correction after review reuses
   a branch. Never overwrite another worker's changes or let two writing agents edit one worktree at
   once. Record the base commit. Keep a frozen copy of the
   task document with its original path and its approval date or source commit. Where step 2 moved
   the pin, the branch and its base already stand.
5. Keep the name `<task-slug>` that step 2 gave the task. Create the ignored record
   `.runs/task-cycles/<task-slug>/cycle.md` in the task's worktree from
   `task-cycle/record_template.md` of the pinned the-way and fill it as its sections give, the
   directories of earlier tasks that step 4 kept among them; it is the cycle's only log (WAY-148).
   Keep each full handoff and report beside it in `reports/`, with secrets and personal data
   removed; never copy diffs or files git holds — name the commits.
   Append each event before the dispatch that depends on it, so that another session can resume
   from the record, the worktree and the commits. Record every question, answer and choice with the
   option rejected, its cost if wrong and what used it; no hidden reasoning and no output bearing
   secrets. The record stays out of commits until step 12.

Write each dispatch's full handoff to a file in `reports/` whose name holds `handoff`; the message
names that file and only what routing needs (WAY-148). Begin each report file's name with the stage
or the agent's role, the word `report` after it if at all (`author-report.md`, not
`report-author.md`): Claude Code refuses a subagent's write of a file whose name starts with
`report`, `summary`, `findings` or `analysis`, answering that subagents should return findings as
text. The handoff therefore says that the report file is the input of the cycle's scripts
(`task-cycle/remarks_check.py` reads it), the case that note leaves open. Where an agent refuses the
write all the same, it returns its report whole as its answer; save it unchanged at the report path
and record the refusal, with the agent's model, in the events table — never in the report, whose
first line stays the agent's. The handoff gives the user's delegation, the worktree, the method of the stage by the path of
its `SKILL.md` in the pinned the-way, the stage and its boundary, the paths and commits of the
frozen task and of the spec and plan where they exist, the answers of step 4, the name of the
agent's directory for working copies, and the report path, and copies word for word the first
paragraph of "Working copies" below (WAY-148). It tells the agent that `cycle.md` and the other
files of the cycle's record directory — other agents' handoffs, reports and findings — are not its
to read unless its handoff names them. The agent reads that `SKILL.md` whole, and a file it
names, one beside it included, only when the step or variant that names the file comes (WAY-125);
no handoff tells it to read at the start every file its method names. Where that `SKILL.md` opens
with a table of variants, the handoff names the agent's variant in the words of its row: under
`make-change`, "the whole change as the one author", for the one author;
"a slice, or the retry of a slice", for a slice's executor and its retry;
"the fix of a review's findings", for a fix;
"a correction for the human's remarks", for a correction.
The agent of the plan's *Foundation entries* and a fresh agent of the return step take none of its
rows, and their handoff names their stage instead. For the foundation step, the handoff names
`task-cycle/skill/foundation_step.md`, and for the return step `task-cycle/skill/return_step.md`
with it, since the return step writes as the foundation step writes, each by its path in the
pinned the-way; the agent reads each whole, and the `SKILL.md` of an element, at the path
`task-cycle/skill/foundation_step.md` gives, when it writes an entry of that element. For a review,
it gives the range to review and the author's report. For a fix, it
gives the findings file, which you write in the reviewer's words from the review's blocking
findings, and, after them, the
Minor findings of the review of the whole change within the task ("The end of a code review"); the
fix's range runs from the reviewed head, and the review of the fix also gets the fix report. The
message that dispatches or resumes the agent of a fix, and the
one of the review of that fix, names the findings file by its path in `reports/`, as
`reports/<file>.md`, besides the handoff that names it, as do the message of a correction after
the human's remarks and the one of its review, which name the file of the remarks,
`reports/correction-<n>-remarks.md`, and no other message does: the audit of the process ties a turn
to its fix round by that path (WAY-438). No handoff tells an agent to run
the product's gate; its run is yours or CI's (step 10, WAY-160). Where the handoff of the review of
the whole change limits the checks to run, it names each check the product gives that reviewer that
the limit holds back, and says who runs it and when.

In Claude Code, dispatch each stage agent as an agent of one of the pinned the-way's two types:
`the-way-author` for the one author of a change without a plan, resumed or replaced on the same
branch, and `the-way-stage` for every other stage agent. Neither has the skill tool: the handoff
gives the path of every method, and a skill that a method names by its name alone is read as a file
too, as `task-cycle/skill/foundation_step.md` gives. Where the agent types that your dispatch tool offers hold no such type — another
harness, or a session started before `.claude/agents/` held the definitions — dispatch the stage as
you would without them, and write in the record's row of that dispatch that it ran without its type
and why (WAY-370).

You decide what each agent reads, and its handoff names it (WAY-150, WAY-213): the foundation
entries by identifier — those of the task's *Decisions in play*, and the decisions, invariants and
linked entries of the parts the agent's work touches, selected by "Reading the foundation"; the
guideline files of those parts, each whole; and the passages of the task, its sources, the spec
and the plan it needs.
The designer and the reviewer of the spec, the planner, the one author and the reviewer of the whole
change read the whole frozen task, since each works on the whole. What a slice's executor and the
reviewer of a slice get stands in `task-cycle/skill/planning.md`, which step 8 names. Requirements
and values stay in their own files: copy a section of the plan, spec or task into the handoff word
for word, never restated in other words, and name its file as its address (WAY-148). The reviewer
of the whole change selects its own foundation and guidelines, by the parts of the change, and an
agent writing a foundation entry reads as the element's `SKILL.md` gives. You alone read
`cycle.md`: an answer or choice that binds an agent goes into its handoff or the message that resumes it.

Wait for an agent through the harness's completion notification or one blocking wait at the
longest duration its live tool contract and active instructions permit. In Codex, use
`collaboration.wait_agent` where exposed, or the harness's equivalent. In Claude Code, a foreground
`Agent` call blocks where the current mode allows it; a background or resumed agent reports by
completion notification, so yield the turn when only that result remains and resume on it, without
claiming the cycle complete. Renew a bounded wait only after an actual timeout or interruption
leaves work pending, handling a returned question first. Do not list agents, poll their status or
sleep between checks. Record the mechanism and any limit.

Each agent writes its full report to its report path as its method gives it and returns its status,
its commits, a one-line check result naming what failed or did not run (an agent of `write-spec`
runs no test or other check and returns no check result), and the report's path; its
questions and concerns, each reach beyond its handoff, its **Unread material** — what its handoff
names, or for the reviewer of the whole change its own selection, that stayed unread or was read in
part, or `none` — and **Searches not found or unclear** — each thing looked for and not found or
unclear, or `none` — stand in the report (WAY-148, WAY-260). A run that a report says its agent
stopped as unfinished at the limit that held for it (WAY-255) goes into the record's Events with
its command, and the check it stood for is entered as one that did not run, which the request names
and never reads as passed (WAY-160). Where a command that a handoff names lasted more than 15
minutes in an earlier run, name in that handoff a longer limit for it: at most twice the time of
that run, with that time and the place where it stands (WAY-255). A run that an agent stopped counts
with the time it ran, and only where its output shows that it moved forward until it was stopped,
such as a growing number of checked mutants or of finished tests. The handoff then says that the run
was stopped. A stopped run that shows no such progress gives no longer limit, and its check stays
one that did not run. A check whose report gives a time of more than 15 minutes goes into
the record's *Verification* with its command and that time ("Long checks"). In every report read
its checks, reaches, unread material, searches and working copies, and in the report of a fix or a
correction its **Defects left uncorrected**; read the rest of it where the status is other than
`done`. A reach shows where your selection fell short: add what it found to the handoffs that
follow. Where a report says that something its handoff names stayed unread or was read
in part, decide before you act on its status: resume the agent to read it, carry the gap into the
handoff of the next agent able to judge it, or record an autonomous choice saying why it bears on
nothing the agent judged. Going on at the status alone would let an unread decision pass through a
stage that looks complete, and an error hidden in it would reach the request. Write that decision,
with what stayed unread, in the slice's row of *Slices*, or for any other
agent in *Events*, and run the check of unread material before the next dispatch, as
"The check of unread material" gives (WAY-442). A decision the
reviewer of the whole change knows from the index and did not open whole, as WAY-150 gives, is no
gap. Where the change touches code or tests, a report of the review of the whole change that lacks
the list of the checks the product gives it, or that names `guidelines/testing.md` as unread or read
in part, always goes back to its reviewer. Under `make-change` the status is `done`,
`done with concerns`, `questions`, `returned`,
`reserved` or `blocked`; under `plan-task` it is `done`, `done with concerns`, `questions`,
`returned`, `reserved` or `blocked`; under `review-change` it is the report's first line, `PASS <sha>`,
`FAIL <sha>` or `questions`; under `write-spec` the designer returns `questions`, `done` or
`reserved` and its reviewer `PASS` or `FAIL`. A check a report says it ran carries its command and
exit code; a report missing either returns to its agent for repair before dependent
work, and a claim that tests passed does not repair it. A report that lacks its **Unread
material** or its **Searches not found or unclear** (WAY-260), save one returning
`questions`, or a `make-change` report of `done` or `done with concerns` without its own-work check
(WAY-164), returns to its agent for repair the same way (WAY-148); `none` is an answer, a missing
section is not. The section of unread material stands apart from the account of what the agent
looked for, because that account goes into the process remarks word for word and an unread file
usually concerns one change, not the process. An agent that returns `questions` gets your answers as
step 6 answers the
designer's — from an approved source, otherwise, except for a reserved choice, the smallest
reversible reading that fulfils the task, recorded as an autonomous choice — and is resumed, with
no mechanical check and no review until it returns its work.

A question about a test is answered otherwise (WAY-410). Where the agent names a test that
contradicts the requirement of the task, or that it cannot make pass by code that meets the
requirement for every input, quotes that requirement and says what it tried, as
`task-cycle/change/SKILL.md` (section 2) gives, answer it only from the task, the spec, a decision or
the sentence of an invariant, quoting the passage that settles it in the answer and in the record;
the smallest reversible reading never answers it. Where none of the four settles it, the code
cannot proceed without the human: read `task-cycle/skill/blocked_stop.md` and stop the cycle by it.

`blocked` is for a missing fact or permission, for a question the foundation step leaves to the
human, for the question of a move made for the rule of size where no part can be split off
(WAY-365), and for code that proves wrong at a finding the return step took over, which stops the
cycle as "The end of a code review" gives (WAY-162): supply the fact or permission where a source
gives it and resume the agent; for a slice's executor that no source can
help, step 9 gives one retry and then its stop; otherwise open the blocked draft request, the
question or the missing fact or permission in its section for the human's decisions, as step 13
gives. The question of a move, which is neither a fact nor a permission, gets no retry of its own,
since WAY-365 stops the work for the human where no part can be split off. Where no source settles
it, read `task-cycle/skill/blocked_stop.md` and stop the cycle by it at once.

Advance on the short return, the record, the paths and the commits; do not load a stage agent's
sources, full report or diff again merely to go on (WAY-148). Read the sources and the relevant
report before you answer a question or verify disputed or incomplete evidence, and correct a stale
path or commit range against the worktree, recording the correction. An agent sends its questions to
you and returns at its boundary, never starting the next stage or seeking human approval. Each
go-ahead you give a stage is provisional, never the human's approval; by merging the request, the
human accepts the foundation entries the cycle writes that were not accepted with the task document
or at the readiness approval, which the request puts before the human (WAY-114).

## Working copies

An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own
directly under the ignored `.runs/` of the task's worktree, the directory its handoff names; never
in the system's temporary directory, in the scratch directory of a session or in the main checkout
of the repository. In a product, a worktree or checkout made to run checks gets its `.the-way`
populated, and the dependencies those checks need installed as the product's own rules give,
before they run; otherwise they fail for that reason. The screenshot that a screenshot tool, such as the Playwright server, saves by
itself under its session's directory is moved into the agent's directory and the original removed,
except a screenshot that is shown to the human: that one goes where `task-cycle/change/ui_check.md`
says, to the place the product's foundation settles for screenshots, and into the agent's directory
only where no such place is settled. The files that a product's own tools and tests make by
themselves are no working copy of the agent and stay outside this rule. Before the agent returns,
each time it returns, it removes its copy — a worktree with `git worktree remove --force`, then
`git worktree prune` — keeps in `reports/` beside its report what the report needs, the input and
command of a probe that shows a finding among them, and states in
the report where each copy stood and that it was removed. Where a removal fails, the agent finishes
all the same and names in the report the remainder, with its full path and the reason it stayed. It
removes a copy, as any directory, by its path written out in full in the command, never through a
shell variable: an empty variable turns the removal on the directory the shell stands in.

Never let a build run in a worktree while anything else builds or runs tests there, whoever started
it: the build replaces the files the other loads. Before you dispatch an agent that will build while
another still works in the task's worktree, wait for the first to return, or have the new one build
in a checkout of its own.

The handoff gives the directory as `.runs/<name>/`, where `<name>` is the agent's stage or role and,
where the cycle dispatches that stage more than once, a counter, such as `author`, `planner`,
`executor-3`, `review-whole` and `review-whole-2`. No two agents of one cycle share a name, a
resumed agent keeps its own, and `task-cycles` and `worktrees` are never a name. Your own copies
stand the same way: the clone of step 2 in `.runs/pin/` and the checkout of the base state of step 10
in `.runs/base/`, each removed when its use ends. The report of every agent holds the line on its
working copies, and you read it when the agent returns, as you read its **Unread material**. A
remainder that a report names, or that your own removal leaves, stops nothing: write it into the
record's item *Working copies left*, and into the description under *Cost* and *Checks* as
`task-cycle/skill/request_template.md` gives, so that the human sees it; it goes when the task's
directory goes.

## Design and execution choice

Only an open design choice calls for a spec (WAY-135). A change one agent can hold is made by one
author without a plan, also when it writes foundation entries or follows a reviewed spec; a change
needing division gets a plan (WAY-136). Both routes reach the same outcome through the same
reviews, tests, return step and request.

No stage of the cycle settles a reserved choice, you included (WAY-268), and no spec is written for
one (WAY-135). Where an agent returns `reserved`, or where the task at step 4, an agent's question
or a report of `returned` needs a language, a framework, a library, a store of data, a way of
logging in or a place to run that the task, the spec and the foundation do not settle, read
`task-cycle/skill/reserved_return.md`, which checks the choice against
`project-level/technology/reserved_choices.md` of the pinned the-way, and follow it before you
answer or go on.

6. Where step 4 found an open design choice, or an agent returned one (below), dispatch a fresh
   designer with `write-spec`, the frozen task, the choice and, after a discarded attempt, that
   attempt's report. It writes `spec.md` in the record's directory. While it returns `questions`,
   answer each from an approved source where one answers it; otherwise, except for a reserved
   choice, choose the smallest reversible reading that fulfils the task, note the ways and the price
   of being wrong, record it as an autonomous choice and resume the designer. Never widen the task.
   It returns `done` with the spec, before any plan or code.
7. When the designer returns `done` with the spec, read `task-cycle/skill/spec_review.md` and
   follow it: the spec's review by a fresh agent, and the route judged again after it.
8. Only on the planning route, read `task-cycle/skill/planning.md` and follow it: the planner's
   dispatch, the review of its plan, and what each slice's handoff carries.

An agent that meets an open design choice while it makes the change or a fix returns `returned`
with a report and no code: the choice, where it shows, the ways open and what it found (WAY-135). A
choice of how to make what the task and the foundation settle is none; the agent makes it and names
it, and you enter it in the questions table. Check that the report holds no code and keep it.
Record the attempt's last commit and the files it
changed, then discard the attempt, its foundation entries included, by resetting the task branch to
the recorded base — to the commit that moved the pin where step 2 moved it. Record the discard
and its reason, an open design choice, under *Discarded attempt* as `task-cycle/record_template.md`
gives it, and continue at step 6; after the spec's review, step 7 chooses the route again.

A one-author change that proves too large returns `returned` with where the size lies. Keep the
report, record the attempt's last commit and files, discard the whole attempt and its foundation
entries by resetting the branch to its base — to the commit that moved the pin where step 2 moved
it — and dispatch the planner at step 8 with the frozen task, any reviewed spec and the report
(WAY-136). Record it and its reason, the size, under *Discarded attempt* as
`task-cycle/record_template.md` gives it.

A slice that proves too large for its executor returns the same way. Record its last commit and
files, reset the branch to the slice's base and have the planner split that slice; the slices
already made stay. Record it under *Slices returned too large*, as `task-cycle/record_template.md`
gives it, a sub-item of its own where a slice of the cycle was returned too large before, that slice
rewritten as a sub-item too, as the template gives it.

## Execute, verify and review

The foundation step writes the entries the task carries, as `task-cycle/skill/foundation_step.md`
gives: its agent — the one author with its code, or on the planned route the agent of the plan's
*Foundation entries* — reads that file, which its handoff names. Read it yourself when an agent
returns `blocked` with a question for the human, and at step 7 for a finding that the spec
contradicts a decision.

The spec's designer and reviewer, the planner, the writer of the plan's *Foundation entries*, the
return step of a planned change and every other reviewer work on no class cheaper than yours
(WAY-229).

The strongest class available is the model a probe fixes, in every cycle and again in every later
session of its orchestrator, a correction's included, before that session's first dispatch of the
strongest class — the one author, an executor or the retry of one on that class, or a review on it,
whichever comes first (WAY-229). Dispatch a small agent of the type `the-way-stage`, with the
description `model probe <n>`, asking it only to answer `ready`, on the candidate model, and run
`python -B task-cycle/cycle_stages.py` of the pinned the-way, naming your session as step 12 gives,
with no `--output`: the row of its table named by that description gives, in its column *Subagent
model*, the model that agent worked on. Where your tool does not name a subagent's row by the
description, the row of the probe's agent is the one whose start in the table's section of start
times is that of its dispatch. The row gives a model, and it matches the candidate where it is a model
of the candidate's family, an older version of it included. The first candidate is the model the
human named at the start of the cycle, in the arguments of the entry point that started it, which
the probe checks like any other; where none was named, the strongest model your tool for dispatching
agents offers. Where the row gives a model of another family than the candidate, the harness
substituted one: dispatch a new probe on the next model down that your tool offers, and go on so. The
first candidate that a probe's agent worked on as asked is the model fixed, and every dispatch of the
strongest class in the session asks for it. Never take it from the list of allowed models in the
session's settings, which you do not see, from the name of the strongest model of the family, or
from the model an earlier session fixed, and ask the human nothing (WAY-227). Before the first
dispatch of the class in the session, write under *Strongest class* of the record each try of the
session, with the model asked for and the model the row gives, and the model fixed. Where the harness
cannot choose a model, dispatch as it allows and record that the class was not applied.

9. Make the change and have it reviewed.
   - **One author.** Dispatch a fresh author of the type `the-way-author` with `make-change`, on
     the class of model you set
     for it (step 4) and the harness's model closest to it, as sub-step 2 of the planned route
     gives for a slice, recorded under *Author* — with the frozen task, any reviewed spec and the
     checks the move of the pin carried (step 2). It does the foundation step with its
     code and returns before review; where the change touches a user interface, it reads the
     styleguide's example of the order of work as an example (WAY-213). Keep it for the fix and
     the return step, on its class (WAY-229); where the harness cannot resume it, a fresh author
     of the same class on the same branch takes its place, recorded under *Author*.
   - **Plan.** Where the plan lists *Foundation entries*, write slice 1's base first, then dispatch
     a fresh agent with `make-change` for those entries, recorded in the row `Foundation entries`
     of *Slices*; slice 1's range starts at that base, so whichever review judges slice 1 covers
     the entries. Before you dispatch slice 1, settle each place its report names outside the
     files of its entries as `task-cycle/skill/planning.md` gives (WAY-420). Then make the slices
     one after another, in the plan's order. For each slice:
     1. write its base, from `git rev-parse HEAD`, in its row of *Slices* before you dispatch it;
     2. dispatch a fresh executor with `make-change`, on the class of model the slice's *Model*
        sets (WAY-229) — `cheaper` than yours, `same` as yours or the `strongest` available, on
        the harness's model closest to it, and for `strongest` on the model the probe fixed,
        recorded in the slice's row; where yours is the strongest, `same` and `strongest` are one
        class; where the harness cannot choose a model, dispatch as it allows and record that the
        class was not applied — with the slice's section of the plan copied word for word and what
        its *Read* names, as the handoff paragraph above and `task-cycle/skill/planning.md` give;
        the handoff lists no failing test, since the executor measures each test that fails for
        it on its slice's base (`task-cycle/change/slice.md`);
     3. when it returns `done` or `done with concerns`, check mechanically: a clean worktree, a
        non-empty range from the base to its head, the changed files against the slice's *Change*
        (each path pattern there covers every changed file it matches)
        and, for slice 1, the plan's *Foundation entries*, and each check of the report with its
        command and exit code, and for each failing test it names the result on the slice's base,
        its **Unread material**, its **Searches not found or unclear**, its **Other places that
        state what changed** and its own-work check.
        A long measurement that the report leaves to you has no exit code, and that is no gap of the
        report (WAY-441).
        Uncommitted work returns to the executor to commit, and a check without
        its command or exit code, a failing test named without its result on the base, or a report
        missing one of these sections, returns the report for
        repair (WAY-148, WAY-164, WAY-260); any other mismatch goes as
        information to the review that judges the slice and does not return it; a test that no *Goal*
        names and that its report shows failing on the base too, or failing because the slice did
        what its *Goal* asks, and a place outside the
        slice's *Change* that its report names as stating what the slice altered, or a repeat it
        could not merge within its *Change*, are handled as
        `task-cycle/skill/planning.md` gives, and a file outside *Change* that a report names as
        changed there because you sent its agent back to it, the agent of the plan's *Foundation
        entries* in the range of slice 1 included, is no mismatch with *Change*.
        The mechanical check fails where the range holds no commit, or where a repair the
        executor was sent back for is left undone;
     4. an executor that returns `blocked` for a fact or permission no source supplies, reports a
        failing check of its slice — by the measure of `task-cycle/change/slice.md`, a test that
        fails on the slice's base too is none, save a test that an earlier slice's *Goal* announces and the
        slice's own *Checks* hold (WAY-136) — or
        fails the mechanical check gets one retry (WAY-229): record
        its last commit, reset the branch to the slice's base and dispatch a fresh executor one
        class higher — `cheaper` to `same`, `same` to `strongest` — with the failed executor's
        report and what failed. The retry goes through sub-steps 3 and 5 as any executor does.
        An executor that returns a question about a test, as the paragraph on a question about a
        test gives it — a test the requirement contradicts or one it cannot pass by code that
        meets the requirement for every input — gets no retry although a check of its slice
        fails: a stronger class does not settle what the requirement is, and the reset discards
        the slice's work; where no
        source settles the question, the blocked draft request opens at once, as that paragraph
        gives (WAY-410). The question of a move where no part can be split off (WAY-365), returned
        with `blocked`, calls for no retry either; an executor that returns it and also reports a
        failing check of its slice gets the retry above (WAY-229).
        A test that passes on the slice's base and fails because the slice did what its *Goal* asks
        is a gap of the plan, not a failed slice, where the executor's report gives its result on the
        base and shows the cause in the code or by a probe. It gets no retry. Before the next slice
        is dispatched, edit the plan: add the test to this slice's *Goal* and to the *Checks* of the
        slice that repairs it, or add the file to this slice's *Change* and send the same executor
        back; record the choice. After the last slice, do this before the review of the whole change.
        A cause the report only presumes you check yourself first; where it does not hold, the retry
        above applies.
        An executor of the strongest class that fails, or a retry that fails, stops the cycle: read
        `task-cycle/skill/blocked_stop.md` and follow it;
     5. where the slice's *Risk* names a trust boundary or an operation that cannot be undone,
        dispatch a fresh reviewer with `review-change` on that range and the slice's number, with
        the executor's selection; for slice 1 the handoff names the plan's *Foundation entries* as
        part of the range and gives the report of the agent that wrote them beside the
        executor's. A `FAIL` gets one fix and one review of the fix, as "The end of a code review"
        gives; keep its Minor and out-of-scope findings in its row for the review of the whole
        change. Every other slice goes on after its mechanical check, and the review of the whole
        change judges it (WAY-136). Where the slices with no review of their own are more than one
        reviewer of the whole change can compare with their sources — as in a change that rewrites
        many entries of the foundation from many notes — the orchestrator may dispatch a fresh
        reviewer with `review-change` on groups of them in the plan's order, as for a slice with a
        review of its own, and records the grouping and its reason.

     A plan of one slice skips the review of the slice: the review of the whole change is its one.

     On a plan of more than one slice, you order all the product's tests in CI, where the product
     lets them be started there by hand on a branch and says how: after each merge of the target
     branch between slices, without waiting for the result, and after the last slice, with a wait
     before the review of the whole change (WAY-441). At the first such merge, or after the last slice
     where there was none, read `task-cycle/skill/ordered_runs.md` and follow it, a red result
     included.

   On either route, where a report lists a long measurement that its agent left to you, read
   `task-cycle/skill/ordered_runs.md` too, and order the measurement and take its result as it gives
   (WAY-441). The report of a fix or of a correction made after the review of the whole change counts
   as well.

   Then the review of the whole change: a fresh reviewer that made none of it, on the strongest
   class available, the model the probe fixed (WAY-229), with
   `review-change`, on the range from the task's base to the head, with the frozen task, any spec
   and plan, each slice's range and whether it had a review of its
   own, the report of each executor whose slice had none with any mismatch its mechanical check
   passed on, the report of each executor whose slice took a walk over, also where that slice had
   a review of its own (WAY-406), the report of the agent that wrote the plan's *Foundation
   entries* where slice 1 had no review of its own, and the Minor and out-of-scope findings of the
   slice reviews (WAY-164); where
   the task moved the pin, it is told of that commit and given the checks the move carried. It
   selects its own foundation and guidelines, judges every slice that had no review of its own, and
   names for each blocking finding the slice it comes from, or that it comes from none (WAY-136).
   The reviewer reads the full diff of the range it reviews. For progression use the changed files
   with their line counts and the review's first line; read the evidence only when a question about
   a finding needs it, never to change a reviewer's grade or scope. The independent reviewer already
   reads the change for correctness, so repeating that read in coordination costs attention. The
   Minor findings of this review within the task are fixed before
   step 10, as "The end of a code review" gives (WAY-161).
10. The final gate is the product's gate on the reviewed change (WAY-160), the fix for its Minor
    findings included, or the code a revert of that fix leaves. Where CI runs on the request that
    step 12 opens, its run on the head pushed last is that gate: the product holds a file of CI
    configuration that starts a run on a request into the target branch (on GitHub, a workflow on
    the event `pull_request` for it). Then run no full gate on your own system here, nor after
    step 12's merge with the target branch; take step 11 on the reviewed change, and step 12 waits
    for the run. Where no CI runs on the request, run the gate yourself on the reviewed change. The
    same local run is made where step 12 finds that CI gives no result within 30 minutes, for a
    request left blocked for unfinished code (`task-cycle/skill/blocked_stop.md`) and for the run
    on the commit that moved the pin (step 2), none of which
    has a CI run to stand for it. A local run goes through the script of the pinned the-way:
    `python -B task-cycle/gate_times.py --output .runs/task-cycles/<task-slug>/gate_times.md -- <the
    product's declared gate command>`, the command after `--` given as the product's rules declare
    it (the-way's is `python -B gate/run_tests.py`; in a product the script's path starts with
    `.the-way/`). Every run of the gate on your own system goes this way: the run on the commit that
    moved the pin (step 2), this run, and the runs of step 12 and of a stop in a blocked request that
    this step governs. A time that a script reads from the run cannot be copied
    wrongly, and a change to the script shows in the files, where a change to an agent's habit leaves
    no trace. Where CI is the final gate, write into the record's *Verification* now, before the
    copy of step 12 is made, a row that says that the final gate is the CI run on the request's last
    head, that the cycle has no local time of it, and that its result stands in *Checks* of the
    request's description and not in the copy. The gate's output passes through unchanged. The
    script's exit code is the gate's, and the orchestrator records it with the command as before; an
    exit code 2 that comes with an `Error: gate_times.py:` line on stderr is the script's own
    failure, not the gate's, and the orchestrator does as step 12 gives for a measuring script.
    Record its command, exit code and the failures it names under *Verification*, with each check that failed or
    did not run by name; an unrun check is unchecked, never passed.
    Where the gate is red, on your own system or in CI, run the checks that failed - tests, the
    linter and any other check of the gate - and no others on the base state. That tells a fault of
    the change from a fault already there. The base state is the last commit of the target branch
    that the task branch already holds, `git merge-base HEAD origin/<target branch>`: before the merge
    of step 12 the commit the cycle started from, after it the commit merged last. Run the checks in a
    separate checkout of that commit in `.runs/base/` of the worktree, made and deleted as "Working
    copies" above gives, and write the result into *Verification*. The run only diagnoses, and it
    turns no red result green (WAY-160). The cycle does not fix a check that fails there too; the
    request names it in *Checks*.
    Start a local run once step 11's
    return step and any review of it are done, on the tree they leave: the return step needs no
    result of the gate, so one run covers both, and the CI run on the head that step 12 pushes starts
    after it as well. Where the gate then fails and its fix changes code, the return step
    compares that fix's range too. The authors' focused checks are not rerun merely to go on;
    a change, a failure or disputed evidence calls for the affected
    checks again, by the agent that owns them. Repeating a completed check for coordination spends
    time without checking another state, while a changed state or an unresolved failure needs new
    evidence. A check that fails in a cycle run and passes when run
    again follows the product's rule on flaky tests (the testing guidelines' *Flaky tests*,
    WAY-243): rerunning serves only to diagnose what makes it flaky, never to make a gate run pass.
    Apply this rule even when the product has no *Flaky tests* section in its guidelines. The red
    result of the first run of the gate on the final tree, a CI run's included, stays the result of
    the gate, also where the check that failed is a flaky test outside the task's scope that passes
    when run again: the cycle does not stop for it, and the request names that test and the task
    that will fix it, or proposes that task where none exists (WAY-261).
11. Take the return step: the author resumes for it, on its class (WAY-229), or on the planned route
    a fresh agent with `make-change` takes it, on no class cheaper than yours. What it compares and
    writes stands in `task-cycle/skill/return_step.md`, which its handoff names. Where the return step
    takes over findings ("The end of a code review"), copy each into that handoff in the reviewer's
    words, with its line **For the return step:**. Put them in the handoff itself and in no findings
    file, since the audit reads the path of such a file as a fix round (WAY-438). Where the return
    step commits anything, or took over a finding, a fresh reviewer on the strongest class
    available, the model the probe fixed (WAY-229), reviews its range with `review-change`, against
    the task, the entries the return step writes or corrects and the findings it took over, which
    the handoff of this review gives word for word too. Record the result under *Return step*.

## The end of a code review

Every code review of the cycle — of a slice, of the whole change, of the return step, of the
reconciliation with the target branch and of a correction — is made by an agent that did not make
the change, with `review-change`, which holds its grades, its criteria for appearance and for
guideline examples, and what blocks. The reviewer alone grades and scopes: the
handoff names no finding wrong, Minor or outside the scope, though it may carry the author's
evidence on a contested finding, and you move no finding from one kind to another (WAY-161).

A review whose first line is `PASS` sends the change on without a fix, save for the Minor findings
of the review of the whole change (below). A finding the reviewer marks outside the task's scope is
not fixed, whatever its grade, and a Minor finding of a slice review, of the return step, of the
reconciliation with the target branch or of a correction is not fixed either; outside the slice
reviews, each goes to its list in the lower part of the request's description (step 13) with the
reviewer's words and its place in the code, or a note that the reviewer names none.

The review of the whole change differs in its Minor findings (WAY-161). Each that its report lists
and the reviewer has not marked outside the task's scope is fixed before the request opens; a Minor
finding of a slice review that the report does not list is not, and stays in the request's list. Cut
these Minor findings from the report in the reviewer's words, and write them into the findings file
after the blocking findings, if any.

Dispatching a fix is acting on the status of the review, after a `FAIL` and after a `PASS` with
Minor findings alike. Where the reviewer's report names material that stayed unread, settle that gap
first, in one of the ways "Start and record" gives, and put the findings of a completed reading into
the same findings file, for the same one fix. The handoff of the fix, or of the review of that fix,
is no place to carry the gap to. A `FAIL` gets one fix and one review of that fix (WAY-162); you
never overrule a blocking finding or skip its fix. The author or executor whose work the findings
concern fixes them with `make-change`, given the findings file, runs the affected checks again and
answers with evidence a finding it holds wrong; where the harness cannot resume it, or the findings
concern several slices, a fresh agent on the same branch, given the task and the findings, fixes
them. The fix of a slice's findings runs on the class of the executor whose work stands, of findings
in several slices on the highest of their classes, of a planned change's finding of no slice on
yours, and of the one author's findings on the one author's class (WAY-229). A Minor finding names
no slice, so it changes neither the agent nor the class that the blocking findings set. The same
reviewer, or a fresh one given its report where it cannot be resumed, reviews the fix range once. A
new Critical or Important finding in the fix counts as one that remains; a Minor finding that
remains after the fix, or that the review of the fix finds new, does not block, and goes to the
request's list.

A `PASS` of the review of the whole change that lists Minor findings within the task gets one fix
for them alone and one review of that fix (WAY-161, WAY-162). The one author, resumed, fixes them
on its class, as it would fix a blocking finding; on the planned route a fresh agent with
`make-change` fixes them on yours, since they name no slice. The same reviewer, or a fresh one given
its report, reviews the fix range once, as above. Only a new Critical or Important finding in the
fix fails that review. When it does, revert the fix's commits, in a revert commit on the branch so
that they stay in history, and run no third round: the code is then the code the review of the
whole change accepted, and the request opens on it, not blocked, with no review of the revert
itself. The Minor findings the fix tried and the new finding stand in the request's list of Minor
findings, the new finding marked with its grade and as found by the review of the reverted fix, with
the reviewer's words and its place in the code; step 13 judges it like any unfixed finding
(WAY-289). Where the fix passes its review, the Minor findings it fixed are no longer unfixed, and
those it left, or that its review found, go to the list.

Each defect that the report of a fix or of a correction names under **Defects left uncorrected**
goes into the list of findings outside the task's scope in the request's lower part, with the
report's words and its place, once where the list holds it already, and step 13 judges it like any
unfixed finding (WAY-420, WAY-289).

When a blocking finding remains after the review of its fix, in any of these reviews, a slice's
included, read `task-cycle/skill/blocked_stop.md` and follow it, save in this one case (WAY-162). In
the review of the fix after a `FAIL` of the review of the whole change, look under each blocking
finding that remains or is new for the line that begins **For the return step:**. Where the line
stands under every one of them, the cycle goes on and the return step takes them over (step 11). One
finding without the line stops the cycle. You look only whether the line stands there, and judge
neither the line nor the finding.

The review of the return step gives each finding taken over as gone or remains. One that remains
blocks, and gets the one fix and the one review of that fix as above. Its findings file gives the
finding with its line **For the return step:**. Where the return step or the agent of its fix returns
`blocked` because the code is wrong at such a finding, or the review of the return step writes under
one the line that begins **The code is wrong here:**, dispatch no fix: read
`task-cycle/skill/blocked_stop.md` and follow it at once.

## Long checks

A run of a check is long where it lasted more than 15 minutes, one slowed by other gate runs beside
it included, or where an agent stopped it unfinished at the limit that held for it (WAY-255): 15
minutes is half of the usual limit of 30 minutes, so the human learns of a check well before its
result is lost. The
runs you read are each run of the gate on your own system, in `gate_times.md` of the record; each
check of CI on a head you waited for, from its start to its end (step 12); and each check command
whose time an agent's report gives, or that you ran yourself beside the gate, noting its start and
end and, where it took longer than 15 minutes, writing its time into its row of *Verification* once
it ends. Before you write or edit a description while a run of the cycle is long, read
`task-cycle/skill/long_checks.md` and follow it, so that the request puts each long check before the
human with a way to shorten it (WAY-421); where no run is long, the description says nothing of it.

## Request and handoff

12. A cycle that stops in a blocked request by `task-cycle/skill/blocked_stop.md` follows that file
    instead.
    Otherwise, where a measurement you ordered (`task-cycle/skill/ordered_runs.md`) had no result when
    its review started, look for the result once more first, and do with it as that file gives
    (WAY-441). A fix that it calls for is then made and reviewed before the rest of this step.
    Then fetch, and where the log of the remote target branch holds a number that a new
    decision of the task branch bears, renumber the task's decisions first, as "The renumbering of
    the task's decisions" below gives (WAY-403). Then merge the remote target branch into the task
    branch; where that changes the reviewed code, have a fresh reviewer review the merge, and the
    renumbering commit with it, with `review-change`, with a dispatch that asks
    whether the two sides still hold together and names the foundation entries the merge brought in
    that bear on the parts the change touches (WAY-150), and have the agents that own the affected
    checks run them. Where step 10 had the gate run on your own system and the final tree differs
    from the one it checked, run the gate again on it as step 10 gives; where CI is the final gate,
    run none, the merge included. Record how long each stage took, which models did it and how
    many tokens it used: run `task-cycle/cycle_stages.py` of the pinned the-way with `--output
    .runs/task-cycles/<task-slug>/stages.md`, naming every session of this cycle's orchestrator, a
    correction's included, by its transcript path or id; Claude Code holds the current session's id
    in `CLAUDE_CODE_SESSION_ID` and Codex in `CODEX_SESSION_ID`. Beside it, run
    `task-cycle/cycle_measures.py` of the pinned the-way with `--output
    .runs/task-cycles/<task-slug>/mechanism_measures.md`, naming the same sessions in the same way: it
    counts the context and the prompt cache of the cycle's agents and, for each agent, the bytes of
    the decision log and of the index of decisions that entered its context and how many times each
    entered it, which show what the reading of the foundation costs (WAY-339). Where
    `task-cycle/cycle_stages.py`, `task-cycle/cycle_measures.py` or `task-cycle/gate_times.py` ends
    with exit code 2 and an `Error:` line, record the command, the exit code and the `Error:` line
    under *Verification* of the record and, in the request's *Checks*, as a check that did not run;
    fix the call where the call was wrong and run it again; never write the file by hand. A cycle
    whose file stays missing stays missing, and the record's *Verification* tells it from an earlier
    cycle. Where `stages.md` stands, set in the record, from its table, here and in each stop that
    runs the script, the model each agent actually worked on: in the rows of *Events*, in the rows of *Slices*, and under *Author*, the
    model the row names is the one the table gives for that agent's stage, never the name asked
    for, and where the two differ the row gives both, as `asked for <model>, worked on <model>`
    (WAY-229); where the file stays missing, the rows keep the model asked for, marked so.
    Write and check the description by `task-cycle/skill/request_template.md` as step 13 gives, and open the request from it as a draft by the pull or merge request route the
    user already chose. Write its URL into the record, then take "The record before it is
    committed" below: it copies the whole record directory to `docs/task-cycles/<task-slug>/` on
    the task branch and cleans and checks the copy. Commit it, commit its removal immediately after
    and push, so that the request's changed files show only the change and the target branch never
    holds the record. Never force-push: a rejected push is investigated. Put the link to the
    record, by the SHA of the commit that adds it, never by branch name, into the description, and
    in the same edit fill in under *Checks* the runs of the checks on the record; check it again
    by the template's checks, which include the check of private paths, and edit the request with
    it. Where CI runs on the request, which is open for review or waits only for human actions in
    the cycle, its run on the head you pushed last is the final gate (step 10): wait for it, as the
    host's tool gives it (on GitHub, `gh pr checks <request> --watch`), for at most 30 minutes from
    the push of that head. Read each check of that run as the host gives it (on GitHub, `gh api
    "repos/{owner}/{repo}/commits/<head>/check-runs?filter=all&per_page=100" --jq '.check_runs[] |
    [.name, .status, .conclusion, .started_at, .completed_at] | @tsv'`): its time runs from its
    start to its end, and the time in a queue is none of it, so read its start only where its status
    says it has started (`in_progress` or `completed`); a check still running when you stop waiting
    counts from its start to that moment, and one that has not started, or that the host gives no
    start of, has no time. Write the result of the run — the link to it, each check by name, its
    conclusion and its time, and for a red run the tests that failed, read from its log — into
    *Checks* of the description, with what a long check adds ("Long checks"), in an edit that the
    template's checks, the check of private paths included, pass before it is published (WAY-309),
    and into *Verification* of the original record (WAY-160).
    The committed copy of the record holds the row that step 10 wrote, which says that the final
    gate ran in CI and where its result stands, and the result's row only for the runs before its
    own head: the run on the head that removes the copy comes after it, and no pair of commits is
    repeated to bring that row in. A red
    result is a failed gate, handled as step 10 gives: the failures that the base state does not show
    are fixed, the fix reviewed as
    "The end of a code review" gives, the record's pair of commits repeated with the reports of the
    fix, and the wait repeated on the new head, in which no gate runs on your own system, save a
    check outside the task's scope that passes when run again, which step 10 leaves to WAY-261: the
    cycle goes on, and the description names that check and the task that fixes it, or proposes that
    task. A run that gives no result within the 30 minutes — no check starts, a check stands in a
    queue, a check that started has not ended, or the host does not answer — is a check that did not
    run, named under *Checks* and never read as passed: run the gate on your own system as step 10
    gives its local run, on the tree of the head you pushed last, record its command and exit code,
    and write into *Checks* that the gate ran on your own system and that CI did not answer; where a
    check that started has not ended, CI did answer, so write in place of the latter that CI gave no
    result in 30 minutes and how long each such check had run, in the same words wherever the
    description speaks of that run, its item of *For you to decide* among them (WAY-160). Record that
    local run in the original record alone; its time reaches no copy. The cycle
    never stops for the host, and a red local run is handled as a red CI result is. Mark the
    request ready for review unless the description's first line reads `blocked` or `draft`; a
    request waiting for human actions in the cycle stays a draft marked `blocked`. Do not merge.
    Keep the worktree for corrections; it stands until the task's branch is merged, and the script
    of step 4 removes it at the start of a later cycle.
13. Before you write the description, count the merges since the last review of the foundation: in
    the worktree's root (in a product, the path starts with `.the-way/`), after a fetch that brings
    the tags, run `python -B task-cycle/review_reminder.py origin/<target branch>`; where the script
    ends with exit code 2, record its message under *Verification*, write no reminder, since the
    count is unknown, and put the count among the checks not run in the section for the human's
    decisions (WAY-287). When its last line reads `reminder: yes`, read the product's backlog as
    `project-level/backlog_place.md` gives and look in it for an open line of the review of this
    repository: a line whose name holds the name of the skill `review-foundation` and the name of
    the repository, what open means being the rules of the task place (WAY-107). The name of the
    repository the request merges into is the last segment of the address of its remote `origin`,
    without `.git`, or, where it has no such remote, the name of the directory its main checkout
    stands in; it is the same in every cycle and in every worktree, whatever the `## Backlog`
    section names. Where no such line stands, or
    the backlog cannot be read, the description's *How to merge* carries the reminder as
    `task-cycle/skill/request_template.md` gives it. Where the line stands, the description says
    nothing about a review of the foundation. The cycle adds no line to the backlog and changes none
    but the line of its own task (WAY-140); the reminder blocks nothing, and every request the cycle
    writes or rewrites gets it while the count and the backlog ask for it (WAY-300). Where the last
    line reads `reminder: no`, the description says nothing about a review of the foundation. Record
    the output under *Verification*. Where a run of the cycle so far is long ("Long checks"), read
    `task-cycle/skill/long_checks.md` and follow it as you write the description. Write the
    request's description into `.runs/task-cycles/<task-slug>/request.md` by
    `task-cycle/skill/request_template.md` of the pinned the-way, which holds its sections, where each
    takes its content from and the variants of a blocked, reserved or corrected request; check its
    form with `task-cycle/request_check.py` and its text for private paths with
    `task-cycle/private_paths_check.py`, and correct it until both checks pass, as the template
    gives, and publish it from that file (WAY-309). Recover the task's parts from its
    frozen task and changed files through the part map when preparing the request, and keep that
    classification as evidence with the check, not as a separate record of the selected parts. A check
    that failed and passed when run again, and whose file belongs to another part, stands beside the
    findings outside the task's scope (WAY-261). Never present partial work as complete.
14. Before reporting completion, confirm that the record lists every dispatch, choice, check, fix,
    review round and skipped stage, every remainder of a working copy that a report names and every
    directory of an earlier task that the script of step 4 kept. The
    final report names any write to the task's line in the backlog.
    The request is the human's first decision point.

## The renumbering of the task's decisions

Read at every merge of the remote target branch into the task branch: step 12, and the two merges
of `correction.md`. A decision of the task is new where the log of the task branch holds it and its
log at the merge base does not. The task gives way to the target branch because a number of the
target branch already stands in references the task cannot reach, while the task's own numbers stand
only in its branch and its record (WAY-403).

After a fetch, compare the numbers of the new decisions with the log of the remote target branch.
Where none of them stands there, nothing is renumbered and the merge goes on. Where one does, the
numbers of the target branch are not touched, and the task's decisions are renumbered before the
merge:

1. Give all the new decisions, in the order of their present numbers, the next free numbers after the
   highest number the log of the target branch holds, whether as an entry or on its list of withdrawn
   numbers. Write the map of old numbers to new ones before you change a file, and count, for each
   old number, its references in the texts that step 2 rewrites, those that stay as they are left
   out.
2. Apply the map once to every file of the branch that refers to a renumbered decision and to the
   original of the record in `.runs/task-cycles/<task-slug>/`: the spec, the plan, the handoffs, the
   reports and `cycle.md` with its process remarks, as they stand before you enter this
   reconciliation. Apply it in one pass, never decision by decision, since a new number can be the
   old number of another decision, and match a whole number, so that `35` is not found in `355`.
   Leave as they are the texts written after the pass, the human's remarks as the record holds them
   word for word and the rows of an earlier reconciliation's conversion: such a row is true as it
   was written. A reader of an old number starts at the first row of a conversion added after the
   number was written, and follows the rows one after the other from there.
3. Count again, in the same texts, each new number: it stands as many times as the old number that
   became it stood before the pass. An old number that is no new number stands there no more. A
   search for an old number that is also a new one finds correct references, so it proves nothing.
   Run `elements/common/foundation_check.py` as step 4.3 of `elements/common/way_of_working.md`
   gives, in a product from the pinned `.the-way/`, and fix what it reports.
4. Commit the pass alone, by path, with a message that names the old and the new numbers, and only
   then merge. The commit lies in the range of the merge's review, and the dispatch names the map, so
   that the reviewer compares the pass with it.
5. In the record's *Events*, the row that records this reconciliation gives the map, each old number
   and the new one it now bears; the rows of earlier reconciliations stay beside it. The record holds
   no other note of it.

## The process remarks check

The script adds to the process remarks each item other than `none` that a report gives under
**Searches not found or unclear** and that the remarks lack. It adds the item word for word, with the
path of the report (WAY-294). The reports are the files of the record's `reports/` whose name holds
neither `handoff` nor `findings`. Run it from the worktree's root (in a product, the path starts with
`.the-way/`):

```
python -B task-cycle/remarks_check.py --apply .runs/task-cycles/<task-slug>
```

It prints how many items it added and from which reports. It judges no content: leave each item it
adds as it stands. Exit 2 means that nothing was added: fix the call, or the file the message names,
and run it again.

Without `--apply` the script writes no file. It lists each missing item as `<report path>: <item>`
and ends with exit code 1. Run it so on the cleaned copy, `docs/task-cycles/<task-slug>`.

## The check of unread material

The script lists each report of the cycle whose **Unread material** holds something and has no entry
of your decision in *Slices* or *Events*, in the form `task-cycle/record_template.md` gives
(WAY-442). The reports are those of "The process remarks check". Run it from the worktree's root (in
a product, the path starts with `.the-way/`):

```
python -B task-cycle/unread_material_check.py .runs/task-cycles/<task-slug>
```

It writes no file and judges no reason. Exit 0 means that no report lacks its entry. Exit 1 lists
each that does as `<report path>: no entry in Slices or Events`: decide on each as the paragraph on
the reports of agents gives, write the entry and run it again. A report in which it finds no section
of unread material stands on a line of its own and changes no exit code; a stage report that lacks
the section goes back to its agent, as that paragraph gives. Exit 2 means that nothing was checked:
fix the call, or the file the message names, and run it again.

## The record before it is committed

The record's copy stays in the repository's history, and the repository may be read by anyone.
Before every commit that adds the record to `docs/task-cycles/<task-slug>/`, in step 12, in its
repetition in a correction (`correction.md`) and in each stop of `blocked_stop.md`, the copy is
cleaned of
what only its author may see and checked, in every repository, public or private (WAY-308, WAY-309),
and checked for image files, which no copy holds (WAY-316). The original in `.runs/` is never
cleaned; each commit adds a fresh copy of it, cleaned again. The steps stand in this order, run from
the worktree's root (in a product, the path starts with `.the-way/`):

1. Run the process remarks check with `--apply` on the original, as "The process remarks check"
   gives. It runs on the original first, because the original holds the words the reports
   gave: each item reaches the remarks once, before any word is changed, and the cleaning below
   meets it in both places. Then run the check of unread material on the original, as "The check of
   unread material" gives, and write each entry it lists as missing before the copy is made.
2. Remove an earlier copy, by its path written out in full, then copy the whole record directory
   to `docs/task-cycles/<task-slug>/` on the task branch and rewrite its links to the committed
   copies.
3. Clean the copy by one rewriting, applied to every text file of it — `cycle.md`, the handoffs
   and reports, the copy of the task document, `stages.md`, `mechanism_measures.md`, `gate_times.md`, `request.md` — so that a text standing
   in two files is replaced by the same words in both. An item of a report and the same item in
   the process remarks must still read the same, word for word:
   - an absolute path to a place inside the repository, such as the worktree, becomes the path
     from the repository's root; an absolute path to a place outside it becomes a description of
     what the place is, since no relative path reaches it;
   - the path and the title of a private note become a description of what the note is, such as
     "the task's note in the author's backlog", not a new name for the note;
   - the lines `Task relation:` of `cycle.md` and `Project relation:` of the copy of the task
     document stay as they are unless the check of step 4 lists them, because the plan-state
     reader ties the record to the plan's task by them (WAY-153). Their form names the plan by its
     file name, so neither is expected to hold a path. A line the check lists is cleaned like any
     other, and the reader may then report a conflict with exit 1 for this task, which the human
     sees in the request (step 4);
   - the line `Task source:` is cleaned like any other. For a plan item the reader then ties the
     record to its task by the plan's file name and the task's name, which the two lines above give,
     or by the frozen copy where the plan row's *Document* links it (WAY-153). Where neither
     establishes the plan, it reports the task `unchecked`. An independent task is not touched.
4. Run the-way's check of private paths on the copy:

   ```
   python -B task-cycle/private_paths_check.py docs/task-cycles/<task-slug>
   ```

   It reads every file below the directory and lists, by pattern, each absolute path (a drive
   letter, a home directory) and each note link written in double square brackets, as
   `<file>:<line>: <kind>: <text>`; it holds no list of private words, judges nothing else and
   rewrites nothing. Exit 1: correct each listed place in the copy by step 3, with the same words
   wherever the text stands, and run the check again until it exits 0. A path is replaced whole,
   to the end of the phrase that names it, not only up to the part the check prints: a path with
   a space in it is printed to the space. A listed text that is neither kind, such as a code
   sample, is written so that the pattern does not list it. No listing is left in place, a
   `Task relation:` or `Project relation:` line included; where such a line had to be cleaned, the
   request tells the human, as item 12 of *For you to decide* in
   `task-cycle/skill/request_template.md` gives. Exit 2 is no listing: fix the call, or the file
   that could not be read. The last line counts the files not read: a text file among them, such
   as one a shell saved in an encoding other than UTF-8 or UTF-16, is read by hand or saved as
   UTF-8 and checked again; a file that is no text needs no reading by this check, and an image
   file is the business of step 5.
5. Run the-way's check of image files on the copy (WAY-316):

   ```
   python -B task-cycle/image_files_check.py docs/task-cycles/<task-slug>
   ```

   It lists, as `<file>: image file`, each file below the directory whose name ends in an image
   extension, and judges nothing else; it never opens a file, so it does not see an image saved
   under another name or written into a text, and a screenshot is not kept in the record in any
   form (`change/ui_check.md`). Exit 1: delete each listed file from the copy only, since the
   original in `.runs/` is never changed, rewrite every mention of it in the copy, by step 3's one
   rewriting, as words that say what the screenshot showed and where it lies, and run the check
   again until it exits 0. Exit 2 is no listing: fix the call.
6. Run the process remarks check without `--apply` on the cleaned copy. It lists nothing when step 3
   was one rewriting. An item it lists has different words
   in a report and in the remarks of the copy: make the two read the same in the copy, and append
   no second sub-item for it, since step 1 has the remarks hold it already (WAY-309 gives this run
   its place beside WAY-294). After any correction of the copy, run the checks of steps 4 and 5 and
   this check again until all three exit 0.
7. Record the runs of step 1 and the last run of each of the three checks on the copy, its command
   and exit code, with the number of runs, under *Verification* of the original record; the
   description names them under *Checks*.

Then commit the copy. Commit messages are not checked (WAY-308).

## Correction after review

When your input is a link to a request, or to a comment holding the human's remarks, read
`task-cycle/skill/correction.md` and follow it.
