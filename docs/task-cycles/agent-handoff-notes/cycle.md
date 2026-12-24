# Cycle record — the way: trzy dopiski w instrukcjach agentów

- Task source: the task's document in the author's private notes, approved 2026-12-24; frozen copy `task.md`
- Task relation: independent
- Product repository: mariusznazar/the-way
- Process pin: `88eec3e7` (the-way itself: the cycle reads its skill from the worktree)
- Target branch and base: `foundations` at `88eec3e7`
- Task branch: `task/agent-handoff-notes`
- Status: request open

## Two questions at start

- Trust boundary: no — the change touches Markdown texts and generated copies of agent type definitions; no file the part map names as a boundary.
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — the task document gives the texts of its points 1, 3 and 4 and their places; row 1 of *Settlements to record* settles the sentence of WAY-148.
- Reserved choice: none
- Execution route and reason: one author without a plan — a few short texts that one agent holds.
- Author: `the-way-author`, class `same` (the orchestrator works on claude-sonnet-5-6): the change reaches several parts (task-cycle, decisions, the guidelines, the generated copies); asked for `sonnet`, worked on claude-sonnet-5-6.
- Strongest class: session ac2057ac, probe 1: asked for `opus`, worked on claude-opus-5-6; fixed: `opus`, the model the human named.
- Plan: none on the one-author route
- Discarded attempt: `none`
- Slices returned too large: `none`
- Agent waiting: native completion notification or a foreground Agent call
- Whole-change review: a fresh `the-way-stage` reviewer, range `88eec3e7..d1d76a08` (7 files, +29 -5), `reports/review-whole-report.md`, first line FAIL; every point of *To do* and row 1 covered; fix reviewed PASS at `fc8cd754`.
- Review rounds:
  - findings `reports/review-whole-findings.md`: review of the whole change, range `88eec3e7..d1d76a08`, `reports/review-whole-report.md`, one Important finding (a paragraph of WAY-148 with no check and not named unchecked); fix `d1d76a08..fc8cd754`, its review `reports/review-fix-report.md`, PASS; nothing remained.
- Weakest-point checks: not yet

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-24 12:05 | removal of finished directories | orchestrator | `python -B task-cycle/remove_merged_worktrees.py --apply --target foundations` | exit 0 | removed three directories of merged tasks; none kept for a human decision |
| 2026-12-24 12:12 | author | `the-way-author`, claude-sonnet-5-6 | `reports/author-handoff.md`, `task-cycle/change/SKILL.md` | `reports/author-report.md` | done with concerns, commit `d1d76a08`; next: probe and review |
| 2026-12-24 12:19 | probe | `the-way-stage`, claude-opus-5-6 | `model probe 1` | none | strongest class fixed |
| 2026-12-24 12:20 | review of the whole change | `the-way-stage`, claude-opus-5-6 | `reports/review-whole-handoff.md`, `task-cycle/review/SKILL.md`, range `88eec3e7..d1d76a08` | `reports/review-whole-report.md` | FAIL, one Important finding; next: fix |
| 2026-12-24 12:25 | fix | `the-way-author` resumed, claude-sonnet-5-6 | `reports/author-fix-handoff.md`, findings `reports/review-whole-findings.md` | `reports/author-fix-report.md` | done, commit `fc8cd754`; next: review of the fix |
| 2026-12-24 12:27 | review of the fix | `the-way-stage` resumed, claude-opus-5-6 | `reports/review-fix-handoff.md`, range `d1d76a08..fc8cd754` | `reports/review-fix-report.md` | PASS, no new finding; next: return step |
| 2026-12-24 12:30 | return step | `the-way-author` resumed, claude-sonnet-5-6 | `reports/author-return-handoff.md` | `reports/author-return-report.md` | done, nothing to correct, no commit, so no review of the step |
| 2026-12-24 12:40 | request | orchestrator | `request.md` | https://github.com/mariusznazar/the-way/pull/189 | opened as a draft at `fc8cd754`; the target branch had not moved, so no merge |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| Q2 | The author's report: invariant entries read in part, the decision index written and not read | Carried to the reviewer of the whole change, who selects its own foundation | `reports/author-report.md`, Unread material | resume the author to read them | a gap the reviewer also misses | review of the whole change |
| Q1 | Who answers questions; arguments of the entry point | The day's advisor session answers; the human limits the full local gate to a machine with at least 6 GB of free memory | arguments of the start | none | none | orchestrator |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | `task.md` | task refinement | none |
| code and texts | `d1d76a08`, `fc8cd754` | the one author | PASS at `fc8cd754` |
| reports | `reports/author-report.md`, `reports/review-whole-report.md`, `reports/author-fix-report.md`, `reports/review-fix-report.md`, `reports/author-return-report.md` | author and reviewer | as their first lines give |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| focused checks, the dash check and the text comparison of the three texts | author, `d1d76a08` and `fc8cd754` | 0, passed | none failed |
| focused checks of the review | reviewer, `d1d76a08` and `fc8cd754` | 0, passed | two installation tests not repeated |
| final gate: the CI run on the request's last head | CI | the cycle has no local time of it; its result stands in *Checks* of the request's description | not yet run at this copy |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator, `fc8cd754` | 0, `reminder: yes`, 62 merges since `foundation-review/2026-11-15`; the backlog holds an open line of the review, so no reminder | none |
| `python -B task-cycle/request_check.py` and `private_paths_check.py` on the description | orchestrator | 0 and 0 | none |

## Return step

- Foundation compared with code: WAY-148, the entries the task names, WAY-370 and the part map of `task-cycle` and `agent-instructions`: nothing to correct
- Decisions written or changed: WAY-148
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: row 1, WAY-148

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/189, draft
- Description: `request.md` beside this record; form check exit 0, two runs
- Working copies left: `none`
- Directories of earlier tasks kept: `none`
- Writes to the task's line in the backlog: none
- Corrections after the request opened: `none`
- Process remarks on the-way: `none`
