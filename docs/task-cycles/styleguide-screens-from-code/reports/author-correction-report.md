# Correction 1 report

**Status:** done

Commit `1d845781` on `task/styleguide-screens-from-code`, range `27d8c7f5..1d845781`. Not pushed.

| File | + | - |
|---|---|---|
| `elements/decisions/template.md` | 3 | 1 |
| `elements/common/way_of_working.md` | 3 | 1 |

## The remarks, as made

- **Minor findings, 1 (fix).** "A line of the decisions template still says a decision written from a task's row needs no acceptance at the merge, without the new exception (`elements/decisions/template.md:234-236`) ... Give the template's restatement of WAY-114 the exception WAY-05 now carries." Made: the bullet of "Changing a decision" now ends "a row written as a new decision because the decision its column *Goes to* names cannot hold it within the limits is accepted at the merge all the same (WAY-05)."
- **The same exception in `elements/common/way_of_working.md`, step 4.2** (not named by the remark; changed as another place that states what the correction alters, WAY-420): its restatement of WAY-114, which every writer of an entry reads, now says that a decision such a row is written as is accepted at the merge (WAY-05).
- **Minor findings, 2 (let through).** The doubled sentence of WAY-05's *Rationale* is left as it is.

## Checks

| Command | Exit | Result |
|---|---|---|
| `python -B elements/common/foundation_check.py` (on `1d845781`) | 0 | 0 errors |
| `git diff --check 27d8c7f5 HEAD` | 0 | no whitespace errors |
| `python -B gate/run_tests.py elements/common` (on the changed files, before the commit) | 0 | 317 tests OK |
| `python -B task-cycle/private_paths_check.py elements/decisions/template.md` | 0 | 0 listed |
| `python -B task-cycle/private_paths_check.py elements/common/way_of_working.md` | 0 | 0 listed |

Not run: the whole gate (the handoff excludes it). No test written or changed.

## Other places that state what changed

Searched over the tracked files, the decision log and `.the-way` left out, with any whitespace between the words: `written whole from`, `accepted row`, `with the task document`.

- Changed: the two places in the file list.
- Named, not changed: `task-cycle/skill/SKILL.md:354-357` says that by merging the human accepts the entries not accepted with the task document or at the readiness approval, "which the request puts before the human"; it states no exception and does not say the others are withheld. `elements/glossary/template.md:60-61` restates WAY-114 for a glossary term, which the split of a decision does not reach.
- `task-cycle/skill/request_template.md` and WAY-05 already carry the exception; WAY-114's own text stays, narrowed by WAY-05 (WAY-25).

## Defects left uncorrected

none

## Reaches beyond the dispatch

none

## Working copies

`.runs/author/` held an edit script and the test output. Removed.

## Unread material

none

## Searches not found or unclear

none
