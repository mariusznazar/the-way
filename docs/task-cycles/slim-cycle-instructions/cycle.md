# Cycle record — the way: odchudzić instrukcje cyklu zadania

- Task source: the task's note in the author's backlog, ready for cycle, 2026-12-22; frozen copy `task.md`
- Task relation: independent
- Product repository: mariusznazar/the-way
- Process pin: `49639a42` (the-way itself)
- Target branch and base: `foundations`, `49639a42`
- Task branch: `task/slim-cycle-instructions`
- Status: request open

## Two questions at start

- Trust boundary: no — the task changes none of the five files the part map names for task-cycle.
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — each settlement row carries its meaning and its place, and each question of the task has an answer with its source; the layout of the one stop procedure and a flag's name are choices of how to make what is settled.
- Reserved choice: none
- Execution route and reason: one author without a plan — the change is one coherent rewriting of the cycle's instructions, one script and its decisions; splitting the merges of the same files across slices would hide differences between the descriptions merged.
- Author: the-way-author, class `strongest` (claude-opus-5-6) — the change needs design: five rules described in several places are merged into one place each without losing a difference.
- Strongest class: session 92b55a12, try 1: asked for opus, the probe's agent worked on claude-opus-5-6; fixed claude-opus-5-6.
- Plan: none on the one-author route
- Discarded attempt: `none`
- Slices returned too large: `none`
- Agent waiting: native completion notification
- Whole-change review: a the-way-stage agent that made none of the change, claude-opus-5-6; range `49639a42..1c8a770d`; `FAIL 1c8a770d7c7751c0d66c48950911bc4e9587a967`, `reports/review-whole-report.md`; 18 files, +625 -815
- Review rounds:
  - findings `reports/review-whole-findings.md`, contradiction yes: review of the whole change, range `49639a42..1c8a770d`, `reports/review-whole-report.md`; blocking: `--apply` misses an item whose words stand in the opening line of the remarks (WAY-294), with one Minor finding within the task; fix `1c8a770d..6814a8fb`, `reports/author-fix-report.md`, its review `reports/review-fix-report.md`, `PASS`; no blocking finding remained
- Weakest-point checks: author — merging loses no sentence; the texts of the base laid beside the new ones sentence by sentence showed one loss, repaired in `1c8a770d` (`reports/author-report.md`). Fix — a second run changes nothing for any item; a random trial of 4000 records found no case (`reports/author-fix-report.md`)

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-22 22:00 | step 4, earlier directories | orchestrator | `python -B task-cycle/remove_merged_worktrees.py --apply --target foundations` | exit 0 | removed the directory of `audit-proposes-removals`; none kept for a human |
| 2026-12-22 22:01 | model probe 1 | the-way-stage, claude-opus-5-6 | prompt: answer `ready` | ready | strongest class fixed |
| 2026-12-22 22:02 | author | the-way-author, claude-opus-5-6 | `reports/author-handoff.md` | `reports/author-report.md` | done: `faa7bb9b`, `1c8a770d`; mechanical check passed (clean tree, focused tests and foundation check with exit codes, size 289969 to 276289) |
| 2026-12-22 22:40 | review of the whole change | the-way-stage, asked for claude-opus-5-6 | `reports/review-whole-handoff.md` | `reports/review-whole-report.md` | `FAIL 1c8a770d`: 1 Important, 1 Minor within the task |
| 2026-12-22 22:52 | fix of the review's findings | the-way-author resumed, claude-opus-5-6 | `reports/author-fix-handoff.md`, `reports/review-whole-findings.md` | `reports/author-fix-report.md` | done: `6814a8fb`; both findings fixed |
| 2026-12-22 23:03 | review of the fix | the-way-stage resumed, claude-opus-5-6 | `reports/review-fix-handoff.md`, `reports/review-whole-findings.md` | `reports/review-fix-report.md` | `PASS 6814a8fb` |
| 2026-12-22 23:07 | return step | the-way-author resumed, claude-opus-5-6 | `reports/author-return-handoff.md` | `reports/author-return-report.md` | `done`, no commit: every compared entry matched, so no review of the step |
| 2026-12-22 23:15 | request | orchestrator | `request.md` | https://github.com/mariusznazar/the-way/pull/182 | opened as a draft |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| Q1 | Who answers questions; the arguments of the entry point | the day advisor answers in the author's name; long runs go in the background; strongest model allowed: opus | arguments of the start | none | none | the cycle |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | `task.md` | — | — |
| change and foundation entries | `49639a42..1c8a770d` | author | — |
| author report | `reports/author-report.md` | author | — |
| fix | `6814a8fb`, `reports/author-fix-report.md` | author | `PASS`, `reports/review-fix-report.md` |
| return step | `reports/author-return-report.md` | author | no commit |
| review of the whole change | `reports/review-whole-report.md`, probe `reports/review-whole-probe.py` | reviewer | FAIL |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| base: list of failing tests taken from the final gate of the merged cycle `audit-proposes-removals` — base `49639a42` is a merge commit whose tree equals the tree of its second parent (`a3de900e` both), so the gate was not run on it; the copy `docs/task-cycles/audit-proposes-removals/cycle.md` (added in `a8bf9cb5`) says the final gate ran in CI; the merged request #181 *Checks* gives a green run on the last head `aa93dea9` and no test failing before the change | orchestrator, `git show` and `gh pr view 181` | the list is empty | none |
| focused tests of `task-cycle`, `project-level`, `process-audit`, `elements/common`, `agent-instructions`, `elements/part-map`, `product-guidelines`, `instruction-files` | author, before and at `1c8a770d`, own system | 0 each; the longest 820 s | none |
| `python -B elements/common/foundation_check.py`, `ruff format --check .`, `ruff check .` | author, `1c8a770d` and `6814a8fb` | 0 each | none |
| `python -B elements/common/foundation_check.py` | orchestrator, `6814a8fb`, without the switch | 0, `0 errors`, no `listed:` line | none |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator, `6814a8fb` | 0, tag `foundation-review/2026-11-15`, merges 55, threshold 60, `reminder: no` | none |
| `python -B task-cycle/cycle_stages.py`, `python -B task-cycle/cycle_measures.py` | orchestrator | 0 each | none |
| final gate | CI on the request's last head | the cycle has no local time of it; its result stands in *Checks* of the request's description and not in the copy | none |

## Return step

- Foundation compared with code: WAY-160, WAY-260, WAY-287, WAY-294, WAY-300, the invariant `blocked-request-wording`, the part `task-cycle`, the withdrawn rows of WAY-163, WAY-295 and WAY-358, the entries the task names and those the search found (WAY-24, WAY-34): no mismatch
- Decisions written or changed: WAY-160, WAY-260, WAY-287, WAY-294, WAY-300; WAY-295 withdrawn
- Invariants written or changed: `blocked-request-wording` (the task, *Decisions in play*)
- Environment facts: none
- Glossary terms: none
- Part-map changes: `task-cycle` no longer depends on `process-audit`
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: 1 WAY-160; 2 WAY-294; 3 WAY-260; 4 WAY-294, WAY-295 withdrawn; 5 WAY-287; 6 WAY-300; 7 `task-cycle/skill/blocked_stop.md`

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/182, draft
- Description: `request.md`; `request_check.py` exit 0 and `private_paths_check.py` exit 0, 1 run each
- Writes to the task's line in the backlog: none
- Working copies left: `none`
- Directories of earlier tasks kept: `none`
- Corrections after the request opened: `none`
- Process remarks on the-way:
  - review of the whole change, .runs/task-cycles/slim-cycle-instructions/reports/review-whole-report.md: The task names the five repeated rules in the appendix as Z4, Z20, Z21, Z22 and Z23. The appendix has no Z20 to Z23, and its entries named Z4 concern other matters. I found the same material there under D1 to D5 of its table of the task cycle.
  - the orchestrator: the reviewer's report says that its random trial made records in the system's temporary directory, against the rule of working copies; they were removed.
