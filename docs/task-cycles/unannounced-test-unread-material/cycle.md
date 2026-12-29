# Cycle record — the way: two gaps in the rules of the cycle (a test the plan did not announce; material the reviewer did not read before a fix)

- Task source: the task's note in the author's backlog, accepted 2026-12-29
- Task relation: independent
- Product repository: https://github.com/mariusznazar/the-way.git
- Process pin: `bc3ad67e` (the-way itself)
- Target branch and base: foundations, `bc3ad67e`
- Task branch: task/unannounced-test-unread-material
- Status: request open

## Two questions at start

- Trust boundary: no
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — the task gives each block of text and its place; rows 1 and 2 of *Settlements to record* settle WAY-136 and WAY-229, row 3 the skill; the *Verification* wording follows from the settled sentences and the task's list
- Reserved choice: none
- Execution route and reason: one author without a plan — six files at most with the texts given; one agent holds it
- Author: the-way-author, class `same`, worked on claude-sonnet-5-6 (asked for sonnet). Reason for `same`: the change rewords two binding decisions and five method files that must say the same thing
- Strongest class: session 23edfcfd: probe 1 asked for opus, worked on claude-opus-5-6; fixed: opus
- Plan: none
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: native completion notification
- Whole-change review: a fresh reviewer (the-way-stage, claude-opus-5-6) by `review-change`; range `bc3ad67e..ca3d5b37`; `PASS ca3d5b37` ([report](reports/review-whole-report.md)); changed files: decisions.md +44/-19, SKILL.md +27/-14, planning.md +3/-3, slice.md +3/-1, plan/SKILL.md +3/-2; every item of *To do* and every row of *Settlements to record* covered; no projected entry
- Review rounds:
  - findings `reports/review-whole-findings.md`: the whole-change review passed with no blocking finding and 1 Minor within the task; fix `ca3d5b37..7379dc44`, the fix alone, reviewed by the same reviewer: `PASS 7379dc44` ([report](reports/review-fix-report.md))
  - review `reports/review-return-report.md`, PASS: the return step's commit, range `7379dc44..ea37213a`, `PASS ea37213a`
  - findings `reports/correction-1-remarks.md`: the human's remarks; correction `aa0f7720` (the return step inside it); review of it by the same reviewer: `PASS aa0f7720` ([report](reports/review-correction-1-report.md))
- Weakest-point checks: author: every block of *To do* stands word for word in its file; `reports/author-blocks.py` exit 0, each of 10 blocks once ([report](reports/author-report.md))

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-29T14:22 | start | orchestrator | task read | — | `remove_merged_worktrees.py --apply --target foundations` exit 0; removed the directory of `audit-followup-fixes`; worktree and branch created |
| 2026-12-29T14:28 | author | the-way-author, claude-sonnet-5-6 | [handoff](reports/author-handoff.md) | reports/author-report.md | done, commit ca3d5b37; foundation check 0 errors; tests of task-cycle, elements/common, agent-instructions passed |
| 2026-12-29T14:37 | model probe 1 | the-way-stage, claude-opus-5-6 | asked only to answer ready | — | strongest class fixed: opus |
| 2026-12-29T14:39 | review of the whole change | the-way-stage, claude-opus-5-6 | [handoff](reports/review-whole-handoff.md) | [report](reports/review-whole-report.md) | PASS ca3d5b37, 1 Minor within the task |
| 2026-12-29T14:45 | fix of the Minor finding | the-way-author, resumed, claude-sonnet-5-6 | reports/review-whole-findings.md | [report](reports/fix-report.md) | done, commit 7379dc44 |
| 2026-12-29 | review of the fix | the-way-stage, resumed, claude-opus-5-6 | reports/review-whole-findings.md, reports/fix-report.md | [report](reports/review-fix-report.md) | PASS 7379dc44 |
| 2026-12-29 | return step | the-way-author, resumed, claude-sonnet-5-6 | [handoff](reports/return-handoff.md) | [report](reports/return-report.md) | done, commit ea37213a |
| 2026-12-29 | review of the return step | the-way-stage, claude-opus-5-6 | [handoff](reports/review-return-handoff.md) | [report](reports/review-return-report.md) | PASS ea37213a |
| 2026-12-29 | request | orchestrator, claude-sonnet-5-6 | request.md | https://github.com/mariusznazar/the-way/pull/192 | target branch unchanged, nothing to merge or renumber; opened as a draft |
| 2026-12-29T15:00 | correction 1 | orchestrator | the human's remarks, comment 8187898391 on the request, [remarks](reports/correction-1-remarks.md); target branch unchanged | — | dispatch the author |
| 2026-12-29T15:00 | correction 1 | the-way-author, resumed, claude-sonnet-5-6 | [handoff](reports/correction-1-handoff.md), reports/correction-1-remarks.md | [report](reports/correction-1-report.md) | done, commit aa0f7720 |
| 2026-12-29T15:08 | correction 1 review | the-way-stage, resumed, claude-opus-5-6 | reports/correction-1-remarks.md | [report](reports/review-correction-1-report.md) | PASS aa0f7720, 1 Minor, not fixed in a correction |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| C1 | Who answers questions of this session (arguments of the entry point) | The day's advisor, session `/doradca-dnia`, reached by SendMessage | arguments of the start | asking the human directly | an answer the human would give otherwise | orchestrator |
| C2 | Do the prose guidelines reword the accepted blocks of the task? | No: they go in word for word; the author names each rule one of them breaks | task, *To do*: the blocks were accepted | rewording to fit the guidelines | a sentence of the method breaks a prose rule | author |
| C3 | Is the form check's error on the Polish block right (`request_check.py`)? | Held wrong: the measure counts the English rule texts that the task quotes in indented fenced blocks; the Polish block stays and the request is a draft | English share of the measured text 0.236; 0.003 without the indented fenced blocks; the pattern `FENCED_TEXT` allows at most three spaces of indent | writing `none` into the block; changing the script, outside the task | the request waits as a draft although the change is finished | request |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | task.md | — | — |
| code | ca3d5b37 (range bc3ad67e..ca3d5b37) | author | PASS |
| report | reports/author-report.md | author | — |
| code | 7379dc44, ea37213a | author | PASS |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| `python -B elements/common/foundation_check.py` | author, ca3d5b37, Windows | 0, "0 errors" | none |
| `python -B gate/run_tests.py task-cycle` | author, tree of ca3d5b37 | 0, 661 tests, 2 skipped | 2 skipped on Windows |
| `python -B gate/run_tests.py elements/common` | author, tree of ca3d5b37 | 0, 329 tests | none |
| `python -B gate/run_tests.py agent-instructions` | author, tree of ca3d5b37 | 0, 53 tests | none |
| `python -B elements/common/foundation_check.py` | reviewers and author, ea37213a | 0, "0 errors" | none |
| `python -B gate/run_tests.py elements/common` | author, ea37213a | 0, 329 tests | none |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator | 0; merges 65, threshold 60, `reminder: yes`; the backlog holds an open line of the review, so the request says nothing | none |
| final gate: CI run on the request's last head; the cycle has no local time of it and its result stands in *Checks* of the request's description | CI | — | not in this copy |
| `python -B task-cycle/request_check.py` on the description | orchestrator | 1, held wrong (C3) | the form check |
| `python -B elements/common/foundation_check.py` | author and reviewer, aa0f7720 | 0 | none |
| `python -B gate/run_tests.py` on `task-cycle`, `elements/common`, `agent-instructions` | author, tree of aa0f7720 | 0; 661 (2 skipped), 329, 53 tests | 2 skipped on Windows |
| CI on head e49d51ea, superseded by the correction's push before it ended | CI | tests passed, 1 min 29 s; tests-windows not waited for | superseded |

## Return step

- Foundation compared with code: WAY-136 and WAY-229 with the changed method texts, WAY-161, WAY-162, WAY-148, WAY-164, WAY-401, WAY-410 and the part map entries of task-cycle and decisions; corrected: *Verification* of WAY-136 and WAY-229 names every part as unchecked
- Decisions written or changed: WAY-136, WAY-229
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: 1 WAY-136; 2 WAY-229; 3 `task-cycle/skill/SKILL.md`

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/192, draft
- Description: `request.md`; form check exit 1 (held wrong), private paths check exit 0, 3 runs
- Writes to the task's line in the backlog: request link
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened:
  - correction 1, remarks `reports/correction-1-remarks.md`: item 8 · defect, item 15 · not-required
- Process remarks on the-way:
  - orchestrator: `task-cycle/request_check.py` reads a task written in Polish as English where its *To do* quotes English texts in fenced blocks indented more than three spaces, so the Polish block of the description is reported as wrong and the request stays a draft.
