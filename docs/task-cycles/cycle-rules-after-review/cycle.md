# Cycle record — the way: cztery zmiany reguł po przeglądzie fundamentu

- Task source: the task's document in the author's backlog, status ready for cycle, updated 2026-12-22
- Task relation: independent
- Product repository: mariusznazar/the-way
- Process pin: `829b05d3f1cfefe7d5989f0adc33475828d86b9a` (the-way itself)
- Target branch and base: foundations, 829b05d3f1cfefe7d5989f0adc33475828d86b9a
- Task branch: task/cycle-rules-after-review
- Status: running

## Two questions at start

- Trust boundary: no
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — the nine rows of Settlements to record and the answered questions settle each entry (WAY-406, WAY-155, WAY-154, WAY-34 and one new decision for the-way alone); To do names the places.
- Reserved choice: none
- Execution route and reason: one author without a plan — prose edits of rules already settled, within one agent's reach.
- Author: the-way-author, class `same`, claude-sonnet-5-6 (asked for sonnet) — a change across many parts (WAY-229); resumed for the fix and for the return step
- Strongest class: session 1fda7ae1-9dff-409b-85c6-5eebe8ac2c3e, probe 1: asked for opus (named by the human), worked on claude-opus-5-6; fixed: opus
- Plan: none on the one-author route
- Discarded attempt: `none`
- Slices returned too large: `none`
- Agent waiting: native completion notification
- Whole-change review: the-way-stage on claude-opus-5-6, not the author, review-change; 829b05d3..e964a999; `FAIL e964a999480b738caf9dd2e5be443209fa683626`; reports/review-whole.md; 15 files, +174 lines in all; every item of To do and rows 1-9 covered, To do 3 met except the blocking finding
- Review rounds:
  - findings `reports/review-whole-findings.md`, contradiction yes: review of the whole change, 829b05d3..e964a999, reports/review-whole.md; blocking: contradictions between sources kept from the human; two Minor within the task fixed with it; fix e964a999..4d3b1c69, review of the fix reports/review-fix.md PASS, nothing remained
- Weakest-point checks: author — acceptance criteria 1 and 2 (no instruction still exempts a correction for the human's remarks from the walk or orders the answering agent in a one-task round); a search of all tracked files by phrases showed no such sentence; reports/author-report.md

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-23 | start: merged directories | orchestrator | `python -B task-cycle/remove_merged_worktrees.py --apply --target foundations`, exit 0 | removed the directory of price-list-5-6 | none of a cycle stays |
| 2026-12-23 | change | the-way-author, claude-sonnet-5-6 | reports/author-handoff.md, make-change | reports/author-report.md | done; commits 64b60807, e964a999; focused tests 538 passed, 5 skipped |
| 2026-12-23 | model probe 1 | the-way-stage, claude-opus-5-6 | asked only to answer ready | ready | opus fixed |
| 2026-12-23 | review of the whole change | the-way-stage, claude-opus-5-6 | reports/review-whole-handoff.md, review-change, 829b05d3..e964a999 | reports/review-whole.md | FAIL e964a999: 1 blocking, 2 Minor within the task; fix |
| 2026-12-23 | fix | the-way-author resumed, claude-sonnet-5-6 | reports/fix-handoff.md, reports/review-whole-findings.md | reports/author-fix-report.md | done; 4d3b1c69; all three findings fixed |
| 2026-12-23 | review of the fix | the-way-stage resumed, claude-opus-5-6 | reports/review-fix-handoff.md, reports/review-whole-findings.md, e964a999..4d3b1c69 | reports/review-fix.md | PASS 4d3b1c69 |
| 2026-12-23 | return step | the-way-author resumed, claude-sonnet-5-6 | reports/return-handoff.md | reports/return-report.md | done; nothing to correct, no commit, so no review of a return step |
| 2026-12-23 | reconciliation with the target branch | orchestrator | `git fetch origin`; origin/foundations still at 829b05d3 | none | nothing to merge, no decision to renumber |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| Q2 | The author read only the start of the index of 206 selected decisions (reports/author-report.md, Unread material) | carried into the handoff of the reviewer of the whole change, which selects its own foundation | author-report.md | resume the author to read 219 KB of index | a collision with a decision stays unnoticed | review-whole |
| Q1 | Did the merged tasks change what the task document rests on? (task, Context) | WAY-34, 154, 155, 406 unchanged since 6f52d5af; review/SKILL.md and request_template.md changed; Verification takes the form of #183 | git diff 6f52d5af HEAD | none | the author would edit a stale text | author |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | task.md | orchestrator | |
| code and foundation | 64b60807, e964a999 | the-way-author | in review |
| author report | reports/author-report.md | the-way-author | |
| fix | 4d3b1c69, reports/author-fix-report.md | the-way-author | PASS, reports/review-fix.md |
| review of the whole change | reports/review-whole.md, reports/review-fix.md | the-way-stage | |
| return step | reports/return-report.md | the-way-author | no commit |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| `python -B elements/common/foundation_check.py` | author, e964a999, Windows | 0, no errors | none |
| `python -B instruction-files/check_instructions.py` | author, 64b60807 | 0, no errors | none |
| `python -B -m pytest -q -p no:cacheprovider elements/common instruction-files task-cycle/test_request_check.py agent-instructions/test_skill_entry_points.py task-cycle/test_tracked_files_private_paths.py` | author, 64b60807 | 0, 538 passed, 5 skipped | none |
| final gate | CI on the request's last head | the final gate is the CI run; the cycle has no local time of it; its result stands in *Checks* of the request's description | |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator | 0; tag foundation-review/2026-11-15, merges 58, threshold 60, reminder: no | none |
| `python -B elements/common/foundation_check.py` | orchestrator, 4d3b1c69 | 0; no invariant listed for a corrected sentence | none |

## Return step

- Foundation compared with code: WAY-34, 154, 155, 406, 437 against the instruction files; WAY-113, 164, 407, 408, 426, 427, 430; the search by the change's words; the part map (no file added, moved or removed): nothing to correct
- Decisions written or changed: WAY-34, WAY-154, WAY-155, WAY-406, WAY-437 (new)
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: 1, 6, 7 WAY-406; 2 WAY-437; 3, 4, 8, 9 WAY-155; 5 WAY-34

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/185, draft until CI ends
- Description: request.md beside this record; `python -B task-cycle/request_check.py` exit 0, 1 run
- Writes to the task's line in the backlog: none
- Working copies left: `none`
- Directories of earlier tasks kept: `none`
- Corrections after the request opened: `none`
- Process remarks on the-way: `none`
