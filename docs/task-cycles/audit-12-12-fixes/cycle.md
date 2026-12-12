# Cycle record — the way: small fixes from the process audit of 12.12 and the review of the AI layer

- Task source: the task's note in the author's backlog, `Status: ready for cycle`, updated 2026-12-12; frozen copy `task.md` beside this record
- Task relation: independent
- Product repository: the-way (the process itself)
- Process pin: none — the-way itself; the cycle reads the-way from the task's worktree
- Target branch and base: foundations, `c81d2fa3`
- Task branch: task/audit-12-12-fixes
- Status: request open

## Two questions at start

- Trust boundary: yes — files from outside: the command that counts the audit reads records of cycles from git history of product repositories; the part map names `process-audit/audit_count.py` and `process-audit/record_reading.py` among others, and the change touches both. Every code review of the cycle checks crafted input at this boundary.
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — each item of *To do* is settled: questions 1, A1–A4 and AIR-846 of the task carry their answers and rejected ways, each of the five rows of *Settlements to record* names its place, and the split of the mechanism measures follows the form the cost already has.
- Reserved choice: none
- Execution route and reason: one author without a plan; the nine items are settled, each small, the code part is one script of the audit with its modules, and one agent can hold them together. No open design choice, so no spec.
- Author: agent type `the-way-author`, class `same` (the orchestrator's model is Sonnet 5.5), reason: a change across many parts (the audit's code and tests, its skill, the record template, two method files and two decisions); asked for `sonnet`, worked on `claude-sonnet-5-5` (read from `stages.md`); resumed for the fix of the Minor findings and for the return step; no replacement.
- Strongest class: session f2088476, probe 1: asked for `opus` (named by the human in the arguments of the entry point), the probe's agent worked on `claude-opus-5-5`; model fixed: `opus`.
- Plan: none
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: background dispatch with completion notification of Claude Code
- Whole-change review: a fresh `the-way-stage` on `claude-opus-5-5`; range `c81d2fa3..5306a5fd`; `PASS 5306a5fd`, `reports/review-whole-report.md`; 15 files, 668 lines added and 290 removed; every item of *To do* and every row of *Settlements to record* met, row 4 save Minor 2, fixed in the round below
- Review rounds:
  - findings `reports/review-whole-findings.md`, contradiction no: the fix of the whole-change review's three Minor findings within the task, alone (no blocking finding); fix range `5306a5fd..a1f46f4c`, `reports/author-fix-report.md`; review of the fix `PASS a1f46f4c`, `reports/review-fix-report.md`; no new finding, no revert
  - review `reports/review-return-report.md`, PASS: the review of the return step, range `a1f46f4c..3aba9a88`; one Minor finding, left in the request's list, no fix
- Weakest-point checks: author — point 6 of *To do* (all tables of the mechanism measures carry the repository consistently on a real history); the whole count run on this checkout's history under two repository keys and compared with the base's code: 148 tables, 0 rows of another width, differences only in the mechanism series and their unknown values; `reports/author-report.md`

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-12, before 12:32 | start | orchestrator | checkout `foundations` current with origin at `c81d2fa3`, tree clean | — | — |
| 2026-12-12, before 12:32 | cleanup of finished directories | orchestrator | `python -B task-cycle/remove_merged_worktrees.py --apply --target foundations` | exit 0; one directory removed (`ai-review-09-12-fixes`); no cycle directory kept for a human | — |
| 2026-12-12 12:32 | worktree and record | orchestrator | branch from `c81d2fa3`, frozen task | — | dispatch the author |
| 2026-12-12 | author | `the-way-author`, `claude-sonnet-5-5` | `reports/author-handoff.md`, `task-cycle/change/SKILL.md` (whole change as the one author), base `c81d2fa3` | `reports/author-report.md` | dispatched; waiting |
| 2026-12-12 | model probe 1 | `the-way-stage`, asked for `opus`, worked on `claude-opus-5-5` | asked to answer `ready` | — | answered `ready`; `opus` fixed |
| 2026-12-12 13:01 | author returned | orchestrator | mechanical: worktree clean, commits `1982c00a`, `5306a5fd`, head `5306a5fd`, 15 files, checks with commands and results, all required sections present | `reports/author-report.md` | `done`; dispatch the review of the whole change |
| 2026-12-12 13:02 | review of the whole change | `the-way-stage`, asked for `opus` | `reports/review-whole-handoff.md`, `task-cycle/review/SKILL.md`, range `c81d2fa3..5306a5fd` | `reports/review-whole-report.md` | dispatched |
| 2026-12-12 13:09 | review returned | orchestrator | — | `reports/review-whole-report.md`, `reports/review-whole-findings.md` | `PASS 5306a5fd`; 0 blocking, 3 Minor within the task, 0 outside; 6 decisions read whole; unread material: none bearing; dispatch one fix |
| 2026-12-12 13:10 | fix of the Minor findings | `the-way-author`, resumed, `claude-sonnet-5-5` | `reports/author-fix-handoff.md`, `reports/review-whole-findings.md`, fix range from `5306a5fd` | `reports/author-fix-report.md` | dispatched |
| 2026-12-12 13:15 | fix returned | orchestrator | mechanical: worktree clean, one commit `a1f46f4c`, 3 files | `reports/author-fix-report.md` | `done`; 3 of 3 fixed, none contested; defects left uncorrected: none; dispatch the review of the fix |
| 2026-12-12 13:16 | review of the fix | `the-way-stage`, resumed, `claude-opus-5-5` | `reports/review-fix-handoff.md`, `reports/review-whole-findings.md`, range `5306a5fd..a1f46f4c` | `reports/review-fix-report.md` | dispatched |
| 2026-12-12 13:19 | review of the fix returned | orchestrator | — | `reports/review-fix-report.md` | `PASS a1f46f4c`; no new finding; unread material: none; dispatch the return step |
| 2026-12-12 13:19 | return step | `the-way-author`, resumed, `claude-sonnet-5-5` | `reports/author-return-handoff.md`, `task-cycle/skill/return_step.md`, `foundation_step.md` | `reports/author-return-report.md` | dispatched |
| 2026-12-12 13:21 | return step returned | orchestrator | mechanical: worktree clean, one commit `3aba9a88`, 4 files (descriptions and test names) | `reports/author-return-report.md` | `done`; dispatch the review of its range |
| 2026-12-12 13:22 | review of the return step | `the-way-stage`, asked for `opus` | `reports/review-return-handoff.md`, range `a1f46f4c..3aba9a88` | `reports/review-return-report.md` | dispatched |
| 2026-12-12 13:24 | review of the return step returned | orchestrator; reviewer worked on `claude-opus-5-5` | — | `reports/review-return-report.md` | `PASS 3aba9a88`; 1 Minor (not fixed, into the request's list); target branch unchanged, no merge and no renumbering |
| 2026-12-12 13:25 | stages and measures | orchestrator | session f2088476 | `stages.md`, `mechanism_measures.md` | author and its resumptions on `claude-sonnet-5-5`, reviews on `claude-opus-5-5`, as asked; no warnings |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| C1 | How is an empty gate file told apart, so that a cycle that changed the gate tool keeps its own reason (author)? | by the size git gives, returned as empty text with a reason, so the copy still holds the file | `Context` A1 of the task; a test holds it | returning no text (the changed-tool reason is lost); deciding by the decoded text (a byte order mark alone would count as empty) | local to two functions | `record_reading.py` |
| C2 | Does a repository with cycles on both sides of a fix and no value of a mechanism measure get pairs of rows (author)? | no: the rule that was there for the whole group, a comparison needs a value on either side, applies to each repository | the code at the base; a test holds it | rows of `0` and `unknown` for that repository | rows absent or present in one table | `series_summary.py`, request item |
| C3 | Does the image of the mechanism measures show a repository with cycles in the series and no value (author)? | yes, as the image of the cost does | `To do` 6: as at the cost | only repositories with a value | a few `unknown` rows | `series_summary.py` |
| C4 | How does the binding sentence of WAY-339 stay within 600 words (author, then the fix)? | shorter wording of the same sentence; the entry is now at 600 of 600 words | `foundation_check.py` refused 608 words | trimming another sentence of the entry; rebuilding the entry | the next addition rebuilds the entry | `decisions.md`, request item |
| C5 | Where does the sentence of the fix about a workaround stand (author)? | a bullet of *Read* of `fix.md`, named in the file's opening line and in the list of `change/SKILL.md` | `To do` 5 | a section of its own | wording | `fix.md` |
| C6 | Which form do names of unknown values of the mechanism rows take (author)? | they carry `repository <key>`, as those of the cost do | `To do` 6 | one name for both repositories, which would mix their reasons | wording | `series_summary.py`, `version_analysis.py` |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | `task.md` | refinement, 2026-12-12 | accepted |
| code, tests, skill and decisions | `1982c00a` | author | `PASS` with 3 Minor |
| task-cycle instructions | `5306a5fd` | author | `PASS`, same review |
| fix of the Minor findings | `a1f46f4c` | author | `PASS` |
| return step: descriptions and test names | `3aba9a88` | author | `PASS` with 1 Minor |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| base: list of tests failing before the change, taken from the final gate of the merged cycle `ai-review-09-12-fixes` — base `c81d2fa3` is a merge commit whose tree equals the tree of its second parent (`eeb6fb01…` both), so the gate was not run on it; that cycle's copy `docs/task-cycles/ai-review-09-12-fixes/cycle.md` (last added in `ce8045bf`) says its final gate ran in CI, so the list is read from *Checks* of request #168 | orchestrator, `gh pr view 168` | CI run on head `d85def3c`: `tests` (Linux) success, `tests-windows` success; the list is empty | none failing on the base |
| focused runs of the change: `gate/run_tests.py process-audit` (386 tests, on the tree of `1982c00a`), `gate/run_tests.py task-cycle` (642 tests, 2 skipped, POSIX only), `elements/common` (317), `agent-instructions` (53), `elements/part-map` (40) | author, `1982c00a`/`5306a5fd`, Windows | exit 0 each | the whole gate not run by the author |
| `python -B elements/common/foundation_check.py` | orchestrator, `3aba9a88` | exit 0; 0 errors, no `listed:` line | none |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator | exit 0; tag foundation-review/2026-11-15, merges 42, threshold 60, `reminder: no` | none |
| `task-cycle/cycle_stages.py` and `task-cycle/cycle_measures.py` with `--output`, session f2088476 | orchestrator | exit 0 and exit 0; no `Error:` line | none |
| `python -B process-audit/audit_count.py` on the real history of both repositories, with a copy of the locations file that sends the results into the ignored working directory; once with the code of `c81d2fa3` and once with `3aba9a88` | orchestrator | base: exit 1, one `Error:` line (the empty gate times file of loop2 `katalog-przedmiotow`), 3 records with *Slices returned too large* not read; head: exit 0, no `Error:` line, those 3 records read, the mechanism tables with rows for each repository | the walk of the author not performed; the readability of the longer tables not judged |
| final gate | CI | the final gate is the CI run on the request's last head (`.github/workflows/tests.yml` runs on `pull_request`); the cycle has no local time of it; its result stands in *Checks* of the request's description and not in this copy | — |

## Return step

- Foundation compared with code: WAY-339, WAY-416, WAY-405, WAY-417, WAY-406, WAY-114, WAY-404, WAY-344, WAY-337, WAY-350, the invariants `audit-series-script-paths` and `audit-count-refuses-record-links`, and the part map of `process-audit`, `task-cycle` and `decisions`: no entry no longer matched; descriptions and three test names of the audit still gave a measure one row or pair, corrected in `3aba9a88`
- Decisions written or changed: none in this step (WAY-339 and WAY-416 earlier in the change)
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: row 1 WAY-416; row 2 `task-cycle/record_template.md`; row 3 `task-cycle/change/fix.md`; row 4 WAY-339; row 5 `task-cycle/skill/foundation_step.md`

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/169, draft
- Description: `request.md` beside this record, written by `task-cycle/skill/request_template.md`; `request_check.py` exit 0 and `private_paths_check.py` exit 0, two runs each
- Writes to the task's line in the backlog: none
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened: none
- Process remarks on the-way:
  - author, .runs/task-cycles/audit-12-12-fixes/reports/author-report.md: A way to the running product settled for the-way itself: looked for in `foundations/decisions.md`,
    `guidelines/`, `AGENTS.md` and `agent-instructions/README.md`, none found.
