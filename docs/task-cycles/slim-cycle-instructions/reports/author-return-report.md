# Report of the return step

- **Status:** done
- **Commits:** none. Head stays `6814a8fb`: every entry I compared matches the change, so there was
  nothing to correct.
- **Files changed:** none

## Where each settlement went

| Row | Place |
|---|---|
| 1 | WAY-160, its second paragraph and the end of its third |
| 2 | WAY-294, first and second paragraph |
| 3 | WAY-260, second sentence |
| 4 | WAY-294, second paragraph; WAY-295 stands in the list of withdrawn identifiers |
| 5 | WAY-287, first paragraph |
| 6 | WAY-300, first and second paragraph |
| 7 | the skill file `task-cycle/skill/blocked_stop.md`, step 4; no entry, as the row's column says |

## What I compared with the code at `6814a8fb`

- **Entries the change writes or changes:** WAY-160, WAY-260, WAY-287, WAY-294 and WAY-300, the
  invariant `blocked-request-wording`, the part `task-cycle` of the part map, and the rows of WAY-163,
  WAY-295 and WAY-358 in the list of withdrawn identifiers. All match. The fix after the review
  (`6814a8fb`) brings the script to WAY-294 as written, and that entry needs no new words.
- **Entries the task names and leaves:** WAY-136, WAY-162, WAY-261, WAY-269, WAY-309, WAY-337, WAY-344,
  WAY-365, WAY-404, WAY-405 and WAY-410. All still hold:
  - WAY-309 gives the check of WAY-294 its two runs, on the original before the copy and on the
    cleaned copy; the steps of "The record before it is committed" keep both.
  - WAY-344: `--apply` ends with exit 2 and names the file and the item where the item for the remarks
    is missing.
  - WAY-261: step 13 puts a flaky check of another part beside the findings outside the task's scope.
  - WAY-162, WAY-269, WAY-365 and WAY-410 agree with the causes in `blocked_stop.md` and with
    `reserved_return.md`.
- **Entries my search found:** WAY-24, which has a human start the review when a request's reminder
  asks for it, and WAY-34, on the move of the pin. Both still hold.
- **Part map of the touched parts** (`task-cycle`, `project-level`, `foundation-review`, foundation
  parts): no script of `task-cycle` imports from `process-audit`, so the dependency I removed stays
  out. The other lines match.

The search used the names and words the change adds: `remarks_check`, "process remarks", "blocked
draft", "base state", "discarded attempt", "fails on the base", "open line of", "stage name", "listing",
`held_remarks`, and each identifier above.

## New entries

None is needed:

- **Environment fact:** the change rests on no new source outside the product.
- **Glossary:** "base state" is explained in step 10, where it is used, and the other files point
  there; no reader of the field would take it for something else (WAY-95).
- **Choices that bind after the merge:** the ones in my two earlier reports live in the scripts and
  skill files, and the log is not their place.
- **Pairs of examples:** the parts of WAY-260 and WAY-294 that tests hold are already named by their
  `tests:` clauses, and the pairs keep only the rest. WAY-160 got no example for its new paragraph; a
  pair is optional by the decisions template.

## Checks

| Command | Exit | Result |
|---|---|---|
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `python -B task-cycle/test_remarks_check.py` | 0 | OK |
| `python -B task-cycle/test_review_reminder.py` | 0 | OK |
| `python -B project-level/test_blocked_request_line.py` | 0 | OK |

Not run: the product's whole gate, which is the orchestrator's. No check ran longer than 15 minutes.

**Reaches beyond the dispatch:** WAY-24, WAY-34 and WAY-95 and the decisions template, read for the
comparison.

**Working copies:** none made.

**Other places that state what changed:** searched `blocked_finding`, `record_form`, `WAY-295`, "stage
name", "failing on the base" and "base state" outside `docs/`. What is left is right: `WAY-295` in the
list of withdrawn identifiers, and the base of a slice in step 9 and `planning.md`, which is another
measure (WAY-136).

**Unread material:** none

**Searches not found or unclear:** none
