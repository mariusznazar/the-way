# Report of the fix: review of the whole change

- **Status:** done
- **Commit:** `6814a8fb` on `task/slim-cycle-instructions`, range from `1c8a770d`. Not pushed.
- **Files changed (added / removed):**
  - `README.md`: 2 / 1
  - `foundation-review/SKILL.md`: 2 / 2
  - `task-cycle/remarks_check.py`: 15 / 2
  - `task-cycle/review_reminder.py`: 2 / 1
  - `task-cycle/test_remarks_check.py`: 20 / 0

## Findings

1. **Important, fixed.** `remarks_check.py` no longer looks for items in the opening words of
   `Process remarks on the-way`, nor in a `none` that is all the item holds. The new function
   `held_remarks` leaves both out before the search. The new test
   `test_the_opening_words_and_a_lone_none_hold_no_item` gives the items `no`, `one`, `the-way`,
   `Process remarks` and `the route` to a record with `none` on the line, with `none` as a sub-item
   and with neither; the first run adds all five and the second changes nothing.
   The reviewer is right about my first report: I met this fault in the first run of my tests and
   changed the inputs where I should have changed the script.
2. **Minor, fixed.** `README.md` and `foundation-review/SKILL.md` now say that no request asks for the
   review while an open line of it stands in the backlog. The docstring of
   `task-cycle/review_reminder.py` gave the count as the only condition too, so it got the same
   condition.

## Checks

| Command | Exit | Result |
|---|---|---|
| `python -B task-cycle/test_remarks_check.py`, new test on the unfixed script | 1 | failures=3, the three subtests of the new test |
| the same after the fix | 0 | 77 tests, OK |
| `python -B .runs/task-cycles/slim-cycle-instructions/reports/review-whole-probe.py` | 0 | every case adds all its items in the first run and 0 in the second |
| a random trial of 4000 records with short items, two reports and six forms of the remarks (`.runs/author/trial.py`) | 0 | the second run changed no record, and no item was left listed |
| both versions of the script, `1c8a770d` and the fix, over the last copy of each of the 150 cycle records in history (`.runs/author/hist.py`) | 0 | the same listing for all 150 |
| `python -B gate/run_tests.py task-cycle` | 0 | 649 tests, 2 skipped; run before the last edit, of the docstring of `review_reminder.py` and a line break in `foundation-review/SKILL.md` |
| `python -B task-cycle/test_review_reminder.py`, `test_review_tag_pattern.py` and `test_remarks_check.py`, after that edit | 0 | OK |
| `ruff format --check task-cycle`, `ruff check task-cycle` (0.17.1) | 0 | pass |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |

Not run: the product's whole gate, which is the orchestrator's. No check ran longer than 15 minutes.

**Own-work check:** the requirement most likely unmet was that a second run changes nothing for any
item, not only for those of the finding. The random trial above checked it and found no case.

**The running product:** no behaviour a user sees changes.

## Choices

- The search still takes an item for held when its words stand inside another remark, such as `no`
  in "cannot" of a remark of the orchestrator. That is the script's rule from before this task, "word
  for word", and it gives the same result in each run. The way rejected is to count only whole
  sub-items: it would list again items that earlier records hold in other forms. The cost is that a
  very short item can still be missed beside such a remark.
- The opening words are left out only for the list item in the template's form, the only one
  `--apply` writes to. Other forms in earlier records are read as before.

No decision and no invariant changed; the fix brings the script to WAY-294 as written.

**Reaches beyond the dispatch:** `task-cycle/review_reminder.py`, read and changed as finding 2 gives.
ruff was installed with pip into a virtual environment inside the worktree.

**Working copies:** `.runs/author/` of the worktree held an extract of `1c8a770d`, the virtual
environment and my trial scripts. It is removed.

**Other places that state what changed:** searched "threshold", "reminds", "review of the foundation",
"asks for this review" and "review_reminder" in the repository outside `docs/`. Changed: the three
places of finding 2 and the docstring of `remarks_check.py`. The other places found already name the
open line or only name the count. No repeat of code was made or found.

**Defects left uncorrected:** none

**Unread material:** none

**Searches not found or unclear:** none
