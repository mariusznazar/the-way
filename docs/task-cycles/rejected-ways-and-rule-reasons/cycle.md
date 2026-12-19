# Cycle record — the way: rejected ways when part of a decision changes, and reasons of screen rules that nobody wrote down

- Task source: the task's note in the author's backlog, `Status: ready for cycle`, frozen as `.runs/task-cycles/rejected-ways-and-rule-reasons/task.md` (source state on 2026-12-19, `updated: 2026-12-19`)
- Task relation: independent
- Product repository: the-way (github.com/mariusznazar/the-way)
- Process pin: this checkout is the-way itself (no pin)
- Target branch and base: `foundations`, `0a0ec260aa37f28f1bb379df6ab8ecebaf06c116`
- Task branch: `task/rejected-ways-and-rule-reasons`
- Status: request open

## Two questions at start

- Trust boundary: no — the change edits two templates of the guidelines, one template of decisions and two decisions of the log; no file takes in data from the network, keys, the deployment or outside files
- Irreversible operation: no

The cycle prepares an irreversible operation and never performs it; preparing the code for it does
not authorize running it.

## Spec and execution route

- Open design choice at start: none — every part of the task has its brzmienie settled by To do 1–5 and by the answers to questions 1–4 (rows 1–5 of *Settlements to record*); the sketches of wording in *Context* are material, the final wording is the author's
- Reserved choice: none
- Execution route and reason: one author without a plan — five edits in three templates and two decisions of one log, all on one theme; one agent holds them
- Author: the-way-author, class `same` as the orchestrator's (not `cheaper`): the change is binding wording of two decisions and three templates that must agree with each other word for word in meaning, and a weaker model risks a rule that contradicts WAY-168 or WAY-29
- Strongest class: probe 1 in session `41c83c08-06ef-49c7-9501-0f5ed20745b7`: asked for `opus` (the human's named model), worked on `claude-opus-5-5`; model fixed: `claude-opus-5-5`
- Plan: none on the one-author route
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: native completion notification of Claude Code
- Whole-change review: `review-change` by a fresh the-way-stage on claude-opus-5-5; range `0a0ec260..4e88c184`; `FAIL 4e88c184` (`reports/review-whole-report.md`); files of the first commit: `elements/decisions/template.md` +13/-5, `foundations/decisions.md`, `product-guidelines/styleguide/template.md`, `product-guidelines/template.md` (81 insertions, 21 deletions in all); coverage of every To do item and row 1-5 judged by the reviewer; source fidelity checked; 5 blocking (I1-I5) and 3 Minor within the task
- Review rounds:
  - findings `reports/fix-1-findings.md`, contradiction yes: whole-change review `FAIL 4e88c184` (`reports/review-whole-report.md`): I1 WAY-134 "only" vs WAY-07, I2 WAY-07 violating example, I3 row 1 moved out of binding sentences (WAY-05), I4 styleguide template drops row 5 case (contradictions yes), I5 no place in request template for reason questions (contradiction no); Minor M1-M3 fixed with them; fix `150e9592` (author-fix-report.md; WAY-428 new, request_template item 6 sentence), review of the fix `PASS 150e9592` (`reports/review-fix-report.md`), 3 new Minor (N1 WAY-428 placement, N2 long lines, N3 file not named) go to the request's list
  - findings `reports/correction-1-remarks.md`, contradiction no: correction for the human's remarks (move WAY-428 to the end of "Decision entries and the decision log", wrap its lines and the pointer line); author's correction `0e60b637` (`reports/author-correction-report.md`), review of the correction `PASS 0e60b637` (`reports/review-correction-report.md`), 1 new Minor (the pointer line in WAY-134 left at 170 characters)
- Weakest-point checks: author, the 600-word limit of WAY-134 and the wording carrying rows 1-5, by `foundation_check.py` (exit 0) and a re-read against the rows (`reports/author-report.md`)

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 17:36 | probe | the-way-stage, claude-opus-5-5 | model probe 1, answer `ready` | none | fixes the strongest class: claude-opus-5-5 |
| 17:45 | author | the-way-author, asked for sonnet, worked on claude-sonnet-5-5 (class `same`) | `reports/author-handoff.md`, `make-change` whole change as the one author, frozen task | `reports/author-report.md` | dispatched in background; next: mechanical read of the report, whole-change review on claude-opus-5-5 |
| 18:05 | review of the whole change | the-way-stage, asked for opus, worked on claude-opus-5-5 | `reports/review-whole-handoff.md` | `reports/review-whole-report.md` | FAIL: 5 blocking, 3 Minor; next: one fix by the author |
| 18:10 | fix 1 | the-way-author resumed, class same | `reports/fix-1-handoff.md`, `reports/fix-1-findings.md` | `reports/author-fix-report.md` | done: fix `150e9592` |
| 18:30 | review of the fix | the-way-stage resumed, opus | `reports/review-fix-handoff.md` | `reports/review-fix-report.md` | PASS 150e9592 |
| 18:35 | return step | the-way-author resumed, asked for sonnet, worked on claude-sonnet-5-5 | `reports/author-return-handoff.md` | `reports/author-return-report.md` | done, no change, no commit, so no review of the return step |
| 19:10 | correction 1 | the-way-author resumed | `reports/correction-1-handoff.md`, remarks `reports/correction-1-remarks.md` | `reports/author-correction-report.md` | done: `0e60b637`; move WAY-428 to the end of its section, wrap lines |
| 19:20 | review of the correction | the-way-stage resumed, opus | `reports/review-correction-handoff.md` | `reports/review-correction-report.md` | PASS 0e60b637; 1 Minor |
| 19:30 | return step after correction 1 | the-way-author resumed | `reports/author-return-2-handoff.md` | `reports/author-return-2-report.md` | done, no change, no commit |
| start | step 4 | orchestrator | `remove_merged_worktrees.py --apply --target foundations`, exit 0 | removed `resume-reads-conversation-ranges`; directories kept for a human decision: none | worktree and branch made from `origin/foundations` `0a0ec260` |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| Q1 | Where does the whole-field `unknown` clause of row 1 stand, WAY-134 having no room (author fix, I1/I3) | new decision WAY-428 marked `the cycle's`, WAY-134 keeps a pointer | WAY-05; `reports/author-fix-report.md`; WAY-134 stood at 598 of 600 words | trimming other sentences of WAY-134 | one more entry the human sees; undo by withdrawing it | fix 1 |
| Q2 | Where do the questions about reasons stand in the request (author fix, I5) | one sentence in item 6 of `request_template.md`, accepted by merging, blocks nothing | task To do 3 and answer 3; `reports/author-fix-report.md` | item 2 of *Needed from you*, which blocks the request | a question the human may leave would block every request; undo by editing the sentence | fix 1 |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| code and foundation commit | `4e88c184` | the-way-author | FAIL (`reports/review-whole-report.md`) |
| fix commit | `150e9592` | the-way-author | PASS (`reports/review-fix-report.md`) |
| frozen task | `.runs/task-cycles/rejected-ways-and-rule-reasons/task.md` | orchestrator | n/a |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| final gate | CI on the request's last head | CI | the cycle has no local time of it; its result stands in *Checks* of the request's description and not in the copy | none |
| CI run https://github.com/mariusznazar/the-way/actions/runs/50520887461 on head `f061d701` (before correction 1) | CI | green: `tests` success 1 min 45 s, `tests-windows` success 12 min 59 s | none |
| base: list of failing tests taken from the final gate of the merged cycle `resume-reads-conversation-ranges` — base `0a0ec260` is a merge commit whose tree equals the tree of its second parent (`0e3ca35b` both), so the gate was not run on it; the last copy `docs/task-cycles/resume-reads-conversation-ranges/cycle.md` (added in `8c44cd1f`) says the first CI run was red on `test_no_skill_file_holds_a_dead_pointer` and fixed in `8b242bb6`; the merged request's *Checks* says the CI run on the last head `aabc938f` is green (`tests` and `tests-windows` success) | orchestrator, `git show` and `gh pr view 176` | the list is empty | none |

## Return step

- Foundation compared with code: WAY-134, WAY-07, WAY-168, WAY-428, WAY-29, WAY-422, WAY-114 against the three templates, the request template and the foundation step; search by the words the change adds; nothing no longer matched (`reports/author-return-report.md`)
- Decisions written or changed: WAY-134, WAY-07, WAY-168 (changed), WAY-428 (written), all in the foundation step and the fix; none in the return step
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: row 1 as WAY-428 (with a pointer in WAY-134); row 2 as WAY-07; rows 3-5 as WAY-168

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/177, draft
- Description: `request.md` beside this record; form check `python -B task-cycle/request_check.py` exit 0 and private-paths check exit 0 (1 run each); written and checked after this commit
- Writes to the task's line in the backlog: none
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened:
  - correction 1, remarks `reports/correction-1-remarks.md`: item 8 · defect
- Process remarks on the-way:
  - review of the whole change, .runs/task-cycles/rejected-ways-and-rule-reasons/reports/review-whole-report.md: I found no item of `task-cycle/skill/request_template.md` that holds a question about the reason of a guidelines rule (I5).
  - review of the whole change, .runs/task-cycles/rejected-ways-and-rule-reasons/reports/review-whole-report.md: Unclear: whether "a sentence of its own" in WAY-134 and the template covers a sentence the cycle moves from another entry (M1).
  - author, .runs/task-cycles/rejected-ways-and-rule-reasons/reports/author-report.md: none. (The handoff's line numbers matched the files.)
  - return step, .runs/task-cycles/rejected-ways-and-rule-reasons/reports/author-return-report.md: Working copies: none made.
