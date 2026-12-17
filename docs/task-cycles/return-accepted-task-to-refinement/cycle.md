# Cycle record — the way: an accepted task whose sources changed returns to refinement by the ordinary route of the plan

- Task source: the task's document in the author's backlog, accepted 2026-12-16; frozen copy [task.md](task.md)
- Task relation: independent
- Product repository: https://github.com/mariusznazar/the-way (the-way itself)
- Process pin: `cfe0e8e6`
- Target branch and base: foundations, `cfe0e8e63988eb3113541e14ee4177e36050af6b`
- Task branch: task/return-accepted-task-to-refinement
- Status: request open

## Two questions at start

- Trust boundary: no
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — the two rows of *Settlements to record* settle their entries; the items of *To do* and the answers in *Questions to settle* give the places, the keyword, who moves what and the order of writes
- Reserved choice: none
- Execution route and reason: one author without a plan — one rule written into the process files and two decision entries, small enough for one agent
- Author: the-way-author, class `same` (orchestrator on claude-sonnet-5-5), reason: one rule that must read the same across the plan template, lead-project, task_line and two decision entries of two parts; model asked for: sonnet, worked on claude-sonnet-5-5; resumed for the repair of two checks, the fix and the return step
- Strongest class: probe 1 asked for opus, worked on claude-opus-5-5; fixed: claude-opus-5-5 (opus is also the model the human named at the start)
- Plan: none
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: native completion notification
- Whole-change review: the-way-stage, a reviewer other than the author; range `cfe0e8e6..8315a4a5`; `PASS 8315a4a5`, [report](reports/review-whole-report.md); 0 blocking, 3 Minor within the task, 1 outside it; every item of *To do* and both rows met; changed files: foundations/decisions.md +53 -8, foundations/part_map.md +2 -1, project-level/lead/skill/SKILL.md +17, project-level/lead/skill/task_return.md +3 -1, project-level/plan/template.md +22 -2, project-level/task/skill/draft.md +2 -1, project-level/task_line.md +14 -3
- Review rounds:
  - findings `reports/minor-findings.md`, contradiction no: the Minor findings of the review of the whole change within the task (M1, M3, M4), alone; fix range `8315a4a5..8c797a67`, its review `PASS 8c797a67` in `reports/review-fix-report.md`; nothing new
  - review `reports/review-return-report.md`, PASS: the commit of the return step, range `8c797a67..e39cb55d`
  - findings `reports/correction-1-remarks.md`, contradiction no: correction 1 for the human's remarks; range `1cfc317f..73241729` with the return step of the correction, review `PASS 73241729` in `reports/review-correction-1-report.md`
- Weakest-point checks: author — the return of the line for a task outside a plan must reach `refine-task`; the search showed nothing sent it there, so `draft.md` now points to the new section (`reports/author-report.md`); fix — the added clause must not read as a duty to recheck (`reports/fix-report.md`); return step — the added sentences give reasons only (`reports/return-report.md`)

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-17 00:27 | start | orchestrator, claude-sonnet-5-5 | entry point the-way-implement-task | — | checkout fast-forwarded 87f1e647 to cfe0e8e6, then the skill read again; `python -B task-cycle/remove_merged_worktrees.py --apply --target foundations` exit 0, removed the directory of cut-by-independent-part |
| 2026-12-17 00:29 | change | the-way-author, claude-sonnet-5-5 | [handoff](reports/author-handoff.md) | [report](reports/author-report.md) | done, `9cb6310d`, `8315a4a5`; two reruns lacked exit codes |
| 2026-12-17 00:46 | repair of the report | the-way-author, claude-sonnet-5-5 | resumed | [report](reports/author-report.md) | both reruns exit 0 |
| 2026-12-17 00:46 | model probe 1 | the-way-stage, claude-opus-5-5 | answer `ready` | — | opus fixed as the strongest class |
| 2026-12-17 00:49 | review of the whole change | the-way-stage, claude-opus-5-5 | [handoff](reports/review-whole-handoff.md) | [report](reports/review-whole-report.md) | `PASS 8315a4a5`, Minor to fix |
| 2026-12-17 00:56 | fix | the-way-author, claude-sonnet-5-5 | [handoff](reports/fix-handoff.md), `reports/minor-findings.md` | [report](reports/fix-report.md) | done, `8c797a67` |
| 2026-12-17 01:02 | review of the fix | the-way-stage, claude-opus-5-5 | [handoff](reports/review-fix-handoff.md), `reports/minor-findings.md` | [report](reports/review-fix-report.md) | `PASS 8c797a67` |
| 2026-12-17 01:03 | return step | the-way-author, claude-sonnet-5-5 | [handoff](reports/return-handoff.md) | [report](reports/return-report.md) | done, `e39cb55d` |
| 2026-12-17 01:09 | review of the return step | the-way-stage, claude-opus-5-5 | [handoff](reports/review-return-handoff.md) | [report](reports/review-return-report.md) | `PASS e39cb55d` |
| 2026-12-17 01:14 | reconciliation with the target | orchestrator | `git fetch` | — | origin/foundations still at the base; nothing to merge, no decision number to change |
| 2026-12-17 01:18 | request | orchestrator | `request.md` | https://github.com/mariusznazar/the-way/pull/173 | opened as a draft |
| 2026-12-17 01:30 | correction 1 | the-way-author, claude-sonnet-5-5 | [handoff](reports/correction-1-handoff.md), `reports/correction-1-remarks.md`, comment 7790512805 on the request | [report](reports/correction-1-report.md) | done, `73241729`; origin/foundations still at the base, nothing merged |
| 2026-12-17 01:34 | review of correction 1 | the-way-stage, claude-opus-5-5 | [handoff](reports/review-correction-1-handoff.md), `reports/correction-1-remarks.md` | [report](reports/review-correction-1-report.md) | `PASS 73241729` |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| C1 | Form of the plan's log items, author | the recording item `return on condition: task <n> once <condition> — "<words>"`, the closing one `return on condition of <date>: ...` | author report, choice 1 | a second keyword for the closing item | two words for one task on one date cannot be told apart | plan template |
| C2 | A condition met on a row that can no longer move, author | no move, the human is told, a closing item `not moved` | author report, choice 2 | the word left open | a word given for a row in refinement lapses | plan template, lead-project |
| C3 | When a cycle counts as started, author | also where the reader proposes `in cycle` | author report, choice 3 | the row's state alone | small | lead-project |
| C4 | The line on the closed-request return, author | the project orchestrator returns the line before it moves the row | author report, choice 4; review M2 | task_return.md left alone | one sentence to move | task_return.md |
| C5 | Relation and pairs of the new decision, author | derives from WAY-124 only; a pair of examples in both entries | author report, choices 6 and 7 | Verification `none` | two pairs to read at the merge | decisions.md |
| C6 | The whole-change reviewer read WAY-107, WAY-142 and WAY-154 whole except the tail of *Rejected*, orchestrator | bears on nothing judged: the change goes against none of the three and proposes no other answer to them | review report, Unread material | resuming the reviewer | a rejected way taken back unnoticed | request |
| C7 | Kind of the cause of correction 1, orchestrator | `item 8 · defect` | the task's item 5 asks for the line to return in the same move as the document; on the closed-request route the change had them apart | `not-required`, since the review marked the gap outside the task | the audit counts a defect where none was | record, request |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | task.md | orchestrator | — |
| change | `9cb6310d`, `8315a4a5` | the-way-author | PASS with Minor |
| fix | `8c797a67` | the-way-author | PASS |
| return step | `e39cb55d` | the-way-author | PASS |
| correction 1 | `73241729` | the-way-author | PASS |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| base: list of tests failing before the change, taken from the final gate of the merged cycle `cut-by-independent-part` — base `cfe0e8e6` is a merge commit whose tree equals the tree of its second parent (`db443645` both), so the gate was not run on it; that cycle's copy `docs/task-cycles/cut-by-independent-part/cycle.md` (added last in `0d6d5471`) says its final gate ran in CI, so the list is read from *Checks* of request #172 | orchestrator, `gh pr view 172` | CI run on head `12533d8f`: `tests` success, `tests-windows` success; the list is empty | none failing on the base |
| `python -B elements/common/foundation_check.py` | orchestrator, `e39cb55d` | exit 0, 0 errors, no listed line | none |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator | exit 0; tag foundation-review/2026-11-15, merges 46, threshold 60, `reminder: no` | none |
| focused runs of test directories | author and reviewers, heads up to `e39cb55d` | exit 0 each, as `reports/` give | the whole gate not run by any agent |
| final gate | CI | the final gate is the CI run on the request's last head; the cycle has no local time of it; its result stands in *Checks* of the request's description and not in this copy | none |
| the four checks on the copy: private paths, image files, remarks, form of the rounds | orchestrator, copy of the record | exit 0 each, one run each after one cleaning; remarks and form checks on the original exit 0 | none |
| [CI run on head `1cfc317f`](https://github.com/mariusznazar/the-way/actions/runs/49939630261) | CI, Linux and Windows | success: `tests` 1 min 36 s, `tests-windows` 12 min 36 s | none |
| focused checks of correction 1 | author and reviewer, `73241729` | exit 0 each, as `reports/` give | the whole gate not run by any agent |
| `python -B task-cycle/review_reminder.py origin/foundations` after correction 1 | orchestrator | exit 0; merges 46, threshold 60, `reminder: no` | none |

## Return step

- Foundation compared with code: WAY-425 and WAY-153; WAY-269, WAY-154, WAY-124, WAY-142, WAY-144, WAY-315, WAY-107, WAY-134; WAY-293; the part map's project-level entry. Mismatch: two rules had no sentence of reason (WAY-293), added in `project-level/plan/template.md` and `project-level/task_line.md`
- Decisions written or changed: WAY-425, WAY-153
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: project-level
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: row 1 — WAY-425; row 2 — a sentence of WAY-153

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/173, ready
- Description: `request.md` beside this record; form check and private paths check exit 0
- Writes to the task's line in the backlog: the request link added
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened:
  - correction 1, remarks `reports/correction-1-remarks.md`: item 8 · defect
- Process remarks on the-way: none
