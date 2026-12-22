# Cycle record — the way: zasady pisania prozy

- Task source: the task's note in the author's backlog, updated 2026-12-22, frozen as `task.md`
- Task relation: independent
- Product repository: mariusznazar/the-way
- Process pin: none, the-way itself
- Target branch and base: foundations, ac0cfe5503c4be7ee9cbfb33e7a7eab79caccd9d
- Task branch: task/prose-guidelines
- Status: request open

## Two questions at start

- Trust boundary: no
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — the task names the new file, its sections and its seven rules, the line of `AGENTS.md`, the edits of WAY-09, the part map and `README.md`, and settles the five entries in rows 1-5 of *Settlements to record*; its five questions of choice are answered in the task document
- Reserved choice: none
- Execution route and reason: one author without a plan — the change is a few text files and five decision entries, which one agent holds
- Author: the-way-author, class `same` (claude-sonnet-5-6), resumed for the fix and the return step, a class other than `cheaper` because the change spans many parts: guidelines, the decision log, the part map, `README.md` and `AGENTS.md`
- Strongest class: session 7565f4b2: asked for opus (named by the human as the strongest model allowed), the probe worked on claude-opus-5-6; fixed: claude-opus-5-6
- Plan: none
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: native completion notification
- Whole-change review: the-way-stage on claude-opus-5-6, range `ac0cfe55..9c648a1b`, `PASS 9c648a1bb09b96a933a8f196276a696b897c3b0c`, `reports/review-whole-report.md`; files `AGENTS.md` +2 -0, `README.md` +2 -2, `foundations/decisions.md` +143 -6, `foundations/part_map.md` +2 -1, `guidelines/prose.md` +118 -0; every task point and rows 1-5 met, no projected entry carried; 0 blocking, 3 Minor within the task
- Review rounds:
  - findings `reports/review-whole-findings.md`, contradiction no: the fix of the whole-change review's 3 Minor findings within the task, run alone
- Weakest-point checks: author — acceptance criterion 2, the command of point 5 run on the branch prints only forms, a quoted faulty use and the command itself (`reports/author-report.md`, "Own-work check")

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-22 11:55 | start | orchestrator, claude-sonnet-5-6 | `remove_merged_worktrees.py --apply --target foundations`, exit 0 | removed the directory of `handoff-rows-foundation-entries` | worktree and branch made from the base |
| 2026-12-22 11:55 | author | the-way-author, claude-sonnet-5-6 | `reports/author-handoff.md`, `task-cycle/change/SKILL.md` | `reports/author-report.md` | dispatched |
| 2026-12-22 12:03 | author report | the-way-author, claude-sonnet-5-6 | | `reports/author-report.md`, commit `9c648a1b` | done with concerns; mechanical check passed: clean worktree, 5 files in range, every check with its exit code; next: review of the whole change |
| 2026-12-22 12:04 | model probe 1 | the-way-stage, claude-opus-5-6 | | answered `ready` | opus fixed as the strongest class |
| 2026-12-22 12:05 | review of the whole change | the-way-stage, claude-opus-5-6 | `reports/review-whole-handoff.md`, `task-cycle/review/SKILL.md`, range `ac0cfe55..9c648a1b` | `reports/review-whole-report.md` | dispatched |
| 2026-12-22 12:13 | review report | the-way-stage, claude-opus-5-6 | | `reports/review-whole-report.md` | PASS, 3 Minor within the task; next: one fix and its review |
| 2026-12-22 12:14 | fix of Minor findings | the-way-author resumed, claude-sonnet-5-6 | `reports/author-fix-handoff.md`, `reports/review-whole-findings.md`, head `9c648a1b` | `reports/author-fix-report.md` | dispatched |
| 2026-12-22 12:19 | fix report | the-way-author, claude-sonnet-5-6 | | `reports/author-fix-report.md`, commits `7c1de09b`, `64b3f840` | done, 3 of 3 fixed; next: review of the fix |
| 2026-12-22 12:19 | review of the fix | the-way-stage resumed, claude-opus-5-6 | `reports/review-fix-handoff.md`, `reports/review-whole-findings.md`, range `9c648a1b..64b3f840` | `reports/review-fix-report.md` | dispatched |
| 2026-12-22 12:21 | review of the fix | the-way-stage, claude-opus-5-6 | | `reports/review-fix-report.md` | PASS 64b3f840, no finding; next: return step |
| 2026-12-22 12:21 | return step | the-way-author resumed, claude-sonnet-5-6 | `reports/author-return-handoff.md`, `task-cycle/skill/return_step.md` | `reports/author-return-report.md` | dispatched |
| 2026-12-22 12:25 | return step report | the-way-author, claude-sonnet-5-6 | | `reports/author-return-report.md` | done, no correction, no commit, so no review of the return step; target branch unmoved, so no merge; next: request |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | `task.md` | human and refinement | |
| code commit | `9c648a1b` | author | review of the whole change: PASS, 3 Minor |
| code commits | `7c1de09b`, `64b3f840` | author, fix | review of the fix: PASS |
| reports | `reports/author-report.md`, `reports/review-whole-report.md`, `reports/author-fix-report.md`, `reports/review-fix-report.md`, `reports/author-return-report.md` | the agents named in Events | |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| base: list of failing tests taken from the final gate of the merged cycle `handoff-rows-foundation-entries` — base `ac0cfe55` is a merge commit whose tree equals the tree of its second parent (`b7846ffc` both), so the gate was not run on it; the copy `docs/task-cycles/handoff-rows-foundation-entries/cycle.md` (added in `3c0decf9`) says the final gate ran in CI; the merged request #179 *Checks* says the CI run on the last head `9faa8b3d` is green (`tests`, `tests-windows` success) | orchestrator, `git show` and `gh pr view 179` | the list is empty | none |
| final gate | CI on the request's last head | the cycle has no local time of it; its result stands in *Checks* of the request's description and not in the copy | none |
| `python -B elements/common/foundation_check.py` | orchestrator, `64b3f840` | exit 0, `0 errors`, no `listed:` line | none |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator | exit 0, tag `foundation-review/2026-11-15`, merges 53, threshold 60, `reminder: no` | none |

## Return step

- Foundation compared with code: WAY-430 to WAY-434, WAY-09, the entries of *Decisions in play*, the glossary term `guidelines` and the part map entry `agent-instructions`: no mismatch, no correction
- Decisions written or changed: WAY-430, WAY-431, WAY-432, WAY-433, WAY-434, WAY-09 (by the foundation step and the fix)
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: `agent-instructions` (by the foundation step)
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: 1 WAY-430, 2 WAY-431, 3 WAY-432, 4 WAY-433, 5 WAY-434

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/180, draft
- Description: `request.md`, form check exit 0 (1 run), private-paths check exit 0 (1 run)
- Writes to the task's line in the backlog: none
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened: none
- Process remarks on the-way:
  - the orchestrator: `product-guidelines/reading.md` opens with a condition (user interface, code or tests) narrower than its rule of selection by *Applies to*, so a change of prose alone may seem to fall outside the reading of guidelines; the author named it in the return step (`.runs/task-cycles/prose-guidelines/reports/author-return-report.md`)
