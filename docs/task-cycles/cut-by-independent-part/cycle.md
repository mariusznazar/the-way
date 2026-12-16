# Cycle record — the way: a file close to the length limit is divided by the part that changes on its own, not by length

- Task source: the task's note in the author's backlog, `Status: ready for cycle`, settlements accepted 2026-12-16; frozen copy `task.md`
- Task relation: independent
- Product repository: mariusznazar/the-way
- Process pin: `87f1e64778ee95f109b37b682c639a2ef1ca163d` (the-way's own repository)
- Target branch and base: foundations, `87f1e64778ee95f109b37b682c639a2ef1ca163d`
- Task branch: task/cut-by-independent-part
- Status: running

## Two questions at start

- Trust boundary: no
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — every settlement row 1-5 and every question under *Questions to settle* is answered by the task document; the Scope of WAY-365 and the places that restate it follow from the rows with no way left open
- Reserved choice: none
- Execution route and reason: one author without a plan — one rule rewritten in one decision and restated in three instruction or guideline places, which one agent can hold
- Author: class `same` (the orchestrator works on claude-sonnet-5-5), reason: the change rewrites one rule across three parts (decisions, task-cycle, agent-instructions) that must say the same thing; type the-way-author; model asked for: sonnet, worked on claude-sonnet-5-5
- Strongest class: session ff80de42: probe 1 asked for opus, worked on claude-opus-5-5; fixed: claude-opus-5-5
- Plan: none on the one-author route
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: native completion notification
- Whole-change review: reviewer of the-way-stage on claude-opus-5-5, not the author; range 87f1e647..0eb75c95; `FAIL 0eb75c95`, `reports/review-whole-report.md`; 7 files; settlement rows 1-5 and To do 1-4 covered; source fidelity held
- Review rounds:
  - findings `reports/review-whole-findings.md`, contradiction yes: review of the whole change on 87f1e647..0eb75c95, `reports/review-whole-report.md`, one blocking finding and six Minor within the task; fix 0eb75c95..0c962f28, `reports/fix-report.md`; review of the fix `reports/review-fix-report.md`, PASS; no blocking finding remained
  - review `reports/review-return-report.md`, PASS: the review of the return step, range 0c962f28..03df47cb
  - findings `reports/correction-1-remarks.md`, contradiction no: correction 1 after the human's remarks, range ff892e42..b0de4eee, `reports/correction-1-report.md`; review `reports/review-correction-1-report.md`, PASS with four Minor; no blocking finding
- Weakest-point checks: author — "by what a review recognises a bad cut": the four conditions read side by side in the four places, and a search of the review method, which holds none (`reports/author-report.md`); fix — the new variant row read against the row of a question about a test (`reports/fix-report.md`); return step — the handling of a move question against WAY-229 (`reports/return-report.md`)

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-16 23:14 | start | orchestrator, claude-sonnet-5-5 | entry point the-way-implement-task, argument names opus as the strongest allowed model | this record | checkout fast-forwarded from 58f27efd to 87f1e647 and the skill's changes read again; `python -B task-cycle/remove_merged_worktrees.py --apply --target foundations` exit 0, removed the directory of comments-duplicates-rejected-data |
| 2026-12-16 23:14 | author | the-way-author, claude-sonnet-5-5 | `reports/author-handoff.md`, `task-cycle/change/SKILL.md` | `reports/author-report.md` | dispatch |
| 2026-12-16 23:20 | author | the-way-author, claude-sonnet-5-5 | — | `reports/author-report.md`, commits `5dfcb451`, `0eb75c95` | done with concerns: a reviewer in a product is not told the cut conditions; goes with the report to the review |
| 2026-12-16 23:20 | model probe 1 | the-way-stage, claude-opus-5-5 | asked only to answer `ready` | answer `ready` | strongest class fixed |
| 2026-12-16 23:21 | review of the whole change | the-way-stage, claude-opus-5-5 (asked for opus) | `reports/review-whole-handoff.md`, `task-cycle/review/SKILL.md` | `reports/review-whole-report.md` | dispatch on 87f1e647..0eb75c95 |
| 2026-12-16 23:31 | review of the whole change | the-way-stage, claude-opus-5-5 | — | `reports/review-whole-report.md` | FAIL 0eb75c95: 1 blocking (Important), 6 Minor, 1 outside the scope; WAY-114 unread and WAY-287, 229, 227 read by binding sentences: the reviewer reads them at the review of the fix |
| 2026-12-16 23:32 | fix | the-way-author resumed, claude-sonnet-5-5 | `reports/fix-handoff.md`, `reports/review-whole-findings.md` | `reports/fix-report.md` | dispatch |
| 2026-12-16 23:32 | fix | the-way-author, claude-sonnet-5-5 | — | `reports/fix-report.md`, commit `0c962f28` | done with concerns: blocking and Minor 1, 3-6 fixed, Minor 2 contested in part; one defect left uncorrected (correction.md) goes to findings outside the scope |
| 2026-12-16 23:33 | review of the fix | the-way-stage resumed, claude-opus-5-5 | `reports/review-whole-findings.md`, `reports/fix-report.md` | `reports/review-fix-report.md` | dispatch on 0eb75c95..0c962f28; also reads WAY-287, 229, 227, 114 whole |
| 2026-12-16 23:46 | review of the fix | the-way-stage, claude-opus-5-5 | — | `reports/review-fix-report.md` | PASS 0c962f28; Minor 2 stays in part (contest accepted), one new Minor outside the fix diff (correction.md), the finding outside the scope stands; the four decisions read whole, no finding changes |
| 2026-12-16 23:47 | return step | the-way-author resumed, claude-sonnet-5-5 | `reports/return-handoff.md`, `task-cycle/skill/return_step.md` | `reports/return-report.md` | dispatch |
| 2026-12-16 23:48 | return step | the-way-author, claude-sonnet-5-5 | — | `reports/return-report.md`, commit `03df47cb` | done: the retry of a slice brought to WAY-229, and correction.md says whom to dispatch for a move question |
| 2026-12-16 23:49 | review of the return step | the-way-stage, claude-opus-5-5 | `reports/review-return-handoff.md`, `task-cycle/review/SKILL.md` | `reports/review-return-report.md` | dispatch on 0c962f28..03df47cb |
| 2026-12-16 23:52 | review of the return step | the-way-stage, claude-opus-5-5 | — | `reports/review-return-report.md` | PASS 03df47cb, one Minor on the wording of correction.md, to the request's list; `stages.md` and `mechanism_measures.md` written, exit 0 each |
| 2026-12-17 00:10 | correction 1: remarks | orchestrator | comment 7788744580 on pull request #172 | `reports/correction-1-remarks.md` | two remarks to correct, one let through; `foundations` has not moved; no reserved choice |
| 2026-12-17 00:11 | correction 1 | the-way-author resumed, claude-sonnet-5-5 | `reports/correction-1-handoff.md`, `reports/correction-1-remarks.md` | `reports/correction-1-report.md` | dispatch |
| 2026-12-17 00:13 | correction 1 | the-way-author, claude-sonnet-5-5 | — | `reports/correction-1-report.md`, commit `b0de4eee` | done: both remarks made, the third let through |
| 2026-12-17 00:14 | review of correction 1 | the-way-stage, claude-opus-5-5 (strongest class as probed) | `reports/review-correction-1-handoff.md`, `reports/correction-1-remarks.md` | `reports/review-correction-1-report.md` | dispatch on ff892e42..b0de4eee |
| 2026-12-17 00:17 | review of correction 1 | the-way-stage, claude-opus-5-5 | — | `reports/review-correction-1-report.md` | PASS b0de4eee, four Minor on correction.md and request_template.md, to the request's list; the remarks touch no foundation entry, so the return step is not repeated |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| C1 | How does a planner stop where nothing can be split off? (author) | returns `blocked`, a status it did not have | `reports/author-report.md` | `questions`, which the orchestrator would answer itself | one more status | `task-cycle/plan/SKILL.md` |
| C2 | Is a move question retried on a stronger class? (author, return step) | no retry of its own; an executor that also fails a check is retried as WAY-229 gives | `reports/return-report.md` | a retry always | a retry that might have found a part is not made | `task-cycle/skill/SKILL.md` |
| C3 | What description does the blocked request of a move question take? (review, fix) | a variant of its own: do not merge, stages not run | `reports/fix-report.md` | the variant of a foundation-step question | the human is told to merge unreviewed code | `request_template.md` |
| C4 | May a slice or a fix move ahead of the threshold? (review, fix) | only where the plan wrote the estimate | `reports/fix-report.md` | each agent writes its own estimate | the gate turns red and the move follows | `task-cycle/change/SKILL.md` |
| C5 | Whom does a correction dispatch with the answer to a move question? (return step) | the agent that asked, the planner included | `reports/return-report.md` | always the author | a planner's question has no addressee | `correction.md` |
| C6 | Do the skills repeat the three ways of the stop question? (author) | yes, as WAY-365 gives them | `reports/author-report.md` | a pointer to WAY-365 alone | three places to change together | change and plan skills |
| C7 | Does the example of a bad cut name the files of loop2? (author) | no, it says what the cut did | `reports/author-report.md` | the file names of a private product in a public repository | a reader cannot look the cut up | WAY-365 |
| C8 | How does a reviewer in a product reach WAY-365 from the review method? (correction 1) | the passage says to read the entry and where it lies in a product, restating no condition | `reports/correction-1-report.md` | a bare identifier, read in a product as provenance | the product's reviewer never reads the conditions | `task-cycle/review/whole_change.md` |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | `task.md` | human and refinement | accepted |
| code commits | `5dfcb451`, `0eb75c95`, `0c962f28` | author | whole-change review and review of the fix: PASS |
| return step commit | `03df47cb` | author | review of the return step: PASS |
| reports | `reports/` | author and reviewers | — |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| base: list of tests failing before the change, taken from the final gate of the merged cycle `comments-duplicates-rejected-data` — base `87f1e647` is a merge commit whose tree equals the tree of its second parent (`836a50ae` both), so the gate was not run on it; that cycle's copy `docs/task-cycles/comments-duplicates-rejected-data/cycle.md` (added last in `032bc5ae`) says its final gate ran in CI, so the list is read from *Checks* of request #171 | orchestrator, `gh pr view 171` | CI run on head `d88a7147`: `tests` success, `tests-windows` success; the list is empty | none failing on the base |
| `python -B elements/common/foundation_check.py` | orchestrator, `03df47cb` | exit 0, 0 errors, no listed lines | none |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator | exit 0; tag foundation-review/2026-11-15, merges 45, threshold 60, `reminder: no` | none |
| focused runs of test directories | authors and reviewers, heads up to `03df47cb` | exit 0 each, as `reports/` give | the whole gate not run by any agent |
| final gate | CI | the final gate is the CI run on the request's last head; the cycle has no local time of it; its result stands in *Checks* of the request's description and not in this copy | none |
| the four checks on the copy: private paths, image files, remarks, form of the rounds | orchestrator, copy of the record | exit 0 each, one run each; remarks check and form check on the original exit 0 too | none |
| [CI run on head `ff892e42`](https://github.com/mariusznazar/the-way/actions/runs/49925675949) | CI, Linux and Windows | success: `tests` 2 min 5 s, `tests-windows` 12 min 8 s | none |
| focused runs and foundation check of correction 1 | author and reviewer, `b0de4eee` | exit 0 each, as `reports/` give | the whole gate not run by any agent |
| `python -B task-cycle/review_reminder.py origin/foundations` after correction 1 | orchestrator | exit 0; merges 45, threshold 60, `reminder: no` | none |

## Return step

- Foundation compared with code: WAY-365 and the entries the task names match the four instruction places; WAY-229, found by the search, showed that the cycle skill withheld a retry too widely: corrected in `task-cycle/skill/SKILL.md`; `correction.md` corrected to say whom a move question's answer goes to; part map within *Depends on*
- Decisions written or changed: WAY-365 (foundation step)
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: 1-4 WAY-365; 5 `guidelines/coding.md`, "Size of a function and a file"

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/172, ready
- Description: `request.md` beside this record; `task-cycle/request_check.py` exit 0 and `task-cycle/private_paths_check.py` exit 0, 2 runs each
- Writes to the task's line in the backlog: the request link
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened:
  - correction 1, remarks `reports/correction-1-remarks.md`: item 8 · not-required, remark · not-required
- Process remarks on the-way:
  - author, .runs/task-cycles/cut-by-independent-part/reports/author-report.md: `python -B task-cycle/private_paths_check.py` was run with no argument and needs a TARGET; no record copy or request file exists at the author's stage to give it.
  - review of the whole change, .runs/task-cycles/cut-by-independent-part/reports/review-whole-report.md: `task-cycle/review/SKILL.md` section 2, "Against the guidelines: compare a change of code with each rule of the guidelines you read that has no invariant": the rule `### Size of a function and a file` has an invariant, yet its text now holds conditions of a move that the invariant's test does not check; it is unclear whether the reviewer compares a change with that untested part of a rule that has an invariant.
  - review of the whole change, .runs/task-cycles/cut-by-independent-part/reports/review-whole-report.md: `product-guidelines/reading.md` classifies work by whether it changes a user interface, code or a test; it is unclear whether a change of the-way's skills and guidelines in prose alone counts as code work for the selection of guidelines. I read `guidelines/coding.md` because the change edits it.
  - review of correction 1, .runs/task-cycles/cut-by-independent-part/reports/review-correction-1-report.md: Whether an answer that takes "a division along a part that a spec designs" makes the move question an open design choice under WAY-135, with the attempt on the branch discarded before the spec, is settled neither by WAY-135, which speaks of an agent that returns `returned`, nor by WAY-365, which calls the move "no open design choice" and offers the spec as a way.
