# Cycle record — the way: cykl zadania alarmuje o długim sprawdzeniu przed scaleniem i proponuje zadanie na jego przyspieszenie

- Task source: `the task's note in the author's backlog`, `Status: ready for cycle`, copy taken 2026-12-05 13:34 +0100 as `task.md`
- Task relation: independent
- Product repository: mariusznazar/the-way
- Process pin: `a1037baf` (this is the-way itself; the task moves no pin)
- Target branch and base: `foundations` at `a1037baf8e346d9c380299f8d77023628953950d`
- Task branch: `task/long-check-alarm`
- Status: request open

## Two questions at start

- Trust boundary: no — the task asks for rules of the cycle (what it measures, what an agent reports, what the request shows); `task-cycle/gate_times.py`, a trust boundary of the part map, already gives the time of a local run and the number of runs beside it, and the change is not expected to alter it. Where the author alters a file the part map names as a trust boundary, or adds a script that takes in data from outside, this answer is judged again and every later review is told.
- Irreversible operation: no.

The cycle prepares an irreversible operation and never performs it; preparing the code for it does
not authorize running it.

## Spec and execution route

- Open design choice at start: none — the five *Questions to settle* are answered in the task with their sources and the row 1 of *Settlements to record* settles the decision, the ways not chosen included; the two *Questions carried to cycle* (under which part of the request's description the alarm stands, and by what the cycle knows an open task of the backlog as one that speeds the check up) are choices of how to make what the task settles: the groups of the description are fixed by WAY-287, and a way to find a line of the backlog has its pattern in WAY-300. The author makes and names them (WAY-135). So is the way the cycle reads the start and the end of a CI check, which the task settles as "from its start to its end, without the time in a queue".
- Reserved choice: none — no language, framework, library, store, login or place to run is open.
- Execution route and reason: one author without a plan — the change is instruction text of the part `task-cycle` (the cycle skill, the template of the request, the template of the record, the methods of the agents that run checks) and one entry of the decision log, with at most a small addition to a script; one agent can hold the task, the files and the entry together.
- Author: type `the-way-author`, class `same` as the orchestrator's, model asked for `sonnet`, worked on `claude-sonnet-5-5` (`stages.md`); resumed twice, for the fix of the whole-change review's Minor findings and for the return step; never replaced. Reason of the class: one set of interlocking rules written across several instruction files of the cycle, which must agree with WAY-160, WAY-255 and WAY-287, and a new decision under the length limits of the foundation check.
- Strongest class: session `2945b845-ca92-412f-ab2d-1953d4077181`: try 1: asked for `opus` (the model the human named in the arguments of the entry point), the probe's agent worked on `claude-opus-5-5`; model fixed: `claude-opus-5-5`
- Plan: none on the one-author route
- Discarded attempt: `none`
- Slices returned too large: none
- Agent waiting: native completion notification of the `Agent` tool
- Whole-change review: a reviewer other than the author, `the-way-stage` on the strongest class (`claude-opus-5-5`), by `review-change`; range `a1037baf`..`30811e6d`; first line `PASS 30811e6d0455da8b9935ca15000e8bbfa06081ea`, report `reports/review-whole-report.md`; changed files with line counts as `git diff --stat`: `foundations/decisions.md` +59, `task-cycle/skill/long_checks.md` +62 (new), `task-cycle/skill/SKILL.md` +27 -5, `task-cycle/skill/request_template.md` +24 -9, `task-cycle/record_template.md` +14 -9, `task-cycle/skill/correction.md` +8 -6, `task-cycle/change/SKILL.md` +7 -1, `task-cycle/review/SKILL.md` +7 -1; coverage: *To do* 1 to 5 and row 1 of *Settlements to record* judged, met save the count of other runs for a run that is no local gate run (Minor 4)
- Review rounds:
  - findings `reports/review-whole-findings.md`, contradiction no: the fix of the five Minor findings of the whole-change review within the task, which passed with no blocking finding (`reports/review-whole-report.md`, range `a1037baf`..`30811e6d`); it ran alone; fix range `30811e6d`..`704a25f8`, its review `reports/review-fix-report.md`, `PASS 704a25f8`; not reverted; one new Minor finding of that review stays unfixed
  - review `reports/review-return-report.md`, PASS: the review of the return step, range `704a25f8`..`4b2325c2`, 2 Minor findings left unfixed
- Weakest-point checks: author: requirement: a CI check's time is counted from its start to its end and the instruction gives a way to read it that works; check: the `gh api` command taken from the text of `task-cycle/skill/SKILL.md`, run on the heads `97e0170c` and `2230b956`; showed: exit 0, both times on every row, `tests-windows` 12.9 and 12.8 minutes; not shown: a queued or running row (`reports/author-report.md`)

The last commit of a discarded attempt or of a slice returned too large is a historical name, not
a link to follow: the commit is reachable only until the reflog expires. A choice or ruling of a
discarded attempt keeps its row in the questions table, with *Used by* naming the discarded
attempt.

## Slices

none — one author without a plan.

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-05, before 13:34 | start | orchestrator, session `2945b845-ca92-412f-ab2d-1953d4077181` | the task document | none | checkout `foundations` equal to `origin/foundations` at `a1037baf` after fetch, so no fast-forward; `python -B task-cycle/remove_merged_worktrees.py --apply --target foundations` exit 0: removed the directory of the merged task `ai-review-01-12-fixes`; no directory of a cycle left for a human decision |
| 2026-12-05 13:34 | branch and record | orchestrator | `git worktree add --no-track -b task/long-check-alarm`, base `a1037baf` | this record, `task.md` | next: the one author |
| 2026-12-05 13:36 | author dispatched | `the-way-author`, asked for `sonnet`, worked on `claude-sonnet-5-5` | `reports/author-handoff.md`, `task-cycle/change/SKILL.md`, base `a1037baf` | `reports/author-report.md` | the whole change, then return before review |
| 2026-12-05 13:51 | author returned | `the-way-author`, `claude-sonnet-5-5` | head `30811e6d`, commits `059eda36` (WAY-421), `30811e6d` (instructions) | `reports/author-report.md` | `done`; focused checks exit 0; whole gate, `process-audit` tests and part of `elements`, `installation` and `gate` not run (CI is the final gate); own-work check and walk answer present; working copy removed; next: probe of the strongest class, then the review of the whole change |
| 2026-12-05 13:52 | probe of the strongest class | `the-way-stage`, asked for `opus`, worked on `claude-opus-5-5` | `model probe 1`, asked only to answer `ready` | `ready` | the model fixed: `claude-opus-5-5` |
| 2026-12-05 13:53 | review of the whole change dispatched | `the-way-stage`, asked for `opus`, worked on `claude-opus-5-5` | `reports/review-whole-handoff.md`, `task-cycle/review/SKILL.md`, range `a1037baf`..`30811e6d` | `reports/review-whole-report.md` | one review by an agent that made none of the change |
| 2026-12-05 | review of the whole change returned | `the-way-stage`, `claude-opus-5-5` | range `a1037baf`..`30811e6d` | `reports/review-whole-report.md` | `PASS 30811e6d`; 0 blocking, 5 Minor within the task, 0 out of scope; its checks exit 0; the size test not run, the range changing no script; working copy removed |
| 2026-12-05 | fix of the Minor findings dispatched | the one author resumed, `the-way-author`, `claude-sonnet-5-5` | `reports/review-whole-findings.md`, `reports/review-whole-fix-handoff.md`, from `30811e6d` | `reports/review-whole-fix-report.md` | one fix for the Minor findings alone, then one review of it |
| 2026-12-05 | fix returned | the one author, `the-way-author` | range `30811e6d`..`704a25f8` | `reports/review-whole-fix-report.md` | `done`; Minor 1, 2, 3 and 5 fixed; Minor 4 held right, answered by showing the narrowing in the request as a choice of the cycle, no file changed; defects left uncorrected none; focused checks exit 0; working copy removed |
| 2026-12-05 | review of the fix dispatched | the same reviewer resumed, `the-way-stage`, `claude-opus-5-5` | `reports/review-whole-findings.md`, `reports/review-fix-handoff.md`, `reports/review-whole-fix-report.md`, range `30811e6d`..`704a25f8` | `reports/review-fix-report.md` | one review of the fix |
| 2026-12-05 | review of the fix returned | `the-way-stage`, the same reviewer | range `30811e6d`..`704a25f8` | `reports/review-fix-report.md` | `PASS 704a25f8`; no new Critical or Important finding; one new Minor (the words "CI did not answer" also cover a started check) goes to the request's list; no working copy made |
| 2026-12-05 | return step dispatched | the one author resumed, `the-way-author`, `claude-sonnet-5-5` | `reports/return-handoff.md`, `task-cycle/skill/return_step.md`, head `704a25f8` | `reports/return-report.md` | compare the entries and the part map with the change |
| 2026-12-05 | return step returned | the one author, `the-way-author` | range `704a25f8`..`4b2325c2` | `reports/return-report.md` | `done`; WAY-421 corrected (a third paragraph), fact `github-check-run-times` written, the orchestrator's own timed checks counted in the skill; focused checks exit 0; working copy removed |
| 2026-12-05 | review of the return step dispatched | `the-way-stage` (a fresh reviewer), asked for `opus`, worked on `claude-opus-5-5` | `reports/review-return-handoff.md`, `task-cycle/review/SKILL.md`, range `704a25f8`..`4b2325c2` | `reports/review-return-report.md` | the return step committed |
| 2026-12-05 | review of the return step returned | `the-way-stage`, `claude-opus-5-5` | range `704a25f8`..`4b2325c2` | `reports/review-return-report.md`, probe `reports/review-return-probe-fact-context.py` and `.txt` | `PASS 4b2325c2`; 0 blocking, 2 Minor (not fixed, to the request's list), 0 out of scope; working copy removed; next: the end of the cycle, the final gate being the CI run on the request |
| 2026-12-05 | reconciliation with the target branch | orchestrator | `git fetch --tags origin` | none | `origin/foundations` still at the base `a1037baf`: no merge, no renumbering, WAY-421 free on the target |
| 2026-12-05 | request opened as a draft | orchestrator | `request.md`, `git push -u origin task/long-check-alarm`, `gh pr create --draft` | https://github.com/mariusznazar/the-way/pull/164 | the description checked before publishing; next: the copy of the record |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| Q1 | Orchestrator, step 4: do the two *Questions carried to cycle* leave an open design choice, so that a spec is written? | No spec: both are choices of how to make what the task settles | task *To do* 3–5 and *Settlements to record* row 1; WAY-135, WAY-287, WAY-300; the same reading in the record of the cycle `ai-review-28-11-fixes` | a spec with its review before the author | a placement or a matching rule the human dislikes costs one correction | author |
| Q2 | Author's report: the section *The request and the human* of the decision log, into which WAY-421 goes, was read in part (WAY-294, WAY-295 and WAY-316 by their index lines) | no resume: the handoff named none of the three, they concern the remarks check and screenshots, which the change does not touch, and the reviewer of the whole change selects its own reading | `reports/author-report.md`, **Unread material** | resuming the author to read them | a collision with one of the three would reach the review instead of the writer | review of the whole change |
| Q3 | Author, carried question 1: under which part of the description the alarm stands | proposal under *Fix or let through* (kind 18) with the question "Make a task of it?" alone; pointer to an open task under *You accept by merging* (kind 19), one line; a check that did not run carries either inside item 4 | WAY-287, WAY-421; `reports/author-report.md`, choice 1 | both forms under *You accept by merging*; a sentence under *How to merge*; offering "do it in this request" | the decision section does not read `none` while a check stays long with no task | request |
| Q4 | Author, carried question 2: by what the cycle knows an open task that speeds a check up | the orchestrator judges it from the open line's name and, where needed, the linked description; where unsure, it proposes and names the possible line | `reports/author-report.md`, choice 2 | a fixed mark in the line's name, as the review reminder uses | a wrong pointer silences a proposal until the human notices | request |
| Q5 | Author: how the start and the end of a CI check are read | step 12 gives for GitHub `gh api` on the head's check runs with `filter=all`; the start is read only where the status is `in_progress` or `completed` | `reports/author-report.md`, choice 3 and own-work check | `gh pr checks --json startedAt`; a new script | a time that includes the queue, or a missed rerun | request |
| Q6 | Author: other gate runs beside a run that is no local gate run | the item says they were not counted | `reports/author-report.md`, choice 4 | running agents' commands through `gate_times.py`; extending it | the count of runs beside (*To do* 3) stands for local gate runs alone | request |
| Q7 | Author: a CI check with no result at 30 minutes | long only where it had run over 15 minutes by then | task, answer to question 4; `reports/author-report.md`, choice 5 | every such check long | a check that started late is shown only as not run | request |
| Q8 | Author: further choices of how: what counts once, what counts as one check, how an agent reports a long command, whether it can run in parallel, where the text stands, which methods change | as `reports/author-report.md`, choices 6 to 11 | the report | as the report gives for each | an omitted long command in a report shows nowhere (choice 8) | request |
| Q9 | Fix of Minor 3: where the line that points to an open speed-up task stands (replaces Q3 for the open task) | in *How to merge*, asking nothing, as the review reminder stands; kind 19 removed | `reports/review-whole-findings.md`, finding 3; `reports/review-whole-fix-report.md`; WAY-300, WAY-287 | the line under *You accept by merging* (Q3) | the human looking only at the decision section misses the open task | request |
| Q10 | Fix of Minor 5: one item or line for the product's whole gate | the local runs of the gate and each check of CI that runs the gate's declared command are one check, the longest run of each given; replaces the part of Q8 that held them apart | `reports/review-whole-findings.md`, finding 5; `reports/review-whole-fix-report.md` | all checks of CI merged with the gate; each kept apart | a misread CI configuration merges two checks or asks twice | request |
| Q11 | Return step: the carried question how the cycle knows an open speed-up task binds after the merge | written as a third paragraph of WAY-421, with the fact `github-check-run-times` in *Based on* | WAY-36; `reports/return-report.md` | keeping it as a row of the questions table alone | a rule the human did not see at the task becomes binding | request |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | `task.md` | refinement | — |
| decision WAY-421 | commit `059eda36` | author | see the review of the whole change |
| instructions of the cycle | commit `30811e6d` | author | see the review of the whole change |
| author's report | `reports/author-report.md` | author | — |
| fix of the Minor findings | commit `704a25f8`, `reports/review-whole-fix-report.md` | author | `PASS 704a25f8` (`reports/review-fix-report.md`) |
| return step: WAY-421 corrected, fact `github-check-run-times` | commit `4b2325c2`, `reports/return-report.md` | author | `PASS 4b2325c2` (`reports/review-return-report.md`) |
| review of the whole change | `reports/review-whole-report.md`, `reports/review-whole-findings.md` | reviewer | `PASS 30811e6d`, 5 Minor |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| list of the tests failing before the change, taken from the final gate of the earlier cycle `ai-review-01-12-fixes` (copy of its record added by `c45a89f0`, file `docs/task-cycles/ai-review-01-12-fixes/cycle.md`, whose *Verification* says the final gate ran in CI on the merged request https://github.com/mariusznazar/the-way/pull/163); the base `a1037baf` is a merge commit with the tree of its second parent (`0b6fb7739a9f257534ef03482447bccc21994685` both) | orchestrator | no run on the base; the list is empty: the *Checks* of the merged request https://github.com/mariusznazar/the-way/pull/163 give the CI run https://github.com/mariusznazar/the-way/actions/runs/47079664793 on `97e0170c` with `tests` and `tests-windows` passed | none |
| `python -B elements/common/foundation_check.py`; `python -B instruction-files/check_instructions.py <worktree>`; `python -B task-cycle/tracked_private_paths_check.py tracked-file-private-paths`; `git diff --check a1037baf HEAD` | author on `30811e6d`, own system | exit 0 each (0 errors; 0 errors, 0 warnings; 349 files, 0 listed; clean) | none |
| `python -B gate/run_tests.py task-cycle`, `project-level`, `agent-instructions`, `product-guidelines`; `python -B -m unittest` on `elements/common/test_decision_index.py` with `elements/common/test_element_directory_contents.py`, and on `installation/test_install.py`, `installation/test_lead_installation.py` with `gate/test_skills_reach_the_way_sessions.py` | author, before the commits, on the same changes save one sentence of `long_checks.md` reworded while the first batch ran, own system | exit 0 each (620 tests, 2 skipped; 302; 53; 14; 45; 54) | the whole gate, the `process-audit` tests and the other tests of `elements`, `installation` and `gate` not run by the author |
| `python -B task-cycle/tracked_private_paths_check.py` without its argument | author | exit 2, a mistyped call; with the argument exit 0 | none |
| `python -B instruction-files/check_instructions.py`, `python -B elements/common/foundation_check.py`, `python -B gate/run_tests.py task-cycle` and `agent-instructions`; the `gh api` command of step 12 on `2230b956` | reviewer of the whole change on `30811e6d`, own system | exit 0 each (0 errors, 0 warnings; 0 errors; 620 tests, 2 skipped; 53 tests; both check runs with their times) | the size test on base and head not run: the range changes no script |
| `python -B task-cycle/change_file_sizes.py a1037baf 30811e6d` | reviewer on `30811e6d` | exit 0, 8 files, all instruction files | none |
| `python -B elements/common/foundation_check.py`, `instruction-files/check_instructions.py`, `task-cycle/tracked_private_paths_check.py tracked-file-private-paths`, `git diff --cached --check`, `python -B gate/run_tests.py task-cycle` | the author's fix on `704a25f8`, own system | exit 0 each (620 tests, 2 skipped) | the whole gate and the other test directories not run after the fix |
| `python -B elements/common/foundation_check.py`, `python -B instruction-files/check_instructions.py`, `python -B -m unittest task-cycle/test_request_check.py`, `git diff --check 30811e6d 704a25f8`, a `git grep` for the removed item numbers | reviewer of the fix on `704a25f8`, own system | exit 0 each (74 tests) | the `task-cycle` suite not rerun by the reviewer |
| `python -B elements/common/foundation_check.py`; the passages of the fact on the GitHub page and on an Internet Archive capture; `task-cycle/tracked_private_paths_check.py tracked-file-private-paths`; `instruction-files/check_instructions.py`; `git diff --cached --check`; `python -B -m unittest project-level/test_blocked_request_line.py elements/common/test_decision_index.py`; `python -B gate/run_tests.py task-cycle` | the author's return step on `4b2325c2`, own system | exit 0 each (35 tests; 620 tests, 2 skipped; each passage found once on both pages) | the whole gate and the other test directories not run |
| `git diff --check 704a25f8..4b2325c2`; `python -B elements/common/foundation_check.py`; `task-cycle/tracked_private_paths_check.py tracked-file-private-paths`; `python -B gate/run_tests.py task-cycle` and `elements/common`; the passages of the fact on both pages | reviewer of the return step on `4b2325c2`, own system | exit 0 each (620 tests, 2 skipped; 317 tests) | the whole gate and the other test directories not run |
| `python -B gate/run_tests.py task-cycle elements/common foundations` | reviewer of the return step | exit 2 at once, a mistyped call: the runner takes one directory; the two runs above replace it | none |
| `python -B elements/common/foundation_check.py` (without `--skip-test-citations`) | orchestrator on `4b2325c2`, own system | exit 0, `0 errors`, no `listed:` line | none |
| `python -B task-cycle/review_reminder.py origin/foundations`, after `git fetch --tags` | orchestrator | exit 0: `tag: foundation-review/2026-11-15`, `merges: 37`, `threshold: 60`, `reminder: no` | none |
| final gate: the CI run on the request's last head (`.github/workflows/tests.yml`, trigger `pull_request` into `foundations`); the cycle has no local time of it | its result stands in *Checks* of the request's description and not in the committed copy | none | none |
| `python -B task-cycle/cycle_stages.py 2945b845-ca92-412f-ab2d-1953d4077181 --output .runs/task-cycles/long-check-alarm/stages.md` and `python -B task-cycle/cycle_measures.py` with the same session and `--output .runs/task-cycles/long-check-alarm/mechanism_measures.md` | orchestrator | exit 0 each | none |
| `python -B task-cycle/remarks_check.py .runs/task-cycles/long-check-alarm` | orchestrator | 5 runs before the copy, each exit 0, each item appended as its report arrived | none |
| `python -B task-cycle/record_form_check.py .runs/task-cycles/long-check-alarm` | orchestrator | exit 0, 2 sub-items read | none |

## Return step

- Foundation compared with code: WAY-421, WAY-255, WAY-160, WAY-350, WAY-287, WAY-289, WAY-408, WAY-300, WAY-107, WAY-140, WAY-308, WAY-320, WAY-339, the invariants `command-runner-passes-exit-code`, `gate-times-refuses-impossible-entry`, `audit-series-script-paths`, `blocked-request-label`, and the part map of `task-cycle` and `decisions`; one mismatch: WAY-421 takes in a check command of the cycle, while the skill read only the times of agents' reports; corrected in the skill, `long_checks.md` and the record template (`reports/return-report.md`)
- Decisions written or changed: WAY-421
- Invariants written or changed: none
- Environment facts: `github-check-run-times`, new, the cycle's
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: row 1, WAY-421
- Review of the return step: `PASS 4b2325c2f5453bdabab669344c1702e9af47c83b`, 2 Minor findings left, 0 blocking (`reports/review-return-report.md`)

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/164 — draft, to be marked ready after the record and the CI run
- Description: `request.md` beside this record, written by `task-cycle/skill/request_template.md`; form check `python -B task-cycle/request_check.py .runs/task-cycles/long-check-alarm/request.md --task .runs/task-cycles/long-check-alarm/task.md` exit 0 and `python -B task-cycle/private_paths_check.py .runs/task-cycles/long-check-alarm/request.md` exit 0, 1 run of each before publishing
- Writes to the task's line in the backlog: the request link `[url::https://github.com/mariusznazar/the-way/pull/164]` added after the estimate; the state stays as it was
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened: none
- Process remarks on the-way:
  - author, .runs/task-cycles/long-check-alarm/reports/author-report.md: What the field `started_at` of a GitHub check run holds while the run is still queued: not found; no queued run was there to read, and the task says it was not checked.
  - author, .runs/task-cycles/long-check-alarm/reports/author-report.md: Which holds for *Rejected* of an entry that carries a row of *Settlements to record* but is marked `the cycle's` only for an added pair and paragraph: `elements/decisions/template.md` gives one rule for the entry of a row (the ways the row's source keeps) and another for an entry marked `the cycle's` (`unknown` unless a statement of the human names the ways). I took the row's kept ways, which the source gives as chosen in the human's name.
  - review of the whole change, .runs/task-cycles/long-check-alarm/reports/review-whole-report.md: Whether GitHub's `started_at` of a check run that is still `queued` holds a value, and whether a
    check run's `started_at` marks the end of the queue in every case: unclear. One sample of two
    check runs agreed with the job's start, 2 s after its creation. No queued run was there to read.
  - return step, .runs/task-cycles/long-check-alarm/reports/return-report.md: What the field `started_at` of a GitHub check run holds while the run is queued: the REST page says "The time that the check run began" under the parameters that create a run and says nothing of a queued run.
  - review of the return step, .runs/task-cycles/long-check-alarm/reports/review-return-report.md: Where the orchestrator writes the start and end of its own timed check command — not found in
    `task-cycle/` (M1).
  - review of the return step, .runs/task-cycles/long-check-alarm/reports/review-return-report.md: What `started_at` holds for a queued check run — the page does not say (as the return report also
    found); step 12 does not depend on it, since it reads the start only by the status.
