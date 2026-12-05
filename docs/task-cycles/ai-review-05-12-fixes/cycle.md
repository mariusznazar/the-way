# Cycle record — the way: fixes from the AI-layer review of 5.12 (walk in a slice's handoff despite a memory limit, screenshot despite a push ban, the return step corrects every place that states the old thing, the row-number script tells the plan's tables apart)

- Task source: the task's note in the author's backlog (accepted 2026-12-05, `Status: ready for cycle`; frozen copy `task.md`)
- Task relation: independent
- Product repository: https://github.com/mariusznazar/the-way (the-way itself)
- Process pin: `196ddca2` (the-way itself; the task moves no pin)
- Target branch and base: `foundations` at `196ddca2`
- Task branch: `task/ai-review-05-12-fixes`
- Status: request open

## Two questions at start

- Trust boundary: no — the task changes instruction files, `task-cycle/handoff_rows_check.py` with its tests, a sentence of WAY-148 and a guidelines table; none of the files is one the part map names as a trust boundary
- Irreversible operation: no

The cycle prepares an irreversible operation and never performs it; preparing the code for it does
not authorize running it.

## Spec and execution route

- Open design choice at start: none — the seven questions of the task are answered with their rejected ways; rows 1, 2, 3 and 6 of *Settlements to record* go to skill files and to code, row 4 gives the sentence WAY-148 gains, row 5 goes to the coding guidelines; the final wording of the sentences, the adaptation of the walk rule to a slice that leaves only a part of its walk to a later one and the channel of the script's warning are choices of how to make what the task settles
- Reserved choice: none
- Execution route and reason: one author without a plan — seven items of *To do* in six files and one entry of the decision log, with one small script change; one agent can hold the files, the tests and the entry together
- Author: type `the-way-author`, class `same`, asked for `sonnet`, worked on `claude-sonnet-5-5`, for the code, the foundation entry and the return step; resumed twice: the fix of the whole-change review's findings and the return step; not replaced. Reason of the class: the change spans three parts of the map (`task-cycle`, `decisions`, `agent-instructions`), and the script's reading rule, its description, the handoff instruction and the sentence of WAY-148 have to say the same
- Strongest class: session `10800d15-e560-4abd-84b5-79b8bc82f036` — try 1: asked for `opus` (the model the human named in the arguments of the entry point), the probe's agent worked on `claude-opus-5-5`; model fixed: `claude-opus-5-5`
- Plan: none on the one-author route
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: Claude Code completion notification for background agents; no smaller limit in the active instructions
- Whole-change review: `claude-opus-5-5` (asked for `opus`), a reviewer that made none of it, by `review-change`; range `196ddca2..41a80339`, `FAIL 41a80339baa2aaac31bcd7c09bc3bfc53f049e63` (`reports/review-whole-report.md`; 2 commits, 7 files, +420 −89; 1 blocking, 1 Minor within the task, 1 outside the scope); after the fix `41a80339..72341ef9`, `PASS 72341ef9` (`reports/review-fix-report.md`; 1 commit, 2 files, +13 −11); it covered *To do* 1–7, rows 1–6 of *Settlements to record* and source fidelity (the report's sections "Against the task" and "Against the foundation")
- Review rounds:
  - findings `reports/review-whole-findings.md`, contradiction yes: the review of the whole change, range `196ddca2..41a80339` (`reports/review-whole-report.md`): 1 blocking finding (WAY-148 states the rule wider than the script, a contradiction with WAY-148) and 1 Minor within the task (no assessment of the memory risk of the walk); fixed in `41a80339..72341ef9` (`reports/author-fix-report.md`), the review of the fix `PASS 72341ef9` (`reports/review-fix-report.md`), 1 new Minor left, no blocking finding remained
- Weakest-point checks: author — point 4 of *To do* on the text real handoffs hold: a probe of the base's script and the new one over every copied section of the handoffs of three product cycles; numbers with no table name before them agree with the task's measure (3, 19, 18), every cell *From* of the three plans gave the rows its text names (`reports/author-report.md`)

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-05 15:24 | start | orchestrator, `claude-sonnet-5-5` | step 4 of `task-cycle/skill/SKILL.md` | the main checkout fetched and fast-forwarded from `a1037baf` to `196ddca2` (11 commits, PR #164) | the entry point and the changed parts of the skill read again at `196ddca2` |
| 2026-12-05 15:25 | start | orchestrator | `python -B task-cycle/remove_merged_worktrees.py --apply --target foundations` from the main checkout | exit 0; the directory of the cycle `long-check-alarm` removed | no directory of a cycle stays for a human decision |
| 2026-12-05 15:26 | start | orchestrator | worktree and branch `task/ai-review-05-12-fixes` from `196ddca2` | base recorded | the sources of the task read at `a1037baf` against `196ddca2`: PR #164 changed none of the files the task changes; the passages of WAY-148, WAY-160, WAY-406 and WAY-420 that the task quotes stand unchanged; no effect on the task |
| 2026-12-05 15:28 | author | `the-way-author`, asked for `sonnet` | [`reports/author-handoff.md`](reports/author-handoff.md), `make-change`, the whole change as the one author, with the foundation step; base `196ddca2` | [`reports/author-report.md`](reports/author-report.md) | dispatched |
| 2026-12-05 15:41 | author | `the-way-author`, asked for `sonnet` | the dispatch above | [`reports/author-report.md`](reports/author-report.md), commits `338f6ba9`, `41a80339` | done with concerns; worktree clean, range `196ddca2..41a80339`, 7 files; concerns: the lines of settlements of one measured product cycle grow from 43 to 107 through one broad row of *Foundation entries*, and a defect outside the task (`cells` splits at an escaped pipe); walk not performed (no way to the-way as a running product); next: probe of the strongest class and the review of the whole change |
| 2026-12-05 15:41 | model probe 1 | `the-way-stage`, asked for `opus` | description `model probe 1`, answer `ready` | none | answered `ready`; `cycle_stages.py` gives `claude-opus-5-5`; model fixed |
| 2026-12-05 15:41 | review of the whole change | `the-way-stage`, asked for `opus` | [`reports/review-whole-handoff.md`](reports/review-whole-handoff.md), `review-change`, range `196ddca2..41a80339` | [`reports/review-whole-report.md`](reports/review-whole-report.md) | dispatched |
| 2026-12-05 15:48 | review of the whole change | `the-way-stage`, asked for `opus` | the dispatch above | [`reports/review-whole-report.md`](reports/review-whole-report.md) | `FAIL 41a80339`: 1 Important finding with a contradiction (WAY-148 states the rule wider than the script), 1 Minor within the task, 1 outside the scope; [`reports/review-whole-findings.md`](reports/review-whole-findings.md) written in the reviewer's words |
| 2026-12-05 15:49 | fix | the one author, `the-way-author`, resumed, `claude-sonnet-5-5` | [`reports/author-fix-handoff.md`](reports/author-fix-handoff.md), [`reports/review-whole-findings.md`](reports/review-whole-findings.md), `make-change`, the fix of a review's findings; from `41a80339` | [`reports/author-fix-report.md`](reports/author-fix-report.md) | dispatched |
| 2026-12-05 15:51 | fix | the one author, resumed, `claude-sonnet-5-5` | the dispatch above | [`reports/author-fix-report.md`](reports/author-fix-report.md), commit `72341ef9` | done; worktree clean; I-1 fixed by narrowing the sentence of WAY-148 and its clause `tests:` and one phrase of the script's description; M-1 fixed by the risk assessment in the report; one defect left uncorrected (`cells`, escaped pipe), the same as the review's finding outside the scope |
| 2026-12-05 15:52 | review of the fix | the reviewer of the whole change, `the-way-stage`, resumed, `claude-opus-5-5` | [`reports/review-fix-handoff.md`](reports/review-fix-handoff.md), [`reports/review-whole-findings.md`](reports/review-whole-findings.md), `review-change`, range `41a80339..72341ef9` | [`reports/review-fix-report.md`](reports/review-fix-report.md) | dispatched |
| 2026-12-05 15:53 | review of the fix | the reviewer of the whole change, resumed, `claude-opus-5-5` | the dispatch above | [`reports/review-fix-report.md`](reports/review-fix-report.md) | `PASS 72341ef9`: I-1 and M-1 fixed; 1 new Minor within the task (a line of 105 characters in the script's description, `task-cycle/handoff_rows_check.py:27`), left to the request's list |
| 2026-12-05 15:53 | return step | the one author, resumed, `claude-sonnet-5-5` | [`reports/return-handoff.md`](reports/return-handoff.md), `task-cycle/skill/return_step.md`, `task-cycle/skill/foundation_step.md`; from `72341ef9` | [`reports/return-report.md`](reports/return-report.md) | dispatched |
| 2026-12-05 15:56 | return step | the one author, resumed, `claude-sonnet-5-5` | the dispatch above | [`reports/return-report.md`](reports/return-report.md), no commit | done with concerns: nothing to correct, head stays `72341ef9`, so no review of the return step; the concern is the defect of the escaped pipe, already outside the task's scope; next: step 12 |
| 2026-12-05 15:57 | step 12 | orchestrator | `git fetch --tags`; `cycle_stages.py`, `cycle_measures.py`, remarks and form checks | `stages.md`, `mechanism_measures.md` | `origin/foundations` stays at `196ddca2`, so no merge, no renumbering (the task adds no decision); models read: author `claude-sonnet-5-5`, probe and reviewer `claude-opus-5-5`; no check of the cycle lasted over 15 minutes |
| 2026-12-05 15:59 | request | orchestrator | branch pushed; `gh pr create --draft --base foundations --body-file` the checked `request.md` | https://github.com/mariusznazar/the-way/pull/165 | draft open; next: the record's copy and CI |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| Q-1 | On which class of model does the one author work (WAY-229)? | `same` as the orchestrator | WAY-229: "the orchestrator's class, for a change across many parts"; the task changes files of `task-cycle`, `decisions` and `agent-instructions` | `cheaper`, the default: a reading rule of a script, its description, an instruction and a decision sentence written by the cheapest model | a dearer author run for a change a cheaper model could have made | author |
| Q-2 | How is the accepted wording of the walk rule adapted to a slice that leaves only a part of its walk (task *Context*)? (author) | the handoff says that the walk of the change, or of the part its *Goal* leaves to no later slice, runs the product; split in two sentences with a reason | [`reports/author-report.md`](reports/author-report.md), *Choices* | the accepted wording as it stands, which leaves out such a slice | a sentence to reword | row 1 |
| Q-3 | What does the return step's new sentence say beyond the accepted wording (task *Context*)? (author) | it carries "as what holds today" and names what stays: records, *Rationale* and *Rejected*, quotations, the pinned the-way | [`reports/author-report.md`](reports/author-report.md), *Choices* | the accepted wording alone; a sentence overriding a handoff's ban on changing code or tests | a longer sentence; an agent may still rank a handoff's ban over it | point 3 |
| Q-4 | How is the name of a plan table read? (author, and the fix of I-1) | `Foundation entries`, `Coverage`, `Choices` with these capitals, plain or marked with `*`, over broken lines, with or without a comma; WAY-148 binds the same limit | [`reports/author-report.md`](reports/author-report.md), *Choices*; [`reports/author-fix-report.md`](reports/author-fix-report.md) | any letter case, which would drop a settlement silently in a phrase such as "of the two choices, row 5"; widening the script, which the task puts out of scope | a name in small letters or in `_` italics gives an unrelated settlement line, which the executor sees | rows 3 and 4 |
| Q-5 | What does WAY-148 gain beside its new sentence? (author) | two ways in *Rejected* from the ways not chosen of question 3, two sentences of *Rationale*, the clause `tests:` | [`reports/author-report.md`](reports/author-report.md), *Choices* | *Rejected* left as it was | two ways to strike | row 4 |
| Q-6 | By what channel does the warning go? (author) | stdout, above anything else printed, on every run that reads the three files, `--fix` included, one line for each missing number, row 0 among them | task question 6: the channel the orchestrator already reads the result in | stderr, where the errors of exit code 2 go | a warning line copied along with the pasted missing lines | row 6 |
| Q-7 | How are the rows of the plan's table read? (author) | escaped pipes taken out before the cells are split; the dash line under the header skipped; a line with fewer cells than the column *From* counts as a row and names none; one function `table_under` reads the table for task and plan | [`reports/author-report.md`](reports/author-report.md), *Choices* | the shared splitting of cells changed; an error for a short line | a broken row of a plan passes without a word | row 3 |
| Q-8 | Which status do the two check scripts get in the guidelines (point 7)? (author) | both `copy`: no rule of the product broken | [`reports/author-report.md`](reports/author-report.md), *Choices*; the review of the whole change agrees | `do not copy` for either | one cell to change | row 5 |
| Q-9 | The risk of the walk starting a browser where memory once stopped a full gate (task *Context*, AIR-802; M-1 of the review) | accepted: a walk that cannot run is reported as a failed or unperformed check, so it does not pass silently; a browser could take memory from a run of another cycle on the same computer, not measured | [`reports/author-fix-report.md`](reports/author-fix-report.md), M-1 | holding the walk back for memory, which the task sets out to end | an interrupted run beside a walk, found late | row 1 |
| Q-10 | Does the return step correct the settlement cell cut at an escaped pipe? (author, return step) | no: the change did not make it; it goes to the request's findings outside the task's scope | [`reports/return-report.md`](reports/return-report.md), *Concerns*; the review of the whole change marks it outside the scope | correcting it after the review of the whole change | an executor can get a settlement's words cut with no sign until a task fixes it | request |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | `task.md` | the task's refinement | accepted 2026-12-05 |
| code, instructions, foundation entry WAY-148, guideline rows | commits `338f6ba9`, `41a80339` | author | `FAIL 41a80339` ([`reports/review-whole-report.md`](reports/review-whole-report.md)) |
| tables of stages and measures | `stages.md`, `mechanism_measures.md` | orchestrator | not reviewed |
| fix of the review's findings | commit `72341ef9`, [`reports/author-fix-report.md`](reports/author-fix-report.md), [`reports/author-fix-probe-forms.py`](reports/author-fix-probe-forms.py), [`reports/author-fix-probe-forms.txt`](reports/author-fix-probe-forms.txt) | author | `PASS 72341ef9` ([`reports/review-fix-report.md`](reports/review-fix-report.md)) |
| author's report and probe | [`reports/author-report.md`](reports/author-report.md), [`reports/author-probe-measure.py`](reports/author-probe-measure.py), [`reports/author-probe-measure.txt`](reports/author-probe-measure.txt) | author | pending |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| list of the tests failing before the change, taken from the final gate of the earlier cycle `long-check-alarm` (copy of its record added by `843f9d0e`, file `docs/task-cycles/long-check-alarm/cycle.md`, whose *Verification* says the final gate ran in CI on the merged request https://github.com/mariusznazar/the-way/pull/164); the base `196ddca2` is a merge commit with the tree of its second parent (`ad234e2110efd77caa0939f534ca0a523aa9596d` both) | orchestrator | no run on the base; the list is empty: the *Checks* of the merged request https://github.com/mariusznazar/the-way/pull/164 give the CI run https://github.com/mariusznazar/the-way/actions/runs/47528719300 on `ccf152e8` with `tests` and `tests-windows` passed | none |
| `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"`: red run (tests first), green runs, and a run with `-k row_zero` on a mutated script | author, before `338f6ba9`/`41a80339`, own system | exit 1 (45 tests, 18 failures of the new tests, expected before the code), then 0 (45), 0 (46); the mutated script exit 1 as meant, mutation undone | none |
| `python -B -m unittest discover -s task-cycle -p "test_tracked*.py"` | author, own system | exit 1 on the first run (the new pattern read as an absolute path), exit 0 after the pattern was rewritten (22 tests) | failed once, fixed by the change |
| `ruff check --ignore-noqa` and `ruff format --check` on the script, its test and `record_form_check.py`; `python -B elements/common/foundation_check.py`; `python -B gate/run_tests.py agent-instructions`, `product-guidelines`, `elements/part-map` | author, own system | exit 0 each; one first call of the foundation check did not start (its output directory did not exist) and one `ruff format` run reformatted the script before the check | whole gate and other test directories not run |
| the probe over every handoff of three product cycles, base script against new ([`reports/author-probe-measure.py`](reports/author-probe-measure.py)) | author, own system | exit 0; numbers with no table name before them 3, 19 and 18; all lines named old to new: 31 to 24, 34 to 19, 43 to 107; every cell *From* gave the rows its text names | none |
| rows tests, size invariant on base and head, `foundation_check.py`, tracked-path tests, `check_instructions.py`, `change_file_sizes.py`, Ruff, the two scripts on a real handoff, a probe of forms | the reviewer of the whole change on `41a80339`, own system | exit 0 each, save the base script's expected 0 and the head's 1 on the real handoff, which lists the missing rows | whole gate and other `task-cycle` tests not run |
| the probe of forms ([`reports/author-fix-probe-forms.py`](reports/author-fix-probe-forms.py)), `foundation_check.py`, Ruff, rows tests (46), tracked-path tests (22), `gate/run_tests.py agent-instructions` | the fix's author on `72341ef9` before its commit, own system | exit 0 each | whole gate not run |
| `git diff`, `foundation_check.py`, rows tests (46), linter invariant test (5), Ruff, line widths | the reviewer of the fix on `72341ef9`, own system | exit 0 each; three lines over 100 (one new, N-1) | whole gate not run |
| `foundation_check.py`, rows tests (46), a probe of the escaped pipe | the return step on `72341ef9`, own system | exit 0 each | whole gate and other test files not run |
| `python -B elements/common/foundation_check.py` (without `--skip-test-citations`) | orchestrator on `72341ef9` | exit 0, `0 errors`, no `listed:` line | none |
| `python -B task-cycle/review_reminder.py origin/foundations`, after `git fetch --tags` | orchestrator | exit 0: `tag: foundation-review/2026-11-15`, `merges: 38`, `threshold: 60`, `reminder: no` | none |
| `python -B task-cycle/cycle_stages.py 10800d15-e560-4abd-84b5-79b8bc82f036 --output .runs/task-cycles/ai-review-05-12-fixes/stages.md` and `cycle_measures.py` with the same session and `--output .runs/task-cycles/ai-review-05-12-fixes/mechanism_measures.md` | orchestrator | exit 0 each | none |
| final gate: the CI run on the request's last head (`.github/workflows/tests.yml`, trigger `pull_request` into `foundations`); the cycle has no local time of it | its result stands in *Checks* of the request's description and not in the committed copy | none | none |

## Return step

- Foundation compared with code: WAY-148, WAY-406, WAY-160, WAY-229, WAY-316, WAY-420, WAY-11, WAY-344, the entries naming WAY-148, and the part map of `task-cycle`, `decisions` and `agent-instructions`: nothing the change brought no longer matched; the cut of a settlement cell at an escaped pipe predates the change (`reports/return-report.md`)
- Decisions written or changed: none by the return step; WAY-148 changed by the foundation step and the fix
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: row 1, `task-cycle/skill/planning.md`; row 2, `task-cycle/change/ui_check.md`; row 3, `task-cycle/handoff_rows_check.py` with its tests; row 4, WAY-148; row 5, `guidelines/coding-check.md`; row 6, `task-cycle/handoff_rows_check.py` with its tests
- Review of the return step: none, the step committed nothing

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/165 — draft, to be marked ready once the CI run on the last head has ended
- Description: `request.md` beside this record, written by `task-cycle/skill/request_template.md`; form check `python -B task-cycle/request_check.py .runs/task-cycles/ai-review-05-12-fixes/request.md --task .runs/task-cycles/ai-review-05-12-fixes/task.md` exit 0 and `python -B task-cycle/private_paths_check.py .runs/task-cycles/ai-review-05-12-fixes/request.md` exit 0, 1 run of each before the request opened
- Writes to the task's line in the backlog: the request link `[url::https://github.com/mariusznazar/the-way/pull/165]` added after the estimate; the state stays as it was
- Working copies left: none (the orchestrator's own `.runs/orchestrator/` removed at the end)
- Directories of earlier tasks kept: none
- Corrections after the request opened: none
- Process remarks on the-way:
  - return step, .runs/task-cycles/ai-review-05-12-fixes/reports/return-report.md: Whether the return step corrects a departure of the code from an entry the change changes that was
    there before the change: WAY-11 and `task-cycle/skill/return_step.md` give "whatever no longer
    matches", which can be read either way for the cell cut at an escaped pipe.
  - author, .runs/task-cycles/ai-review-05-12-fixes/reports/author-report.md: A decision of the-way that settles the way to the-way as a running product, for the walk of a
    changed command: none found in `foundations/decisions.md` nor a skill citing one, so the walk of a
    change to a script of the-way is reported as not performed.
