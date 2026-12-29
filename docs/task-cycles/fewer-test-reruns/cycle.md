# Cycle record — the-way: fewer repeated tests and measurements in the task cycle

- Task source: the task's note in the author's backlog, created 2026-12-29, `Status: ready for cycle`
- Task relation: independent
- Product repository: github.com/mariusznazar/the-way
- Process pin: `f540a6a2b6bb3e739558151fedd8574eeee5d622`
- Target branch and base: foundations, `f540a6a2b6bb3e739558151fedd8574eeee5d622`
- Task branch: task/fewer-test-reruns
- Status: request open

## Two questions at start

- Trust boundary: no
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — row 1 of *Settlements to record* settles the decision, and points 1–8 of *To do* with the answers to questions 1–7 settle where each rule goes and what it says
- Reserved choice: none
- Execution route and reason: one author without a plan — text of three method files and one decision, which one agent holds
- Author: `the-way-author`, class `strongest` (claude-opus-5-6, asked for), since the change writes interlocking rules into the methods of three stages and needs design of their wording
- Strongest class: probe 1 — asked for opus, worked on claude-opus-5-6; fixed: claude-opus-5-6
- Plan: none on the one-author route
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: native completion notification
- Whole-change review: the-way-stage on claude-opus-5-6; range f540a6a2..c84f8cfd; `FAIL c84f8cfd0c913863addfd73259a4a9fdf9337984`; `reports/review-whole-report.md`
- Review rounds:
  - findings `reports/review-whole-findings.md`: range f540a6a2..c84f8cfd, `reports/review-whole-report.md`; blocking I1, and the Minor findings M1 and M2 in the same fix; fix range c84f8cfd..a31f5f5a; `reports/review-fix-report.md`, PASS; no blocking finding remained
  - findings `reports/correction-1-remarks.md`: correction 1 after the human's remarks; range 7ee87798..4b712168; `reports/review-correction-1-report.md`, PASS; no finding
- Weakest-point checks: author, the change: that no other sentence sends back a report which leaves a measurement; failed once at step 9, corrected (`reports/author-report.md`). Fix: that the rule reaches all three recoveries (`reports/fix-report.md`). Return step: that no other entry states the old rule (`reports/return-report.md`)

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-29 | start | orchestrator | user: strongest allowed model opus; work on fresh origin/foundations (PR 194 merged); run tests in larger batches in the background on 2 processes, no local full run, CI on the request suffices; questions go to the day advisor session without holding other work | — | checkout fast-forwarded ccb57793 to f540a6a2; `remove_merged_worktrees.py --apply --target foundations` exit 0, removed the fewest-slices worktree |
| 2026-12-29 | model probe 1 | the-way-stage, claude-opus-5-6 | — | ready | strongest class fixed |
| 2026-12-29 | change | the-way-author, asked for opus | `reports/author-handoff.md`, `task-cycle/change/SKILL.md`, `task.md`, base f540a6a2 | `reports/author-report.md`, c84f8cfd | done; all checks it ran exit 0 |
| 2026-12-29 | review of the whole change | the-way-stage, asked for claude-opus-5-6 | `reports/review-whole-handoff.md`, `task-cycle/review/SKILL.md`, range f540a6a2..c84f8cfd | `reports/review-whole-report.md` | FAIL c84f8cfd: 1 Important, 2 Minor within the task, 3 outside |
| 2026-12-29 | fix | the-way-author resumed, asked for claude-opus-5-6 | `reports/fix-handoff.md`, `reports/review-whole-findings.md`, from c84f8cfd | `reports/fix-report.md`, a31f5f5a | done; I1, M1, M2 fixed |
| 2026-12-29 | review of the fix | the-way-stage resumed, claude-opus-5-6 | findings `reports/review-whole-findings.md`, range c84f8cfd..a31f5f5a | `reports/review-fix-report.md` | PASS a31f5f5a, 1 new Minor, not fixed |
| 2026-12-29 | return step | the-way-author resumed, claude-opus-5-6 | `reports/return-handoff.md` | `reports/return-report.md` | done, no commit, so no review |
| 2026-12-29 | reconciliation | orchestrator | fetch; origin/foundations still f540a6a2 | — | nothing to merge, no renumbering |
| 2026-12-29 | request | orchestrator | `request.md` | pull request 195, draft | opened; marked ready |
| 2026-12-29 | correction 1 | the-way-author resumed, claude-opus-5-6 | `reports/correction-handoff.md`, `reports/correction-1-remarks.md`, from 7ee87798; fetch showed nothing to merge | `reports/correction-1-report.md`, 4b712168 | done, both remarks made |
| 2026-12-29 | review of correction 1 | the-way-stage resumed, claude-opus-5-6 | `reports/correction-1-remarks.md`, range 7ee87798..4b712168 | `reports/review-correction-1-report.md` | PASS 4b712168, no finding |
| 2026-12-29 | return step of correction 1 | the-way-author resumed, claude-opus-5-6 | `reports/return-handoff.md`, same range | `reports/return-correction-1-report.md` | done, no commit |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| Q2 | Where do ordered runs go, since a pushed task branch cannot follow a reset (finding I1) | A branch of its own for each run | `reports/review-whole-report.md`, `reports/fix-report.md` | a forced push; a new name for the task branch | one section of the new file | fix |
| Q3 | A measurement that misses a requirement and arrives after the whole-change review started (author) | Fixed, with a review of its own | `reports/author-report.md`, choice 2 | the record alone | one more fix round | author |
| Q4 | Where the fix after a red ordered run is recorded (author) | In Events, not in Review rounds | `reports/author-report.md`, choice 3 | the first form of Review rounds | the audit does not count these fixes | author |
| Q5 | Is a measurement left by a later fix or correction awaited (author) | Before the review of that fix or correction | `reports/author-report.md`, choice 6 | not said | one sentence | author |
| Q6 | A run that cannot be cancelled, which remark 1 does not cover (author, correction 1) | It keeps its branch, named in Events and in Checks | `reports/correction-1-report.md` | delete the branch all the same | one sentence | correction |
| Q1 | No full gate on the cycle's own system (user, at start) | The CI run on the request's last head is the final gate | WAY-160; `agent-instructions/README.md`, "Check the change" | a local full run | none where CI answers | author, gate |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | `task.md` | the task's refinement | — |
| code and foundation | c84f8cfd, a31f5f5a | author | PASS after one fix |
| author's report | `reports/author-report.md` | author | — |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| `foundation_check.py`, `check_instructions.py`, `skill_entry_points.py` | author, c84f8cfd, Windows | 0 | none |
| `gate/run_tests.py` for task-cycle, elements/common, product-guidelines, agent-instructions, process-audit, gate, instruction-files, installation | author, Windows | 0 each | no full run; CI is the final gate |
| `foundation_check.py` | author, a31f5f5a, Windows | 0, 0 errors | none |
| CI run on the request's last head | the final gate | result stands in *Checks* of the request's description, not in this copy | no local full run, so no local time of it |
| `review_reminder.py origin/foundations` | orchestrator | 0; tag foundation-review/2026-11-15, merges 68, threshold 60, reminder yes; an open backlog line of the review stands, so the description says nothing | none |
| `private_paths_check.py` on the copy of the record | orchestrator, record commit ddf76a9f | 0, 15 files, 1 run | none |
| `image_files_check.py` on the copy | orchestrator | 0, 1 run | none |
| `remarks_check.py`, `--apply` on the original and without it on the copy | orchestrator | 0 and 0 | none |

## Return step

- Foundation compared with code: WAY-441 and the entries the task names and the searches found, with the part map: nothing no longer matched
- Decisions written or changed: WAY-441, written by the foundation step
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: row 1, WAY-441

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/195, draft
- Description: `request.md` beside this record; `request_check.py` exit 0, 1 run
- Writes to the task's line in the backlog: none
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened:
  - correction 1, remarks `reports/correction-1-remarks.md`: item 8 · defect, item 8 · not-required
- Process remarks on the-way:
  - reports/author-report.md: The task does not say what happens to a measurement that misses a requirement when its result comes after the review of the whole change has started (choice 2).
  - reports/review-whole-report.md: A rule for a rejected push after a reset of the task branch: searched in `task-cycle`, not found beyond "a rejected push is investigated" in step 12 of `task-cycle/skill/SKILL.md`.
