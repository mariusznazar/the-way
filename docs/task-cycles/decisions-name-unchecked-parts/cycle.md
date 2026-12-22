# Cycle record — the way: a decision records only what tests do not check

- Task source: the task's note in the author's backlog, approved 2026-12-22 (`Status: ready for cycle`); frozen copy `task.md`
- Task relation: independent
- Product repository: the-way (`mariusznazar/the-way`)
- Process pin: `6f52d5afb282335459932b41a1c89cbcd7455891` (the-way itself)
- Target branch and base: `foundations`, `6f52d5afb282335459932b41a1c89cbcd7455891`
- Task branch: `task/decisions-name-unchecked-parts`
- Status: running

## Two questions at start

- Trust boundary: no
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — every entry the task changes is settled by a row of its *Settlements to record* (rows 1-3 for WAY-12 and WAY-419) and every instruction by rows 4-8 and the answers under *Questions to settle*; the wording of the new heading of WAY-419 is no choice of design
- Reserved choice: none
- Execution route and reason: one author without a plan — one set of coupled texts that one agent can hold: the template and skill of a decision, four files of the cycle's methods, three entries and the quotation lines of their tests
- Author: `the-way-author`, class `same` (asked for sonnet): a change across many parts
- Strongest class: session 1b4bc679: probe 1 asked for opus (named by the user as the strongest allowed), worked on claude-opus-5-6; fixed claude-opus-5-6
- Plan: none
- Discarded attempt: `none`
- Slices returned too large: `none`
- Agent waiting: native completion notification
- Whole-change review: `the-way-stage` on claude-opus-5-6, range `6f52d5af..7416b83f`, `FAIL 7416b83f`, `reports/review-whole-report.md`; every item of *To do* and rows 1-8 judged in its section "The change against the task"; fix reviewed `PASS ad28275e`
- Review rounds:
  - findings `reports/review-whole-findings.md`, contradiction yes: the whole change `6f52d5af..7416b83f`, `reports/review-whole-report.md`; blocking: WAY-12 drops what a line `decision:` gives with no test citing it, and treats the naming of invariants as checked; fixed with the three Minor findings in `7416b83f..ad28275e`, `reports/review-fix-report.md`, PASS; no blocking finding remained
  - review `reports/review-return-report.md`, PASS: the return step's commits `ad28275e..2511da81`
- Weakest-point checks: the author — no instruction tells a writer to write `tests:`; a search of tracked files showed one place, which says when to remove it (`reports/author-report.md`)

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-22 23:20 | start: remove directories of finished tasks | orchestrator | `python -B task-cycle/remove_merged_worktrees.py --apply --target foundations` | exit 0; removed the directory of `slim-cycle-instructions`, none kept for a human | branch and record |
| 2026-12-22 23:25 | author dispatch | `the-way-author`, asked for sonnet | `reports/author-handoff.md`, `task-cycle/change/SKILL.md` | `reports/author-report.md` | done; `ab9938b7`, `7416b83f`; foundation check and focused tests pass; clean worktree |
| 2026-12-22 23:22 | model probe 1 | `the-way-stage`, claude-opus-5-6 (asked for opus) | answer only `ready` | `ready` | opus fixed as the strongest class |
| 2026-12-22 | whole-change review dispatch | `the-way-stage`, asked for claude-opus-5-6 | `reports/review-whole-handoff.md`, `task-cycle/review/SKILL.md`, range `6f52d5af..7416b83f` | `reports/review-whole-report.md` | FAIL 7416b83f: 2 Important, 3 Minor within the task, 3 declined as outside it; one fix |
| 2026-12-22 | fix dispatch (author resumed) | `the-way-author` | `reports/author-fix-handoff.md`, `reports/review-whole-findings.md` | `reports/author-fix-report.md` | done; `ad28275e`; all five findings fixed; foundation check, `elements/common` and `task-cycle` tests pass |
| 2026-12-23 | review of the fix | the whole-change reviewer resumed, `the-way-stage` | `reports/review-fix-handoff.md`, range `7416b83f..ad28275e` | `reports/review-fix-report.md` | PASS ad28275e; all five fixed, nothing new |
| 2026-12-23 | return step dispatch (author resumed) | `the-way-author` | `reports/author-return-handoff.md`, `task-cycle/skill/return_step.md` | `reports/author-return-report.md` | done; `2511da81`; three test lines and WAY-12 *Verification* corrected |
| 2026-12-23 | review of the return step | fresh `the-way-stage`, asked for claude-opus-5-6 | `reports/review-return-handoff.md`, range `ad28275e..2511da81` | `reports/review-return-report.md` | PASS 2511da81; 1 Minor, 1 outside the task; both listed in the request |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| Q1 | Who answers questions for the user? (arguments of the entry point) | the day adviser, the session "Pętla /doradca-dnia", answers in the user's name | arguments of the start | asking the user | an answer the user would not give | the cycle |
| Q2 | The fix report leaves the review report unread (its *Unread material*) | it bears on nothing the fix judged: the findings file holds every finding in the reviewer's words, and the review of the fix judges the result | `reports/author-fix-report.md`, `reports/review-whole-findings.md` | resuming the author to read it | a reason behind a finding is missed, which the review of the fix would show | review of the fix |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | `task.md` | the user | |
| code commits | `ab9938b7`, `7416b83f`, `ad28275e`, `2511da81` | the one author | whole change FAIL then fix PASS; return step PASS |
| reports | `reports/author-report.md`, `reports/review-whole-report.md`, `reports/author-fix-report.md`, `reports/review-fix-report.md`, `reports/author-return-report.md`, `reports/review-return-report.md` | the agents | |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| final gate | CI run on the request's last head | the final gate is the CI run; the cycle has no local time of it; its result stands in *Checks* of the request's description | |
| `python -B elements/common/foundation_check.py` | orchestrator, `2511da81` | 0, `0 errors`, no listed invariant | |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator, `2511da81` | 0; `merges: 56`, `threshold: 60`, `reminder: no` | |
| `python -B task-cycle/cycle_stages.py ... --output stages.md`, `cycle_measures.py ... --output mechanism_measures.md` | orchestrator | 0, 0 | |

## Return step

- Foundation compared with code: WAY-12, WAY-419, WAY-03 and the entries the task names, with the part map (`reports/author-return-report.md`); three parts of WAY-12 held by tests with no line `decision:` got their lines, its *Verification* and pair corrected
- Decisions written or changed: WAY-12, WAY-419, WAY-03
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: 1 WAY-12; 2 WAY-12; 3 WAY-419; 4 `task-cycle/skill/return_step.md`, `task-cycle/review/SKILL.md`; 5 and 6 `elements/decisions/template.md`; 7 `task-cycle/skill/foundation_step.md`; 8 `task-cycle/review/SKILL.md`, `task-cycle/review/whole_change.md`

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/183, draft until the record's link stands
- Description: `request.md` beside this record; form check `python -B task-cycle/request_check.py`, exit 0, 1 run
- Writes to the task's line in the backlog:
- Working copies left: `none`
- Directories of earlier tasks kept: `none`
- Corrections after the request opened: `none`
- Process remarks on the-way:
  - reports/author-report.md: The task says naming a part as unchecked does not mark an entry `the cycle's`, but the three marks leave none for an entry that no row carries and that changes only so. `foundation_step.md` and `request_template.md` now say it takes no mark.
  - reports/review-whole-report.md: WAY-419 speaks of "a part of a binding sentence that a change writes or alters", while section 2 of `task-cycle/review/SKILL.md` has the reviewer check "each part" of an altered sentence. Whether an unaltered part of an altered sentence counts is not said outright. I followed section 2.
