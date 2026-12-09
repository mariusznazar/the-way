# Cycle record — the way: poprawki z przeglądu warstwy AI 9.12 — szukanie innych miejsc po słowach, które niosą zasadę, gdy zmiana dotyczy zasady, a nie liczby czy nazwy

- Task source: the task's note in the author's backlog, accepted 2026-12-09 (frozen copy `task.md` beside this record)
- Task relation: independent
- Product repository: the-way (github.com/mariusznazar/the-way)
- Process pin: not applicable — the-way itself, no pinned `.the-way`
- Target branch and base: foundations, `1c4e3df4f2b9d2e30ab8a93d5345ad27b0ef5178`
- Task branch: task/ai-review-09-12-fixes
- Status: request open

## Two questions at start

- Trust boundary: no — the change edits two skill files (`task-cycle/change/SKILL.md`, `task-cycle/review/SKILL.md`); neither is among the task-cycle files the part map names as a trust boundary
- Irreversible operation: no — two added sentences in two Markdown files

The cycle prepares an irreversible operation and never performs it; preparing the code for it does
not authorize running it.

## Spec and execution route

- Open design choice at start: none — the task's *Settlements to record* rows 1 and 2 and its *Questions to settle* (four questions, each with an answer and its source) settle both sentences, where each goes and which searches the reviewer repeats; only the final wording is left, and the task gives drafts of it and leaves the wording to the cycle
- Reserved choice: none
- Execution route and reason: one author without a plan — two added sentences in two files of one part, no code and no tests; one agent holds the change
- Author: the-way-author, class `same` (asked for sonnet) — reason for a class other than `cheaper`: the change is prose of binding instructions for agents, where the wording carries the whole value and a weak sentence costs a review round; model worked on: claude-sonnet-5-5 (as asked), read from `stages.md`; resumed twice, for the fix of the Minor findings and for the return step, on the same class; no replacement
- Strongest class: session 42a702e9: probe 1 — asked for opus, `model probe 1` worked on claude-opus-5-5 (family matches, read from `cycle_stages.py` table row 4); model fixed: claude-opus-5-5
- Plan: none on the one-author route
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: harness completion notification
- Whole-change review: the-way-stage on claude-opus-5-5, `review-change`, range `1c4e3df4..b347b850`, `reports/review-whole-report.md` first line `PASS b347b850061d172cc324337b9dbab0f3cbe357ed`; changed files `task-cycle/change/SKILL.md` +5 −1, `task-cycle/review/SKILL.md` +5 −1; both rows of *Settlements to record* and *To do* 1 and 2 carried out, the *Not chosen* options absent; no spec, plan or projected entry
- Review rounds:
  - findings `reports/review-whole-findings.md`, contradiction no: the review of the whole change passed (`reports/review-whole-report.md`, `PASS b347b850`, range `1c4e3df4..b347b850`) with two Minor findings within the task, M1 and M2; one fix `233eaec5` (range `b347b850..233eaec5`, `reports/author-fix-report.md`), reviewed once by the same reviewer: `reports/review-fix-report.md`, `PASS 233eaec5`; no finding remained
- Weakest-point checks: author — the requirement most likely unmet, the two sentences agreeing so that the reviewer's repeated search is the author's search; `rg -U` over both files for their shared terms; both hold the terms; `reports/author-report.md`. The review found two differences of wording (M1) that this check did not catch, fixed in `reports/author-fix-report.md`

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

Not applicable: one author, no plan.

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-09 16:40 | start | orchestrator (sonnet) | entry point `the-way-implement-task`, task note | — | Checkout was on merged `task/mit-licence`, 6 commits behind `origin/foundations`; stopped and said so; on the human's go-ahead (relayed by the day's advisor) ran `git switch foundations` and `git merge --ff-only origin/foundations`, exit 0, now at `1c4e3df4`; skill files of this cycle read from the updated checkout (task-cycle/skill/SKILL.md unchanged by the 6 commits) |
| 2026-12-09 16:55 | step 4 | orchestrator | `python -B task-cycle/remove_merged_worktrees.py --apply --target foundations` | — | exit 0; removed `the-way-wt/ai-review-08-12-fixes`; directories kept for a human decision: none |
| 2026-12-09 17:00 | step 4 | orchestrator | `git worktree add --no-track -b task/ai-review-09-12-fixes ../the-way-wt/ai-review-09-12-fixes origin/foundations` | — | exit 0; worktree at `1c4e3df4` |
| 2026-12-09 17:10 | author | the-way-author (asked for sonnet, worked on claude-sonnet-5-5; class `same`) | `reports/author-handoff.md`; `task-cycle/change/SKILL.md`, variant the whole change as the one author; frozen task `task.md` | `reports/author-report.md` | dispatched |
| 2026-12-09 17:20 | author return | the-way-author (asked for sonnet) | — | `reports/author-report.md`; commit `b347b850` | status done; own-work check present; mechanical check: worktree clean, range `1c4e3df4..b347b850` non-empty, changed files = `task-cycle/change/SKILL.md`, `task-cycle/review/SKILL.md` (the two of the task), report holds command and exit code of its check (`check_instructions.py` exit 0), **Unread material** and **Searches not found or unclear** (none); unread material (review/SKILL.md from line 81, other files of instruction-files) bears on nothing the author judged — recorded as an autonomous choice |
| 2026-12-09 17:25 | probe | the-way-stage (asked for opus; worked on claude-opus-5-5) | `model probe 1` | answer `ready` | strongest class fixed: claude-opus-5-5 |
| 2026-12-09 17:30 | review of the whole change | the-way-stage (asked for opus, claude-opus-5-5) | `reports/review-whole-handoff.md`; `task-cycle/review/SKILL.md`, whole change; range `1c4e3df4..b347b850` | `reports/review-whole-report.md` | dispatched |
| 2026-12-09 17:45 | review of the whole change returned | the-way-stage (asked for opus, claude-opus-5-5) | — | `reports/review-whole-report.md` | `PASS b347b850`; Minor within the task: M1 (wording of the two passages differs; the review sentence credits section 1 with "the old value alone"), M2 (author's report has no sentence on behaviour a user sees); out of scope: O1 (WAY-33 "not repeated before the merge" beside the reviewer's repeat); the reviewer's search repeated by the rule's words: holds, no other file needs a change; reviewer's unread: `reaching_another_skill.md` read in its opening only, bears on nothing it judged. Next: one fix of M1 and M2 alone (WAY-161) and one review of it |
| 2026-12-09 17:50 | fix of Minor findings | the-way-author resumed (asked for sonnet) | `reports/author-fix-handoff.md`; findings `reports/review-whole-findings.md`; `task-cycle/change/SKILL.md`, variant the fix of a review's findings | `reports/author-fix-report.md` | dispatched |
| 2026-12-09 17:58 | fix returned | the-way-author resumed (asked for sonnet) | — | `reports/author-fix-report.md`; commit `233eaec5` | status done; mechanical check: worktree clean, range `b347b850..233eaec5` non-empty, files = the two of the task; check `check_instructions.py` exit 0; M2 answered in the report; unread material none; searches none |
| 2026-12-09 18:00 | review of the fix | the-way-stage resumed (asked for opus, claude-opus-5-5) | `reports/review-fix-handoff.md`; findings `reports/review-whole-findings.md`; range `b347b850..233eaec5` | `reports/review-fix-report.md` | dispatched |
| 2026-12-09 18:05 | review of the fix returned | the-way-stage resumed (asked for opus, claude-opus-5-5) | — | `reports/review-fix-report.md` | `PASS 233eaec5`; M1 and M2 fixed; no new finding; O1 stays out of scope; the whole-change review's Minor findings within the task are fixed (WAY-161); no revert. Next: step 10 (CI is the final gate: `.github/workflows/tests.yml` runs on `pull_request`), step 11 return step |
| 2026-12-09 18:10 | return step | the-way-author resumed (asked for sonnet) | `reports/author-return-handoff.md`; `task-cycle/skill/return_step.md` | `reports/author-return-report.md` | dispatched |
| 2026-12-09 18:15 | step 12 | orchestrator | `git fetch origin`; remote target branch still `1c4e3df4`, no number of a new decision to renumber, the merge of the target branch into the task branch changes nothing | — | no merge commit; no review of a merge; stages and measures written (`stages.md`, `mechanism_measures.md`) |
| 2026-12-09 18:20 | step 12 | orchestrator | `git push -u origin task/ai-review-09-12-fixes`; `gh pr create --draft --base foundations --body-file request.md` | `https://github.com/mariusznazar/the-way/pull/168` | draft opened |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| Q1 | Author's class of model (step 4) | `same` as the orchestrator's (sonnet) | prose of agent instructions, wording is the value | `cheaper` (default) — a weaker model writing binding sentences risks a review round | one extra fix round | author |
| Q2 | The author's report names unread material: `task-cycle/review/SKILL.md` from line 81, files of `instruction-files/` beyond `SKILL.md` and `kind_skill.md` (step 3 of the cycle) | Bears on nothing the author judged; go on | the two passages stand in section 1 of each skill, which the author read whole; the files left unread are for other modes of work (`changing.md`, `judging.md`, `placing.md`, `writing.md`, `tool_loading.md`); the reviewer of the whole change read the passages against the skill and the instruction files' rules | resume the author to read them | one more fix round | author |
| Q3 | Where does the reviewer's sentence say how to search? (the task leaves the final wording to the cycle) | A pointer to section 1 of `task-cycle/change/SKILL.md` for the way of searching, "by the old value alone" as the review skill's own words | task *Questions to settle* answer 3; reviewer's M1 and the fix | repeat the `rg -U` command in the review skill: two places to keep in step | the two skills' searches drift apart | request item 2 |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | `task.md` | orchestrator | — |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| base: list of tests failing before the change, taken from the final gate of the merged cycle `ai-review-08-12-fixes` — base `1c4e3df4` is a merge commit whose tree equals the tree of its second parent (`f00c5b5d…` both), so the gate was not run on it; that cycle's copy `docs/task-cycles/ai-review-08-12-fixes/cycle.md` (added in `1a094764`) says its final gate ran in CI, so the list is read from *Checks* of request #167 | orchestrator, `gh pr view 167` | CI run on head `8fad647f`: `tests` (Linux) success, `tests-windows` success; the list is empty | none failing on the base |
| `python -B elements/common/foundation_check.py` | orchestrator, `233eaec5` | exit 0; 0 errors, no `listed:` line | none |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator | exit 0; tag foundation-review/2026-11-15, merges 41, threshold 60, `reminder: no` | none |
| `task-cycle/cycle_stages.py` and `task-cycle/cycle_measures.py` with `--output`, session 42a702e9 | orchestrator | exit 0 and exit 0; no `Error:` line | none |
| final gate | CI | the final gate is the CI run on the request's last head (`.github/workflows/tests.yml` runs on `pull_request`); the cycle has no local time of it; its result stands in *Checks* of the request's description and not in this copy | — |

## Return step

- Foundation compared with code: WAY-420, WAY-33 and the part-map entry `task-cycle` compared with the change; none is stale; the search by the words the passages add found only the four lines of the two passages (`reports/author-return-report.md`)
- Decisions written or changed: none
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: row 1 — `task-cycle/change/SKILL.md` (lines 47–51); row 2 — `task-cycle/review/SKILL.md` (lines 42–46); no foundation entry

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/168, draft until the record is linked and CI has run, then ready
- Description: `request.md` beside this record; `request_check.py` exit 0 and `private_paths_check.py` exit 0, one run each before the request opened
- Writes to the task's line in the backlog: none
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened: none
- Process remarks on the-way: none
