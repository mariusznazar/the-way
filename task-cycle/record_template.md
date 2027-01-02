# Cycle record — <task title>

- Task source: <the task document and its approval date or source commit; in the working record its
  absolute path, by which the plan-state reader ties the record of a plan item to its task (WAY-153);
  the committed copy is cleaned of it and names the document by what it is, and the reader then ties
  it to its task by the plan's file name and the task's name, or by the frozen copy where the plan
  row's *Document* links it>
- Task relation: <independent | plan item | source only; for a plan item, the plan named by its file
  name, never by a path: the cleaning leaves this line as it is unless the check of private paths
  lists it>
- Product repository: <the repository's name or remote address, never its path on a disk>
- Process pin: `<commit>`, or `<commit> at start; moved to <commit> by the task branch's first
  commit <sha>`
- Target branch and base: <branch and commit>
- Task branch: <branch>
- Status: running | blocked | request open | complete

## Two questions at start

- Trust boundary: <no | yes — the boundary the part map names (network, keys, deployment, files
  from outside), the files of it the change touches, and the review aimed at that risk>
- Irreversible operation: <no | yes — the operation, what the change prepares for it, the review
  aimed at that risk, and the human who performs it after deciding at the request>

The cycle prepares an irreversible operation and never performs it; preparing the code for it does
not authorize running it.

## Spec and execution route

- Open design choice at start: <none — the entries and ways weighed and why each is settled |
  the choice, where it shows and the ways open>
- Reserved choice: <none | the choice, where it showed and the limb of the rule that takes it>
- Execution route and reason: <one author without a plan | planned slices; orchestrator's
  judgment from the task at the start, and repeated after any reviewed spec>
- Author: <agent, agent type, class and model of the one author, for its code, foundation entries
  and return step, a class other than `cheaper` with its reason; the model is the one the author
  worked on, read from the session record, and where it differs from the model asked for, both;
  its resumptions; any replacement during a fix and its reason; planned executors appear in Slices>
- Strongest class: <each try of the probe that fixes the strongest class (WAY-229), in order, as the
  model asked for and the model the probe's agent worked on, read from the session record, then the
  model fixed, for each session of the orchestrator that probed, a correction's included; `not applied` where the harness cannot choose a model; `none` where the cycle ended
  before any dispatch of the class>
- Plan: <none on the one-author route | number of slices and size-report verdicts>
- Discarded attempt: <`none`, or the reason in plain words, and after it the time, report, last
  commit and changed files including foundation entries, reset base, discard confirmation and next
  route; after an open design choice, spec review and renewed judgment; after a reserved choice, the
  blocked draft request; after size, planning. Where the cycle discarded more than one attempt,
  nothing after the colon and, under this line, one sub-item for each
  attempt, the first rewritten as one too, each written as above; every line of the item stands
  indented under this line, since a line at the left margin ends the item>
- Slices returned too large: <`none`, or, for one slice returned too large, after the colon the
  slice, its agent's report, its last commit and files, reset commit, earlier completed/reviewed
  slices retained, and slices it was split into, any further line of it indented under this line.
  Where more than one slice was returned too large, nothing after the colon and, under this line,
  one sub-item for each slice, all at one indent with no other line at that indent, each written as
  above; every line of the item stands indented under this line, since a line at the left margin
  ends the item>
- Agent waiting: <native completion notification or blocking tool; live-contract limit and any
  smaller active-instruction limit; actual timeout/interruption if waiting had to resume>
- Whole-change review: <reviewer other than the author, by `review-change`; range by base and head
  commits, the report's first line and its path, changed files with added and removed line counts;
  coverage of every task item, settlement row and carried projected entry, and source fidelity;
  on the planned route, also the plan review's evidence, and for each blocking finding the slice
  it comes from, with that slice's class, or none — a gap of the plan, or the plan's *Foundation
  entries* with their writer's class>
- Review rounds: <`none` and nothing else after the colon, with no sub-item; or nothing after the
  colon and, under this line, one sub-item for each round of the cycle, each in one of the three
  forms below, and each naming one file of `reports/`. The first form serves every fix round: a fix of a
  review's findings and the review of that fix, a slice's round included; the fix of a red gate or a
  red CI, whose errors the cycle writes into a findings file `reports/<…>-findings.md` that the agent
  of the fix and the reviewer of the fix are given; and a correction after the human's remarks, which
  opens its sub-item as ``findings `reports/correction-<n>-remarks.md`: …``,
  the file being the human's remarks. The second form serves each review that passed with no fix
  that the cycle lists. The third serves the round of the review of a spec, a revision and its
  review. A fix after a run or a measurement that the orchestrator ordered, which only the review of
  the whole change judges, is no fix round: it stands in *Events* alone
  (`task-cycle/skill/ordered_runs.md`). `none` has no sub-item>
  - findings `reports/<file>.md`: <the findings file the fix and the review of that fix were
    given, by its path in `reports/`, opening the sub-item as written here; then, for a code review
    whose findings blocked - of the whole change, of the return step, of the reconciliation with the
    target branch, of a correction - its range and report, the blocking findings, the fix range and
    the review of that fix, and any blocking finding that remained after it, with whether the return
    step took it over (WAY-162); for the fix of the
    whole-change review's Minor findings within the task, whether it ran alone or with a blocking
    fix, its review and, where the cycle reverted it, the revert commit and the new finding; for a
    slice's round, the slice, whose row of Slices holds the rest>
  - review `reports/<file>.md`, PASS: <a review that passed with no fix and so has no findings
    file, by the path of its report in `reports/`, opening the sub-item as
    written here; then what it
    reviewed and its range. It is no fix round>
  - spec `reports/spec-findings.md`: <the round of the review of a spec that failed: the reviewer's
    findings in its words, the designer's revision and the review of that revision. The audit
    counts it among the fix rounds of the cost>
- Weakest-point checks: <for the author and each executor: the requirement named, the check, what
  it showed and the report that states it>

The last commit of a discarded attempt or of a slice returned too large is a historical name, not
a link to follow: the commit is reachable only until the reflog expires. A choice or ruling of a
discarded attempt keeps its row in the questions table, with *Used by* naming the discarded
attempt.

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

Only on the planned route, one row per slice, made in the plan's order. On the route without a plan,
leave the table with its header and no row: the check of unread material reads it. Where the plan
lists foundation entries, a row `Foundation entries` comes first, with its agent and head; it shares
slice 1's base, written before that agent is dispatched, so whichever review judges slice 1 covers
the entries. Write each base before the slice's executor is dispatched. The class is the one the
plan's *Model* sets, and *Risk* the plan's mark, which decides whether the slice gets a review of
its own. The mechanical check is the orchestrator's after the executor returns: what it compared and
any mismatch it passed to the review that judges the slice; a retry one class higher names the
failed executor's last commit, the failure and the retry's class (WAY-229). The model in the third
column is the one the executor worked on, read from the session record, and where it differs from
the model asked for, the column gives both. A slice without a review
of its own reads `judged by the whole-change review` in the last column.

The slice's row also holds your decision where a report of its executor or of that executor's retry
names unread material (WAY-442), written in this form:
`unread material, reports/<file>.md: <what stayed unread>; <resumed | carried to <handoff> | bears on nothing, since <reason>>`.
One entry for each report is enough, and files left unread for one reason share it.

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|

Append one row for every dispatch, handoff, failed attempt, rerun, review and fix before the
dispatch that depends on it. In a dispatch's row the actor names the agent type the stage ran
with, `the-way-author` or `the-way-stage`, or says that it ran without its type and why, and the
model the agent worked on, read from the session record (`task-cycle/cycle_stages.py`); where it
differs from the model asked for, the row gives both. Written before the dispatch, the row holds the
model asked for, marked so, until the model the agent worked on is read.
Name handoff and report paths and input and output commits, so work
resumes from these files and commits without the conversation. Keep each complete handoff and
report, with secrets and personal data removed, in `reports/`; a short return routes the work and
names failed and unchecked checks and unresolved concerns. Repair an incomplete or missing report
before dependent work, and record corrections to stale paths or commit ranges. Where the task's
decisions were renumbered, the row of the reconciliation with the target branch gives each old
number and the new one it now bears, as `task-cycle/skill/SKILL.md` ("The renumbering of the task's
decisions") gives. Record the evidence
read for a question or finding in the questions table, rather than loading every stage's full
report and sources again. This record is the cycle's only log; no method keeps one beside it.
Your decision on the unread material that a report of any other agent names, a reviewer of a slice
and the agent of a fix among them, stands in *Events*, in the form the paragraph under *Slices*
gives (WAY-442).
During work this file, the frozen task, `stages.md` (step 12), `mechanism_measures.md` (step 12),
`gate_times.md` (created by the first gate run on the cycle's own system, step 2's where the pin
moved; each later such run appends to it, and a cycle with no such run has none), `spec.md`, `plan.md`,
`plan-size.md`, `request.md` and `reports/` live under the ignored `.runs/task-cycles/<task-slug>/`
directory. At the request, copy
that whole directory to `docs/task-cycles/<task-slug>/`, link the reports from these rows, clean
the copy and check it as `task-cycle/skill/SKILL.md` ("The record before it is committed") gives,
commit the copy and commit its removal immediately after; the request links the record by the SHA of
the commit that adds it. A correction after review repeats this pair.

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|

Include questions answered by a binding source as well as new micro decisions. A choice that binds
after the merge is written into the foundation (WAY-36), unless the task or its spec excludes the
entry, as `task-cycle/skill/return_step.md` gives; every other choice is its row here and nothing
else.

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|

Include the frozen task, `spec.md` where one was written, `plan.md` and `plan-size.md` only where
planning ran, code commits, tests and full agent reports, the report of a discarded attempt or
of a slice returned too large among them. Name commits and commit ranges instead of copying diffs
or files that git holds. A foundation entry the cycle writes lives in its commits; the report of
the agent that wrote it keeps its meaning sentences and its mark, and `request.md` takes them from
there.

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|

Where the task moved the pin, record the gate on the commit that moved it apart from the runs after
the change, naming each check that fails there and passes on the base state (step 10 of
`task-cycle/skill/SKILL.md`): that is work the task carries. A run of failing checks on the base
state has a row of its own, with that commit and the result of each check. An executed
check is its command and exit code, with its result in one line; a check that its report gives as
longer than 15 minutes, or as stopped at its limit, stands with that time, and so does a check command
the orchestrator runs and times itself that takes longer than 15 minutes: the orchestrator writes
its time into the row of that command once it ends, so that a later session writing the description
finds it. Each run of all the product's tests
and each measurement that the orchestrator ordered before the final gate has a row: the link to it in
place of the command, the commit it ran on, its result and its time (WAY-441). None of these rows is
the final gate. A report missing the command
or the exit code returns to its agent for repair, and a claim that tests passed does not replace
them. A manual check records its method, actor, observed result and evidence, with `not applicable`
for the command and exit code. Focused checks are not rerun merely to advance the cycle. The final
gate is the CI run
on the request's last head where CI runs on the request, and the orchestrator's own run of the
gate on the tree that goes into the request where it does not (step 10 of
`task-cycle/skill/SKILL.md`), and the rows say which. Where CI is the final gate, a row written at
step 10, before the copy is made, says that the final gate is the CI run on the request's last
head, that the cycle has no local time of it and that its result stands in *Checks* of the
request's description. The result itself is a row of the
original, written at step 12 once the run ends: the link to the run in place of the command, its
conclusion as the result with the name and the time of each of its checks, from its start to its
end, and, for a red run, the tests that failed. A check of CI that ran on an earlier head the cycle
waited for stands the same way, with that head. These times, those of `gate_times.md`, those the
reports give and those of the orchestrator's own check commands are what "Long checks" of
`task-cycle/skill/SKILL.md` reads. The committed copy holds the row of step 10 and the result's row
only for the runs before its own head, since the run on the head that removes the copy comes after
it. Where the run gave no result in 30 minutes (step 12 of `task-cycle/skill/SKILL.md`), the
original's row says that CI did not answer, or,
where a check that started had not ended, that CI gave no result in 30 minutes and how long each
such check had run, and that the gate ran locally, with its command and exit code and the failures
it names.
Name every check that failed or did not run, with the reason; an unrun check is unchecked,
never passed. Each failing run of a check remains in the record with its command and result, even
if the check passes when run again. Such a check follows step 10 of `task-cycle/skill/SKILL.md`; its
rows give the rerun's result and the number of cycle runs in which it failed and passed.
For an invariant's test the change writes, record its failing run and its passing run as the author reports them.
For a UI change, record the author's or executor's state check and screenshot inspection: affected
components and states, method, observed result and evidence. The evidence of a screenshot is the
address of the place where it lies, never the file, which the record's copy must not hold
(WAY-316); where the foundation settles no place for screenshots, record that the screenshot was
inspected and kept nowhere. Carry a screenshot unchecked for no settled route, or a failed
settled route with its actual result, to the request; code inspection does not establish rendered
appearance.

## Return step

- Foundation compared with code: <the entries the change writes or changes, those the task names,
  those the search of the foundation found and those the return step's own search by the names and
  words the code adds found, and the part map of the touched parts, each compared with the code: what
  no longer matched and its correction, or none>
- Decisions written or changed: <identifiers or none>
- Invariants written or changed: <identifiers, each with the task, decision or human that sets
  its rule, or none>
- Environment facts: <sources outside the product the change rests on that the foundation did not
  hold, written as facts, or none>
- Glossary terms: <a word the change uses in a meaning for which WAY-95 gives it an entry, or a term
  used in another meaning than its entry gives, written or corrected, or none>
- Part-map changes: <identifiers or none>
- Projected entries written whole or in part: <identifiers or none>
- Rows of *Settlements to record* written: <row number and identifier for each row, or for a row
  that goes to a skill, a guidelines file or the code of the product, its place in place of the
  identifier; or none>
- Findings taken over from the review of the fix: <each finding, its required outcome, and gone,
  remains or the code is wrong, as the review of the return step gives it, or, where the return
  step's one fix ran for it, fixed or remains, as the review of that fix gives it; or none>

The return step corrects in the same change whatever no longer matches. It writes an invariant
only for a rule the task, a decision or the human sets, never for behaviour merely because no
invariant covers it.

## Request handoff

- Request URL and status: <URL and draft/ready/blocked>
- Description: <`request.md` beside this record, written by `task-cycle/skill/request_template.md`,
  with the form check's last command and exit code and the number of its runs; in a copy committed
  before the description was written or rewritten, `written and checked after this commit`>
- Writes to the task's line in the backlog: <request link and state, or none>
- Working copies left: <`none`, or for each remainder of a working copy that a report or the
  orchestrator's own removal names: the agent, the path from the repository's root and the reason
  it stayed>
- Directories of earlier tasks kept: <`none`, or for each directory of a cycle that the script of
  step 4 of `task-cycle/skill/SKILL.md` left standing, one line: its name, its branch and the
  reason, with no absolute path>
- Corrections after the request opened: <`none`, or the lines under this line>
  - correction <n>, remarks `reports/<file>.md`: <each pair `<source> · <kind>` of the correction
    once, joined by `, `>
- Process remarks on the-way: <`none`, or the sub-items under this line>
  - reports/<file>.md: <an item of that report's **Searches not found or unclear** other than
    `none`, word for word, as `task-cycle/remarks_check.py` adds it>
  - <the orchestrator>: <a remark of its own about the-way>

The corrections stand as one line for each correction after the request opened, written as
`task-cycle/skill/correction.md` gives: when the line is written, and the source and the kind of each
pair. The item stands before the process remarks, which stay the last item of the record.

The remarks stand in this form only: the item that opens with `Process remarks on the-way`, the
sub-items indented under it, one for each item of each stage report, repeated items kept apart, and
every line of a sub-item indented under the sub-item; not in a section or a
file of their own. It is the
last item of the record, and nothing at the level of its marker follows it. The nightly review of
cycles and `task-cycle/remarks_check.py` cut the block as that item and the lines under it. Before
the record is committed, `task-cycle/skill/SKILL.md` ("The record before it is committed") has the
script add the items to the original and compare the cleaned copy with its reports.
