# Cycle record — the way: sprawdzenie gotowości definicji projektu liczy limity długości wpisów decyzji, te same co test fundamentu

- Task source: `the task's note in the author's backlog`, `Status: ready for cycle`, notes vault at commit `63f62cac`; frozen copy `task.md` beside this record
- Task relation: independent
- Product repository: the-way (https://github.com/mariusznazar/the-way)
- Process pin: this repository is the-way itself (no pin)
- Target branch and base: `foundations`, `389d57f1`
- Task branch: `task/readiness-check-length-limits`
- Status: request open

## Two questions at start

- Trust boundary: yes — the part map names `project-level/readiness_check.py` (it reads a definition file from outside) as a trust boundary of the part project-level; the change reworks how it reads the projected decisions of the definition. Every code review is told so and checks crafted input (a definition with odd headings, empty or huge paragraphs, no `### Decisions` subsection).
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — the task's To do settles each entry (item 1 the check and its two modes, item 2 one shared code for the counting and the limits, items 3–5 the places that say what the script checks); question 1 is answered by the human (c); where the shared code lives is no open choice: the part map lets `project-level` depend on `elements-common` and the limits and `binding` already live there, so the counting moves within it
- Reserved choice: none
- Execution route and reason: one author without a plan — the change is one script change, one move of existing code between two modules of one part, one decision sentence and a handful of documentation lines; one agent holds it. Class `same` (touches two parts and several documents, with a decision and invariant rewording)
- Author: the-way-author, class `same`; asked for Sonnet 5.5, worked on claude-sonnet-5-5; no resumption yet
- Strongest class: probe 1 asked for opus, worked on claude-opus-5-5 (session edb5245f); fixed: claude-opus-5-5
- Plan: none on the one-author route
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: native completion notification of the harness
- Whole-change review: reviewer other than the author (`review-change`, the-way-stage, asked for opus, worked on claude-opus-5-5); range `389d57f1..75ecc5c8`, `reports/review-whole-report.md`, first line `FAIL 75ecc5c8`; blocking I1, I2, I3 (I2 and I3 with contradiction); 7 Minor. After the fix, range `75ecc5c8..fd0fc7cc` reviewed by the same reviewer resumed, `reports/review-fix-report.md`, `PASS fd0fc7cc`; every task item, settlement row 1 and answers 1-3 covered; changed files: 15, +557 -57 (`git diff --stat 389d57f1 fd0fc7cc`)
- Review rounds:
  - findings `reports/fix-1-findings.md`, contradiction yes: whole-change review `reports/review-whole-report.md` (range `389d57f1..75ecc5c8`) FAIL — I1 shared whole-entry count and messages copied (no contradiction), I2 WAY-118 lacks rejected ways a/b (contradiction: WAY-134, row 1), I3 odd headings silently not measured (contradiction: WAY-344); Minor 1–6 within the task fixed with them, Minor 7 outside the task's scope goes to the request's list; fixed in `fd0fc7cc` (report `reports/author-fix-report.md`); the review of the fix `reports/review-fix-report.md` PASS: no new Critical or Important; Minor 1 remains in part and two new Minor findings stand in the request's list
  - findings `reports/correction-1-remarks.md`, contradiction no: correction 1 for the human's remarks (item 8 of the request: fix a, b, c and the guideline rows); carried out by the author, resumed, in `147eb9ac` (`reports/author-correction-1-report.md`); reviewed once by the same reviewer, `reports/review-correction-1-report.md`, PASS `147eb9ac`; no blocking finding, 2 Minor
- Weakest-point checks: author, crafted input at the trust boundary (and approved definitions staying green for the plan-state reader), `reports/author-report.md` own-work check: odd headings, missing subsection, huge paragraphs, all passed; the review showed the odd-heading quiet pass, fixed in `fd0fc7cc`

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

None: the one-author route has no slices.

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 15:25 | start | orchestrator (Sonnet 5.5) | `task-cycle/skill/SKILL.md`; `git fetch`, checkout fast-forwarded `f9f03314`→`389d57f1`; `python -B task-cycle/remove_merged_worktrees.py --apply --target foundations` | removed `review-reports-copies-and-comments`; kept 4 non-cycle checkouts; no cycle directory stays for a human decision | exit 0; branch and worktree created from `389d57f1` |
| 15:40 | author (one author, whole change) | the-way-author, asked for Sonnet 5.5 (class `same`) | `reports/author-handoff.md`; `task.md`; method `task-cycle/change/SKILL.md` | `reports/author-report.md` | dispatched in the background; wait for the completion notification |
| 16:00 | author returned | the-way-author, asked for Sonnet 5.5, worked on claude-sonnet-5-5 | - | `reports/author-report.md`; commits `6b9b100c`, `75ecc5c8` | done; tree clean; checks and own-work check present; unread guideline files judged not to apply; next: whole-change review |
| 16:30 | whole-change review | the-way-stage, asked for opus, claude-opus-5-5 | `reports/review-whole-handoff.md` | `reports/review-whole-report.md` | FAIL `75ecc5c8`: 3 Important, 7 Minor; findings file `reports/fix-1-findings.md`; next: fix by the author, resumed |
| 16:50 | fix by the author, resumed | the-way-author, claude-sonnet-5-5 | message with `reports/fix-1-findings.md` | `reports/author-fix-report.md`, commit `fd0fc7cc` | done, none of the findings held wrong |
| 17:00 | review of the fix | the-way-stage, claude-opus-5-5 (reviewer resumed) | `reports/fix-1-findings.md`, `reports/author-fix-report.md` | `reports/review-fix-report.md` | PASS `fd0fc7cc` |
| 17:10 | return step | the-way-author, claude-sonnet-5-5 (resumed) | `task-cycle/skill/return_step.md` | `reports/author-return-report.md` | done, no commit; no review needed |
| 17:15 | fetch, target branch unchanged (`origin/foundations` = `389d57f1`); `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator | - | merges 48, threshold 60 | `reminder: no`; no merge, no renumbering; stages and measures scripts run (exit 0 each) |
| 18:20 | correction 1: author | the-way-author, claude-sonnet-5-5 (resumed) | `reports/correction-1-remarks.md` | `reports/author-correction-1-report.md`, commit `147eb9ac` | done; focused checks exit 0; return step repeated, no foundation entry changed |
| 18:35 | correction 1: review | the-way-stage, claude-opus-5-5 (resumed) | `reports/correction-1-remarks.md`, author's report | `reports/review-correction-1-report.md` | PASS `147eb9ac`, 2 Minor |
| 16:01 | model probe 1 | the-way-stage, opus -> claude-opus-5-5 | answer `ready` | - | strongest class fixed |

| 18:00 | correction 1 starts | orchestrator | remarks of the human's comment (comment 7845118761 on the request), `reports/correction-1-remarks.md`; fetch: target branch unchanged, no merge, no renumbering | - | author resumed with the remarks |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | `task.md` beside this record | orchestrator | n/a |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| base: list of tests failing before the change, taken from the final gate of the merged cycle `review-reports-copies-and-comments` — base `389d57f1` is a merge commit whose tree equals the tree of its second parent (`8b57d926` both), so the gate was not run on it; that cycle's copy `docs/task-cycles/review-reports-copies-and-comments/cycle.md` (added in `33b8c396`) says its final gate ran in CI on head `653be6bb` | orchestrator, `git show` of the copy | `tests` and `tests-windows` success; the list is empty | none |
| final gate | CI | the final gate is the CI run on the request's last head; the cycle has no local time of it; its result stands in *Checks* of the request's description and not in this copy | none |
| `python -B elements/common/foundation_check.py` | orchestrator, `fd0fc7cc` | exit 0, 0 errors | none |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator | exit 0; merges 48, threshold 60, `reminder: no` | none |
| focused runs of test directories | author and reviewers, head `fd0fc7cc` | `project-level` (330 tests), `elements/common` (328), `elements/part-map` (40), `agent-instructions`: exit 0 each, as `reports/` give | the whole gate not run by any agent |
| [CI run on head `919afbed`](https://github.com/mariusznazar/the-way/actions/runs/50325490674) | CI, Linux and Windows | success: `tests` 1 min 33 s, `tests-windows` 10 min 2 s | none |
| the four checks on the copy (`3f6098cc`): private paths, image files, remarks, form of the rounds | orchestrator | exit 0 each, one run each after one cleaning; remarks and form checks on the original exit 0 | none |
| focused runs of test directories, correction 1 | author and reviewer, head `147eb9ac` | `project-level` (331 tests), `elements/common` (329), `product-guidelines` (14), `agent-instructions`: exit 0 each, as `reports/` give; `python -B elements/common/foundation_check.py` 0 errors | the whole gate not run by any agent |

## Return step

- Foundation compared with code: WAY-118 (new paragraph, *Rationale*, *Rejected*), `project-readiness-check`, part-map entries of project-level and elements-common compared with the final code at `fd0fc7cc` and a search by `measures`, `quoted_spans`, `listed_lines`, `listed:`, `read_decisions` and the limit constants (`reports/author-return-report.md`); nothing no longer matched; none changed
- Decisions written or changed: WAY-118 (row 1, in the foundation step); the repeat of the return step after correction 1 changed no entry (`reports/author-correction-1-report.md`)
- Invariants written or changed: `project-readiness-check` (sentence reworded; set by the task's item on what the script rejects)
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: row 1 in WAY-118

The return step made no commit, so no review of it ran.

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/175, ready
- Description: `request.md` beside this record, written and checked after this commit; form check and private paths check exit 0 (1 run each)
- Writes to the task's line in the backlog: none
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened:
  - correction 1, remarks `reports/correction-1-remarks.md`: `item 8` · `not-required`, `item 8` · `defect`
- Process remarks on the-way:
  - Correction 1 of the author, `.runs/task-cycles/readiness-check-length-limits/reports/author-correction-1-report.md`: none. (Unclear, resolved by reading: whether a test or check holds the statuses of "Files of this kind": no test of the table exists beyond the foundation check's references; none was changed.)
  - One author, `.runs/task-cycles/readiness-check-length-limits/reports/author-report.md`: none. (Unclear: the handoff says `project-level/plan_check.py` is not to be touched; it is not, but `plan_state.py` calls `readiness_check.check` and was kept green by the design above.)
  - Review of the whole change, `.runs/task-cycles/readiness-check-length-limits/reports/review-whole-report.md`: Whether WAY-134's rule on rejected options reaches a row written as a new sentence of an existing decision, not as a new decision: its words are "a decision written from a row"; I read a sentence written from a row into a decision as such (I2), since the row's own column names the loss of the ways not chosen as what the row prevents.
  - Review of the whole change, `.runs/task-cycles/readiness-check-length-limits/reports/review-whole-report.md`: Whether a decision heading under `### Decisions` is a "field" in WAY-344's sense: the decision's examples speak of section headings, row labels, columns and keys; I read the decision heading and the subsection heading as section headings the script looks for data by (I3).
