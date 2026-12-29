# Report — the one author

**Status:** done

## Commits and files

- `6e7e165a` Give a plan as few slices as the size limit allows (base ccb57793).
  - `foundations/decisions.md` (+59 -1 by the diff: WAY-440 new, WAY-136 *Rejected*)
  - `task-cycle/plan/SKILL.md`, `task-cycle/plan/too_large.md`, `task-cycle/skill/planning.md`

## Entries written

| Mark | Entry | Meaning (English) | Znaczenie (PL) |
|---|---|---|---|
| the cycle's | WAY-440 (row 1 and more) | A plan has as few slices as the size limit allows, and the planner joins neighbours that fit together, except those it must keep apart. | Plan ma tak mało kawałków, jak pozwala limit wielkości, a planista łączy sąsiadów, którzy razem się mieszczą, poza tymi, których łączyć nie wolno. |
| the cycle's | WAY-136, *Rejected* only (item 8) | Two chains of slices would save little time, as measured on three tasks. | Dwa ciągi kawałków dałyby mało czasu, co pokazuje pomiar na trzech zadaniach. |

Why WAY-440 is `the cycle's` although row 1 gives most of it:

- Its second paragraph also holds the exception for a move made because of the rule of size (task, *To do* item 2; row 1's *Source* names item 2, the row's words do not give it) and for the parts of a slice that proved too large (*To do* item 5). Without them the sentence "slices that fit together are one slice" would contradict WAY-365's order and `too_large.md`.
- Its *Rejected* says for those two that what was weighed is unknown.
- Added pair, word for word:

```
  - complies: three slices with different goals that stand one after another and fit the limit
    together are one slice on the highest of their classes; the planner moves a slice next to one
    that reads the same files, past a slice that neither depends on, and joins the two; a slice with
    a trust boundary stands alone beside a neighbour it would fit with;
  - violates: two neighbours that fit together stay apart because each has one goal or because their
    classes differ; a slice that holds an operation that cannot be undone is joined with another;
    the parts of a slice returned as too large are joined again.
```

Row 2 went to `task-cycle/plan/SKILL.md` (the ordering bullet); no entry.

## Checks

- `python -B elements/common/foundation_check.py` (after `git add`) — exit 0, `0 errors`.
- `python -B gate/run_tests.py --jobs 2 task-cycle` — exit 0, 661 tests, 2 skipped (Windows), 185 s.
- `python -B gate/run_tests.py --jobs 2 product-guidelines` — exit 0, 14 tests.
- A first run `python -B gate/run_tests.py --jobs 2 task-cycle product-guidelines` ran no test: the script takes one directory and printed `unrecognized arguments` (the pipe through `tail` showed exit 0).
- The dash command of `guidelines/prose.md`: two hits remain, a heading's form (`### WAY-440 — …`) and a sentence of WAY-136 that is only broken anew.
- Not run: the whole gate (CI's). No test was written: the change is prose, and no agent was run on the new text of the planner to see what it does.

## Own-work check

Requirement most likely missed: the task's "no other place still says a slice has one goal", with item 7's number beside the rule. Check: search over `git ls-files` for `one\s+goal|slice\s+is\s+narrow`. It shows only WAY-440's own pair and *Rejected*; `task-cycle/plan/SKILL.md` cites WAY-440 beside the rule.

## Walk

the-way has no walk; no script that reads records was altered.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| Planner checks neighbours by joining them in the plan and running the script again | a copy of the plan in a working directory | a failed join has to be restored by hand |
| The planner tries every pair section 3 lets it join | only pairs whose sums suggest a fit | some extra script runs |
| Exception for parts of a too-large slice written also in WAY-440 and in the planner's "Do not join" list | only in `too_large.md` | one more place to keep |
| `planning.md`: the two new sentences follow the "Review the plan" sentence; they also give the sum test by which the orchestrator sees a missed join without the script | lengthening that sentence; no sum test | the orchestrator sees only part of the missed joins (by ranges the sum proves nothing) |
| "Cut along what a reviewer can judge alone" kept, limited to where the change is divided | removed | a planner may read it as a reason to split; the first bullet outweighs it |
| WAY-440 at the end of section "The course of a task cycle", deriving from WAY-136, WAY-229, WAY-365 | a sentence in WAY-136 (near its word limit) | none |

## Concerns

- WAY-136's new passage says the saving of two chains "is small beside the whole cycle" and gives the numbers; it states no general bound.
- The figures 2.5, 4.5 and 9 minutes are read from the task's *Context* as one median total for each of the three tasks.

## Reach beyond the dispatch

- `elements/decisions/skill/read.md`, `decide_entry.md`, `elements/common/way_of_working.md`, `rules.md`: named by the decision skill.
- `task-cycle/slice_size.py` docstring (limits), `task-cycle/skill/planning.md`, `too_large.md`: files the task changes or cites.
- Search of `foundations/` for "slice": to find entries that state what the change alters; none states it beyond WAY-136.

## Other places that state what changed

- Searched: `one goal`, `slice is narrow`, `narrow slice`, `fewer|more|number of slices`, joining or merging slices, `neighbour slices`, `Depends on`, `slice` in invariants, part map, environment facts and decisions.
- Changed: `task-cycle/plan/SKILL.md`, `too_large.md`, `task-cycle/skill/planning.md`. Nothing else states the old rule. The glossary entry `slice` speaks of the fields of a slice and still holds.
- No repeat of code was taken over.

## Unread material

- Decisions named by the handoff: read in ranges that cover each entry's binding sentences and fields; WAY-05, WAY-229 and WAY-365 *Rationale* and *Rejected* were read in parts (a few lines at the range edges not printed).
- `elements/decisions/examples.md` was not read; the form was taken from the template and the entries read. The decision index was not run.

## Searches not found or unclear

none

## Working copies

- `.runs/author/`: output files of checks (`fc.txt`, `tc.txt`, `pg.txt`), removed. An edit script stood at `.runs/author-edit.py` (directly under `.runs/`, not in `.runs/author/`), removed after each use.
