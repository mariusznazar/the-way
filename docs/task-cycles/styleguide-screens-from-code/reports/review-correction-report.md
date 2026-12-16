PASS 1d84578174def3067fd496b69cb0fc69517d0635

# Review of correction 1

Range `27d8c7f5..1d845781`, one commit, `1d845781` "Give the restatements of when a row's entry is
accepted the exception for a split-off decision". `git rev-parse HEAD` in the worktree gives
`1d84578174def3067fd496b69cb0fc69517d0635`, the head given. The diff touches
`elements/decisions/template.md` (+3 -1) and `elements/common/way_of_working.md` (+3 -1), as the
correction report claims.

## The remarks, made or not

- **Minor findings, 1 (fix) — made.** `elements/decisions/template.md:234-238`, the bullet of
  "Changing a decision" that restates WAY-114, now ends "; a row written as a new decision because
  the decision its column *Goes to* names cannot hold it within the limits is accepted at the merge
  all the same (WAY-05)." Compared with WAY-05 (`foundations/decisions.md:705-713`): WAY-05 writes
  such a row as a new decision, prevails over WAY-114 and WAY-134 there, "so that the human sees that
  decision at the merge although the row was accepted with the task document". The template now
  says the same: the exception is neither broader (it is bound to a row whose named decision cannot
  hold it within the limits) nor narrower, and "the limits" is defined in the same template, lines
  143-159, which already carry the rule of WAY-05 for a kept row. The next agent reading only the
  template no longer meets the contradiction the remark named.
- **Minor findings, 2 (let through) — made as asked.** The range does not touch
  `foundations/decisions.md`; WAY-05's *Rationale* stays as it was.
- **Beyond the remarks, `elements/common/way_of_working.md:195-200`, step 4.2.** The author gave its
  restatement of WAY-114 the same exception, as another place that states what the correction
  alters (WAY-420). It agrees with WAY-05 in meaning; its wording is the one Minor finding below.

## Findings

### Critical

none

### Important

none

### Minor

1. `elements/common/way_of_working.md:198-200` — the added clause reads "and at the merge for any
   other entry (WAY-114), a decision included that such a row is written as because the decision its
   column names cannot hold it within the limits (WAY-05)." Two things make it hard to read for the
   writer of an entry, who reads this step for every kind of entry: the inverted "a decision
   included that such a row is written as because …" has to be read twice, and neither "its column"
   (the row's column *Goes to*) nor "the limits" (WAY-05's limits of a decision's binding sentences)
   is named in this file, so the reader learns what they are only by opening WAY-05. The meaning is
   right and the citation leads to it, so nothing is read wrongly; a wording such as "including a
   decision written from such a row because the decision its column *Goes to* names cannot hold it
   within the limits of WAY-05" would carry it in one pass. Evidence: the lines quoted; `grep -n -i
   limit elements/common/way_of_working.md` finds "limits" only at line 200.

## Declined to judge

- `agent-instructions/README.md:137-138` ("the merge accepts the change and each entry he did not see
  at the task document") and `task-cycle/skill/SKILL.md:355-357` ("the foundation entries the cycle
  writes that were not accepted with the task document"): restatements of WAY-114 outside the
  correction's diff that state no exception. They do not contradict WAY-05 (a decision a row is split
  into was not seen, nor accepted, as a decision with the task document), and what they restate was
  altered by the change already reviewed, not by this correction; outside the bound of a correction
  review (`task-cycle/review/fix.md`).
- `elements/glossary/template.md:60-61`: restates WAY-114 for a glossary term, which WAY-05's split
  of a decision does not reach; nothing to judge.

## Checks

| Command / method | Exit | Result |
|---|---|---|
| `git rev-parse HEAD` | 0 | `1d845781…`, the head given |
| `git diff 27d8c7f5..1d845781`, `git log --oneline 27d8c7f5..1d845781` | 0 | one commit, two files, as reported |
| `python -B elements/common/foundation_check.py` (worktree at `1d845781`) | 0 | 0 errors |
| `git diff --check 27d8c7f5 1d845781` | 0 | no whitespace errors |
| `python -B task-cycle/private_paths_check.py elements/decisions/template.md` | 0 | 1 file, 0 listed |
| `python -B task-cycle/private_paths_check.py elements/common/way_of_working.md` | 0 | 1 file, 0 listed |
| `python -B gate/run_tests.py elements/common` (started 20:15:55, ended 20:18:28) | 0 | 317 tests OK |
| `python -B gate/run_tests.py elements/decisions` | 1 | "No test found in elements/decisions" — no tests live there; not a failure of the change |
| Manual: repeated the author's search over tracked files (`git grep -i -E "with the task document\|accepted row\|written whole from\|accepted with the task"`, and `git grep WAY-114`), `foundations/decisions.md` and `.the-way` left out | — | the restatements found are the two changed, those under Declined to judge, and places that cite WAY-114 for other matters (projected entries, pairs of examples, questions to the human); the author's list holds |
| Manual: compared both edits with WAY-05 (`foundations/decisions.md:705-713`) and WAY-114 (`foundations/decisions.md:1401-1412`) | — | both agree in meaning; neither broader nor without its qualification (WAY-263) |

`git status --short` was empty after the checks. No check ran longer than 15 minutes. The whole gate
was not run (the handoff excludes it).

## Reaches beyond the dispatch

- `task-cycle/review/fix.md`, whole — named by the method for the review of a correction.
- `foundations/decisions.md`, the entries WAY-05 (lines 683-770) and WAY-114 (lines 1399-1438),
  whole as far as their sentences and fields — to compare the two restatements with the entries they
  restate.
- `elements/decisions/template.md:143-159, 215-240`, `elements/common/way_of_working.md:15-20,
  180-200`, `agent-instructions/README.md:40-47, 134-139`, `task-cycle/skill/SKILL.md:350-357`,
  `task-cycle/skill/request_template.md:325-339`, `elements/common/skill/task_variant.md:45-56`,
  `elements/decisions/skill/SKILL.md:34-40` — the context of the edits and of the other places the
  search found, to judge whether each still states what the correction alters.

## Working copies

none — every check ran read-only in the reviewed worktree; `.runs/review-correction/` was not
created.

## Unread material

none

## Searches not found or unclear

none
