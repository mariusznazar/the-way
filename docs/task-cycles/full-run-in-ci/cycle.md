# Cycle record — the-way: the block in AGENTS.md makes the CI run the full run before a merge

- Task source: the task's document in the author's backlog, accepted 2026-12-29
- Task relation: independent
- Product repository: the-way
- Process pin: `9614d4fd` (the-way itself)
- Target branch and base: foundations, 9614d4fdd5249fff1970fb3b9b08330b78cdff22
- Task branch: task/full-run-in-ci
- Status: request open

## Two questions at start

- Trust boundary: yes — installation/install.py (files from outside); only the text it writes changes; every code review is told.
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — the task gives the block's three texts and the two settlements with their place (WAY-16)
- Reserved choice: none
- Execution route and reason: one author without a plan; one installer text, one README row, two tests and one decision paragraph fit one agent
- Author: the-way-author, class same (worked on claude-sonnet-5-6): it writes binding sentences of a foundation decision
- Strongest class: session 5f1c529b: asked opus, probe worked on claude-opus-5-6; fixed: opus
- Plan: none on the one-author route
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: native completion notification
- Whole-change review: a fresh the-way-stage on claude-opus-5-6, range 9614d4fd..b04e0087, `PASS b04e00879db1a134f701db991ebd534a6647af28`, reports/review-whole-report.md; 5 files, +38 lines net; covers To do 1-4 and both settlement rows
- Review rounds:
  - findings `reports/fix-1-findings.md`: the two Minor findings of the review of the whole change, fixed alone (no blocking finding), commit 14f71f9a; review of the fix reports/review-fix-report.md, PASS 14f71f9a, nothing reverted
- Weakest-point checks:

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-29 21:10 | start | orchestrator (claude-sonnet-5-6) | | | checkout fast-forwarded bc3ad67e to 9614d4fd (untracked run_new.log left in place), skill re-read by its diff; remove_merged_worktrees.py --apply --target foundations exit 0, removed one finished worktree |
| 2026-12-29 21:18 | author | the-way-author, claude-sonnet-5-6 | reports/author-handoff.md, task-cycle/change/SKILL.md, task.md | reports/author-report.md | done, commit b04e0087 |
| 2026-12-29 21:37 | model probe 1 | the-way-stage, claude-opus-5-6 | none | none | opus fixed |
| 2026-12-29 21:38 | review of the whole change | the-way-stage, asked for opus | reports/review-whole-handoff.md | reports/review-whole-report.md | PASS b04e0087, 2 Minor within the task, 1 out of scope |
| 2026-12-29 21:50 | fix 1 (Minor findings alone) | the-way-author resumed, claude-sonnet-5-6 | reports/author-fix-handoff.md, reports/fix-1-findings.md | reports/author-fix-report.md | done, commit 14f71f9a |
| 2026-12-29 22:10 | review of fix 1 | the-way-stage resumed, claude-opus-5-6 | reports/fix-1-findings.md, reports/author-fix-report.md | reports/review-fix-report.md | PASS 14f71f9a, no new finding |
| 2026-12-29 22:12 | return step | the-way-author resumed, claude-sonnet-5-6 | reports/author-return-handoff.md | reports/author-return-report.md | done, no commit |
| 2026-12-29 22:20 | closing the reading gap | the-way-stage (reviewer) resumed, claude-opus-5-6 | message naming the entries | reports/review-reading-report.md | PASS 14f71f9a, one Minor within the task (README sentence), after the one fix round, goes to the request list |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| Q1 | The task's third text lists three causes of no result, WAY-160 four | add "the host does not answer" to the block | task, answer to question 1 and its source | keep the three causes word for word | one clause to remove | author |
| Q2 | Human's arguments: a light cycle, no full local run, strongest model opus | focused test runs with --jobs 2, CI is the final gate | the entry point's arguments | full local run | none, CI runs it | author, orchestrator |
| Q3 | Minor finding 1 rewords two sentences the task gives word for word | make the two small rewordings; ask the day advisor without waiting | review-whole-report.md; WAY-161 fixes a Minor finding within the task | keep the sentences word for word | two short edits to revert | author (fix 1); the day advisor, for the human and not confirmed by them, answered 'a' (make both edits, meaning unchanged) |
| Q4 | The reviewer of the whole change left WAY-33, WAY-114, WAY-134, WAY-392 read by heading alone | no gap: the reviewer selected them from the index, and they rule how the foundation and tests are worked, not the block | report, Unread material; WAY-150 | resume the reviewer | a missed remark on method | orchestrator |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | task.md | | |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| python -B gate/run_tests.py installation; elements/common; agent-instructions; instruction-files; product-guidelines (one directory per call) | author, b04e0087, Windows | exit 0 each | none |
| python -B gate/run_tests.py installation; agent-instructions; python -B elements/common/foundation_check.py | author, 14f71f9a | exit 0 each | full run not run by any agent |
| focused tests, foundation check, instruction-file check | reviewer, b04e0087 and 14f71f9a | exit 0 each | none |
| python -B task-cycle/review_reminder.py origin/foundations | orchestrator | exit 0, 66 merges over 60, reminder: yes; the backlog holds an open line of the review, so the description says nothing | none |
| final gate | CI on the request's last head | the final gate is the CI run on the request's last head; the cycle has no local time of it and its result stands in *Checks* of the request's description | |

## Return step

- Foundation compared with code: WAY-16, WAY-160, WAY-418, the part map entry installation and the glossary entry gate, compared with the code: nothing to correct (reports/author-return-report.md)
- Decisions written or changed: WAY-16
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: row 1 - WAY-16; row 2 - WAY-16

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/193, draft until CI
- Description: request.md beside this record; form check exit 0, private paths check exit 0
- Writes to the task's line in the backlog:
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened: none
- Process remarks on the-way:
  - reports/author-report.md: The handoff says the docstring of `gate/run_tests.py` tells how to name directories for one batched run with `--jobs 2`; it takes one `DIRECTORY` only.
