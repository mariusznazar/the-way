# Cycle record — the way: poprawki z przeglądu warstwy AI 8.12

- Task source: the task's note in the author's backlog (frozen copy `task.md`), status `ready for cycle`, accepted 2026-12-08
- Task relation: independent
- Product repository: https://github.com/mariusznazar/the-way.git
- Process pin: `06d828db`
- Target branch and base: foundations, `06d828db98251f6433149fa2faf33df354b0a15a`
- Task branch: task/ai-review-08-12-fixes
- Status: request open

## Two questions at start

- Trust boundary: no
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — the task settles where each sentence stands (questions 1, 3, 4, 5), which way the row reference is fixed (question 2) and its form; the exact shell command that leaves out `.the-way` and the final wording are how to make what is settled
- Reserved choice: none
- Execution route and reason: one author without a plan — three instruction files, a few sentences each, one agent holds it
- Author: `the-way-author`, class `cheaper`, asked for haiku, worked on claude-haiku-5-5, for the code, the foundation step and the return step
- Strongest class: session 34400b7a — probe 1 asked for opus, worked on claude-opus-5-5; fixed: claude-opus-5-5 (the human named opus at the start)
- Plan: none on the one-author route
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: native completion notification
- Whole-change review: `the-way-stage` on the strongest class, not the author; range 06d828db..f4eb26b1; `PASS f4eb26b12b99459ec816b48f312462581b0fc3c6`, `reports/review-whole-report.md`; 3 files, +19 -7; every item of *To do*, the acceptance criterion and both settlement rows met; 4 decisions read whole
- Review rounds:
  - findings `reports/review-whole-findings.md`, contradiction no: the fix of the three Minor findings of the whole-change review, alone; range of the review 06d828db..f4eb26b1; fix range f4eb26b1..2e254178; review of the fix PASS 2e254178 (`reports/review-fix-report.md`), one new Minor, not fixed
- Weakest-point checks: author — the acceptance criterion (the command in a product must not search `.the-way`); a probe product with the submodule; the pinned files were left out; `reports/author-report.md`

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-08T22:40 | start | orchestrator | task document, `task-cycle/skill/SKILL.md` | this record, `task.md` | `remove_merged_worktrees.py --apply --target foundations` exit 0; branch and worktree created from `origin/foundations`; gate on the base started in `.runs/base/` |
| 2026-12-08T22:50 | author dispatch | `the-way-author`, asked for haiku | `reports/author-handoff.md`, `task-cycle/change/SKILL.md`, base 06d828db | `reports/author-report.md` | done at the next row |
| 2026-12-08T22:51 | model probe 1 | `the-way-stage`, claude-opus-5-5 | prompt `answer ready` | `cycle_stages.py` row `model probe 1` | opus fixed as the strongest class |
| 2026-12-08T22:55 | author return | `the-way-author`, claude-haiku-5-5 | `reports/author-handoff.md` | `reports/author-report.md`, commit f4eb26b1 | done; report returned for repair: no own-work check with its requirement named, no statement on the walk, the search of other places described two ways |
| 2026-12-08T23:00 | author report repaired | `the-way-author`, claude-haiku-5-5 | resumed for the report | `reports/author-report.md` | done, no new commit; head f4eb26b1 |
| 2026-12-08T23:01 | whole-change review dispatch | `the-way-stage`, asked for claude-opus-5-5 (opus) | `reports/review-whole-handoff.md`, `task-cycle/review/SKILL.md`, range 06d828db..f4eb26b1 | `reports/review-whole-report.md` | waiting |
| 2026-12-08T23:08 | whole-change review return | `the-way-stage`, claude-opus-5-5 (confirmed by `stages.md`) | `reports/review-whole-handoff.md` | `reports/review-whole-report.md`, `reports/review-whole-probe.sh` | PASS f4eb26b1; 3 Minor within the task; fix them |
| 2026-12-08T23:09 | fix dispatch | `the-way-author` resumed, claude-haiku-5-5 | `reports/author-fix-handoff.md`, `reports/review-whole-findings.md` | `reports/author-fix-report.md` | waiting |
| 2026-12-08T23:12 | fix return | `the-way-author`, claude-haiku-5-5 | `reports/author-fix-handoff.md` | `reports/author-fix-report.md`, commit 2e254178 | done; report returned for repair: no own-work check, one check without command and exit code |
| 2026-12-08T23:14 | fix report repaired | `the-way-author`, claude-haiku-5-5 | resumed for the report | `reports/author-fix-report.md` | done, no new commit; head 2e254178 |
| 2026-12-08T23:15 | review of the fix dispatch | the same reviewer resumed, claude-opus-5-5 | `reports/review-fix-handoff.md`, `reports/review-whole-findings.md`, range f4eb26b1..2e254178 | `reports/review-fix-report.md` | waiting |
| 2026-12-08T23:17 | review of the fix return | `the-way-stage`, claude-opus-5-5 | `reports/review-fix-handoff.md` | `reports/review-fix-report.md` | PASS 2e254178; 1 new Minor (a long line), goes to the request's list |
| 2026-12-08T23:18 | return step dispatch | `the-way-author` resumed, claude-haiku-5-5 | `reports/author-return-handoff.md`, head 2e254178 | `reports/author-return-report.md` | waiting |
| 2026-12-08T23:20 | return step return | `the-way-author`, claude-haiku-5-5 | `reports/author-return-handoff.md` | `reports/author-return-report.md` | done, no commit, so no review of it; head 2e254178 |
| 2026-12-08T23:22 | reconciliation | orchestrator | `git fetch --tags origin` | target `06d828db`, the base | nothing to merge, nothing to renumber |
| 2026-12-08T23:30 | request | orchestrator | `request.md` | https://github.com/mariusznazar/the-way/pull/167 | opened as a draft; the record is copied and committed next |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| Q1 | The session checkout stands on task/mit-licence, not on the target branch, so step 4 cannot fast-forward it | go on from this checkout; the task branch is created from `origin/foundations` after a fetch | the human's argument of the start says so; `git diff HEAD origin/foundations` is empty, so the skill read is the one of the target branch | stop and ask | none while the trees are identical | whole cycle |
| Q2 | The base is a merge with a tree identical to its second parent; does step 4 allow skipping the gate on the base? | run the gate on the base | the merged branch task/mit-licence holds no copy of a cycle record (`git log --diff-filter=A` over `docs/task-cycles` lists nothing) | take the result from the request's page | one extra gate run in the background | verification |
| Q3 | The fix report names `reports/review-whole-probe.sh` as unread | no step: the findings file gives the probes' results, and the reviewer who wrote the probe reviews the fix | `reports/author-fix-report.md`, Unread material | resume the author to read it | none | review of the fix |
| Q4 | The fix of the Minor findings: the pipe needs `xargs`, which Windows PowerShell lacks, while the task's *Context* says it works outside Claude Code's Bash | the three sentences name a POSIX shell such as Git Bash, the repository's root, and that the printed matches decide, not the exit code (the fix's author) | `reports/review-whole-findings.md`; `Get-Command xargs` in Windows PowerShell finds nothing (checked by the reviewer and the orchestrator) | a second form of the command for PowerShell | an agent in PowerShell has to switch shell | the request, item of kind 5 |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | `task.md` | human and refinement | — |
| code commit | f4eb26b1 | author | whole-change review PASS |
| fix commit | 2e254178 | author | review of the fix PASS |
| reports | `reports/` | author, reviewer | — |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| base: `python -B task-cycle/gate_times.py --output ../task-cycles/ai-review-08-12-fixes/gate_times.md -- python -B gate/run_tests.py` | orchestrator, 06d828db in `.runs/base/`, Windows | exit 0; 1989 tests in 11 directories, every directory passed; 726 s | none failing on the base |
| `python -B elements/common/foundation_check.py` | orchestrator, 2e254178 | exit 0; 0 errors, no `listed:` line | none |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator | exit 0; tag foundation-review/2026-11-15, merges 40, threshold 60, `reminder: no` | none |
| `task-cycle/cycle_stages.py` and `task-cycle/cycle_measures.py` with `--output`, session 34400b7a | orchestrator | exit 0 and exit 0; a warning: 2 tool calls of the orchestrator with no readable result | none |
| final gate | CI | the final gate is the CI run on the request's last head; the cycle has no local time of it; its result stands in *Checks* of the request's description, not in this copy | — |

## Return step

- Foundation compared with code: WAY-420, WAY-148, WAY-12, WAY-99 and the part map entries `task-cycle` and `glossary` compared with the change: all still match; the change adds no code (`reports/author-return-report.md`)
- Decisions written or changed: none
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: row 1 — `task-cycle/change/SKILL.md`, `elements/glossary/skill/decide_entry.md`, `task-cycle/plan/SKILL.md`; row 2 — `task-cycle/plan/SKILL.md`; no foundation entry

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/167, draft until the record is linked, then ready
- Description: `request.md` beside this record; `request_check.py` exit 0 and `private_paths_check.py` exit 0, one run each before the request opened
- Writes to the task's line in the backlog: none
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened: none
- Process remarks on the-way:
  - whole-change review, .runs/task-cycles/ai-review-08-12-fixes/reports/review-whole-report.md: The task's *Context* (task.md, the AIR-818 note on `rg` in `PATH`) says that
    `git ls-files -z | xargs -0 rg …` works outside Claude Code's Bash too. In Windows PowerShell 5.1
    on the same machine, `xargs` is not found (Minor 3).
