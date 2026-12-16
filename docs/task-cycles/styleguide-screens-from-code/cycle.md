# Cycle record — the way: przewodnik stylu trzyma reguły ogólne, a ekran już zbudowany wskazuje swój kod jako wzorzec

- Task source: the task's note in the author's backlog, ready for cycle, approved 2026-12-13
- Task relation: independent
- Product repository: mariusznazar/the-way
- Process pin: `1bc75435` (the-way itself)
- Target branch and base: `foundations`, `1bc75435`
- Task branch: task/styleguide-screens-from-code
- Status: request open

## Two questions at start

- Trust boundary: no
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — the three rows of *Settlements to record* and the *Questions to settle* settle what each text says and where it goes; which entry carries the exception to WAY-134 within the word limits is a choice of how, which the task's *Decisions in play* bounds
- Reserved choice: none
- Execution route and reason: one author without a plan; texts of one skill, two templates and a few decisions of three parts, which one agent holds
- Author: the-way-author, class `same`, worked on claude-sonnet-5-5; reason for the class: a change across three parts that rewrites binding sentences under word limits; resumed for two report repairs, the fix and the return step
- Strongest class: opus asked, claude-opus-5-5 worked on (probe 1); fixed: opus
- Plan: none
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: background agent, native completion notification
- Whole-change review: the-way-stage on claude-opus-5-5; `1bc75435..ca72e7ad`, first line `FAIL ca72e7ad`, `reports/review-whole-report.md`; 5 files, +153 -11; To do 1-4 and rows 1-3 compared with their sources
- Review rounds:
  - findings `reports/review-whole-findings.md`, contradiction yes: review of the whole change, `1bc75435..ca72e7ad`, `reports/review-whole-report.md`; two Important findings (the skill's restatement of the split of a full decision, the screen rule not reaching a product's agents) and five Minor; fix `ca72e7ad..2efea09d` by the author; review of the fix `reports/review-fix-report.md`, PASS, M4 withdrawn, no new finding
  - findings `reports/correction-1-remarks.md`, contradiction no: correction 1 for the human's remarks, `27d8c7f5..1d845781` by the author; review `reports/review-correction-report.md`, PASS, one Minor finding left unfixed
  - review `reports/review-return-report.md`, PASS: the return step, `2efea09d..71980912`; two Minor findings left unfixed
- Weakest-point checks: author: binding sentences within the limits of a decision, word count of each paragraph, within limits, `reports/author-report.md`

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-16 19:29 | start | orchestrator | task read; worktree and branch created; `remove_merged_worktrees.py --apply --target foundations` exit 0, removed the directory of `audit-12-12-fixes` | — | dispatch the author |
| 2026-12-16 19:29 | author | the-way-author, claude-sonnet-5-5 | `reports/author-handoff.md`, `task-cycle/change/SKILL.md` | `reports/author-report.md` | done with concerns, `ca72e7ad`; returned once for a missing exit code, repaired |
| 2026-12-16 19:34 | model probe 1 | the-way-stage, claude-opus-5-5 | answer `ready` | none | opus fixed as the strongest class |
| 2026-12-16 19:35 | review of the whole change | the-way-stage, claude-opus-5-5 | `reports/review-whole-handoff.md`, `task-cycle/review/SKILL.md` | `reports/review-whole-report.md` | FAIL: 2 Important, 5 Minor |
| 2026-12-16 19:45 | fix | the-way-author, claude-sonnet-5-5 | `reports/author-fix-handoff.md`, `reports/review-whole-findings.md` | `reports/author-fix-report.md` | done, `2efea09d`; returned once for a missing exit code, repaired |
| 2026-12-16 19:49 | review of the fix | the-way-stage, claude-opus-5-5, the same reviewer resumed | `reports/review-fix-handoff.md`, `reports/review-whole-findings.md` | `reports/review-fix-report.md` | PASS |
| 2026-12-16 19:51 | return step | the-way-author, claude-sonnet-5-5 | `reports/author-return-handoff.md`, `task-cycle/skill/return_step.md` | `reports/author-return-report.md` | done, `71980912` |
| 2026-12-16 19:52 | review of the return step | the-way-stage, claude-opus-5-5 | `reports/review-return-handoff.md` | `reports/review-return-report.md` | PASS, 2 Minor |
| 2026-12-16 19:55 | reconciliation | orchestrator | `git fetch`; `origin/foundations` still at `1bc75435`, nothing to merge or renumber | none | write the request |
| 2026-12-16 20:11 | correction 1 | the-way-author, claude-sonnet-5-5, the same author resumed | `reports/author-correction-handoff.md`, `reports/correction-1-remarks.md` | `reports/author-correction-report.md` | done, `1d845781`; `origin/foundations` unchanged, nothing merged |
| 2026-12-16 20:14 | review of correction 1 | the-way-stage, claude-opus-5-5 | `reports/review-correction-handoff.md` | `reports/review-correction-report.md` | PASS, 1 Minor |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| Q1 | Class of the one author | `same` as the orchestrator | three parts, binding sentences under limits | `cheaper` | rework after review | the author |
| Q2 | Author: form of a screen's section before it is built | the form of a rule with its fields | `reports/author-report.md`, Choices | leaving its place unsaid | a few field lines on each unbuilt screen | the styleguide template |
| Q3 | Author: wording of the starting rules | "does not yet hold whole" | task answer on when a screen is built | "does not hold" | a screen built in parts loses its description | the starting rules |
| Q4 | Author: where the exception to WAY-134 stands | a paragraph of WAY-05 that narrows it | task, *Decisions in play* | a new decision | a reader of WAY-134 alone does not see it | WAY-05 |
| Q5 | Author: where settlement row 2 stands | a second paragraph of WAY-19 | row 2 names a sentence of WAY-19; its first paragraph holds three sentences | a sentence of the first paragraph | none | WAY-19 |
| Q6 | Author: *Based on* of WAY-422 | `none` | review of the fix withdrew its finding M4 | citing the research pages as facts | a later change of a finding points nowhere | WAY-422 |
| Q7 | Author: a sentence in the decisions skill | none added | every writer reads the template whole | a sentence in the skill | a writer misses the rule | the template |
| Q8 | Is the reading of the whole-change review incomplete (decisions named and not read whole) | no gap | WAY-134 and WAY-114 read whole by the review of the return step; the rest known by their binding sentences from the index, which WAY-150 counts as no gap | an item for the human | a collision in an unread rationale goes unseen | the request |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | `task.md` | human | approved at readiness |
| correction 1 | `1d845781` | the-way-author | PASS |
| change | `ca72e7ad` | the-way-author | FAIL, fixed |
| fix | `2efea09d` | the-way-author | PASS |
| return step | `71980912` | the-way-author | PASS |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| base: list of tests failing before the change, taken from the final gate of the merged cycle `audit-12-12-fixes` — base `1bc75435` is a merge commit whose tree equals the tree of its second parent (`75d35910…` both), so the gate was not run on it; that cycle's copy `docs/task-cycles/audit-12-12-fixes/cycle.md` (added in `705250e1`) says its final gate ran in CI, so the list is read from *Checks* of request #169 | orchestrator, `gh pr view 169` | CI run on head `eca272a3`: `tests` success, `tests-windows` success; the list is empty | none failing on the base |
| focused runs: `gate/run_tests.py product-guidelines` (14), styleguide installation test (2), `task-cycle` (642, 2 skipped, POSIX only) | author, `2efea09d` | exit 0 each | the whole gate not run by any agent |
| `python -B elements/common/foundation_check.py` | orchestrator, `71980912` | exit 0, 0 errors, no `listed:` line | none |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator | exit 0; tag foundation-review/2026-11-15, merges 43, threshold 60, `reminder: no` | none |
| `task-cycle/cycle_stages.py` and `task-cycle/cycle_measures.py` with `--output`, session e02b128f | orchestrator | exit 0 and exit 0 | none |
| the four checks on the copy: private paths, image files, remarks, form of the rounds | orchestrator, copy of commit `795083a0` | exit 0 each, one run each | none |
| final gate | CI | the final gate is the CI run on the request's last head; the cycle has no local time of it; its result stands in *Checks* of the request's description and not in this copy | none |
| [CI run on head `27d8c7f5`](https://github.com/mariusznazar/the-way/actions/runs/49878227975) | CI, Linux and Windows | success: `tests` 1 min 26 s, `tests-windows` 11 min 52 s | none |
| `gate/run_tests.py elements/common` (317), `foundation_check.py`, `git diff --check` | author and reviewer of correction 1, `1d845781` | exit 0 each | the whole gate not run by any agent |

## Return step

- Foundation compared with code: WAY-05, WAY-19, WAY-422 with the changed files; WAY-134 and WAY-114 with WAY-05; part map entries decisions, product-guidelines, task-cycle. WAY-05 collided with WAY-114 with no precedence: recorded in WAY-05 (`narrows WAY-114`); one reason added to the decisions template
- Decisions written or changed: WAY-422 (new), WAY-19, WAY-05
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: 1 WAY-422; 2 WAY-19; 3 WAY-05

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/170, ready
- Description: `request.md` beside this record; form check `task-cycle/request_check.py` exit 0, 1 run; private paths check exit 0, 1 run
- Writes to the task's line in the backlog: the request link
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened:
  - correction 1, remarks `reports/correction-1-remarks.md`: remark · defect
- Process remarks on the-way: none
