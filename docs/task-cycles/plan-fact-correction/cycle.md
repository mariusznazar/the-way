# Cycle record — the session that leads a cycle corrects the plan when a settled fact changes

- Task source: the task's document in the author's private notes, approved 2027-01-01
- Task relation: independent
- Product repository: the-way
- Process pin: none — the-way itself, at the base commit
- Target branch and base: foundations, a9321276
- Task branch: task/plan-fact-correction
- Status: request open

## Two questions at start

- Trust boundary: no
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — the task gives the accepted wording and its place
- Reserved choice: none
- Execution route and reason: one author without a plan; one paragraph in one file
- Author: the-way-author, class cheaper, asked for haiku, worked on claude-haiku-5-5; resumed once to repair its report
- Strongest class: session c2192144: asked for opus, the probe's agent worked on claude-opus-5-6; model fixed: opus
- Plan: none on the one-author route
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: native completion notification; no timeout
- Whole-change review: the-way-stage on opus, not the author; a9321276..af1664d3; PASS af1664d3, reports/review-whole-report.md; one file, +8 -0; item 1 of To do and settlement row 1 met
- Review rounds:
  - review `reports/review-whole-report.md`, PASS: the whole change, a9321276..af1664d3
- Weakest-point checks: the author checked the exact wording and no contradiction with the neighbouring rules (reports/author-report.md); the reviewer repeated both

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2027-01-01 17:30 | start | orchestrator | fast-forward of the checkout from 05c7b272 to a9321276; `python -B task-cycle/remove_merged_worktrees.py --apply --target foundations`, exit 0 | no directory of a cycle to keep | branch and worktree made |
| 2027-01-01 17:37 | dispatch: author | the-way-author, claude-haiku-5-5 | reports/author-handoff.md, make-change, task.md | reports/author-report.md | pending |
| 2027-01-01 17:38 | return: author | the-way-author, asked for haiku | | reports/author-report.md | done, af1664d3; the dash check lacks its exit code, resumed for repair |
| 2027-01-01 17:38 | check of unread material | orchestrator | | | unread material, reports/author-report.md: parts of WAY-420, WAY-401 and of the part map; bears on nothing, since the task quotes the sentences of those decisions that bear on the paragraph and the change is one paragraph of a skill |
| 2027-01-01 17:38 | dispatch: model probe 1 | the-way-stage, asked for opus | answer ready only | | worked on claude-opus-5-6; opus fixed |
| 2027-01-01 17:39 | return: author, repaired report | the-way-author, claude-haiku-5-5 | | reports/author-report.md | checks carry command and exit code |
| 2027-01-01 17:39 | dispatch: review of the whole change | the-way-stage, claude-opus-5-6 | reports/review-whole-handoff.md, review-change, a9321276..af1664d3 | reports/review-whole-report.md | PASS af1664d3; no blocking finding, none Minor within the task, one Minor and two declined points outside it |
| 2027-01-01 17:40 | check of unread material | orchestrator | | | unread material, reports/review-whole-report.md: a middle part of WAY-420, perhaps the last invariant of the list, the coding and testing guidelines; bears on nothing, since WAY-420's binding sentences were read in the index and the change writes no code and no test |
| 2027-01-01 17:40 | dispatch: return step | the-way-author resumed, claude-haiku-5-5 | reports/author-return-handoff.md, return_step.md | reports/author-return-report.md | done, no commit |
| 2027-01-01 17:42 | check of unread material | orchestrator | | | unread material, reports/author-return-report.md: parts of the task's decisions and of the part map's task-cycle entry, read in part at the author step; bears on nothing, since the return step changes nothing and the change is one paragraph of a skill |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| Q1 | The checkout held an untracked file, run_new.log: is its tree clean for the fast-forward of step 4? | fast-forwarded with --ff-only and left the file as it was | the merge touches no untracked file; step 4 stops a cycle only where the checkout cannot fast-forward | stop the cycle | none: the file is unchanged | start |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | task.md | refinement | |
| code commit | af1664d3 | author | PASS |
| reports | reports/author-report.md, reports/author-return-report.md, reports/review-whole-report.md | the agents | |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| `python -B instruction-files/check_instructions.py .` | reviewer, af1664d3, Windows | 0: 0 errors, 0 warnings | |
| `python -B task-cycle/tracked_private_paths_check.py tracked-file-private-paths` | reviewer, af1664d3 | 0: 0 listed; a first call without its argument ended with exit 2 | |
| `python -B task-cycle/change_file_sizes.py a9321276 af1664d3` | reviewer | 0 | |
| `git diff --check a9321276..af1664d3` | reviewer | 0 | |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator | 0: merges 71, threshold 60, reminder: yes; the backlog holds an open line of the review, so the description says nothing | |
| full gate | CI on the request's last head | the final gate is the CI run on the request's last head; the cycle has no local time of it and its result stands in *Checks* of the request's description | |

## Return step

- Foundation compared with code: WAY-148, WAY-136, WAY-420, WAY-401 and the part map's task-cycle entry; nothing no longer matched
- Decisions written or changed: none
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: row 1: task-cycle/skill/planning.md
- Findings taken over from the review of the fix: none

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/198, draft
- Description: request.md beside this record; `python -B task-cycle/request_check.py` exit 0 and `python -B task-cycle/private_paths_check.py` exit 0, one run each
- Writes to the task's line in the backlog: none; the line already reads in progress
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened: none
- Process remarks on the-way:
  - orchestrator: step 4 asks for a clean tree before the fast-forward and does not say whether an untracked file makes the tree unclean
  - reports/author-report.md: The word *Events* in the paragraph: the cycle record's *Events* is used in `task-cycle/skill/SKILL.md`, but `task-cycle/plan/SKILL.md` does not define an *Events* section of `plan.md`. I did not find where plan.md's *Events* is defined. The paragraph names it as the place for the change record.
