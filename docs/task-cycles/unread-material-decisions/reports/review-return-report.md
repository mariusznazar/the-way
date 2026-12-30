PASS e99c7a078c95ffecc9edf8af2ed883a187432015

# Review of the return step

Range `fd2bc352..e99c7a07`, one commit, one line of `foundations/decisions.md`. `git rev-parse HEAD`
is the head given.

## Findings

- Critical: none
- Important: none
- Minor: none

What was judged:

- **The changed sentence.** The *Verification* of WAY-442 now names as unchecked the times of the
  run, that the decision is the orchestrator's own, and that the decision and its reason are right.
  The script compares only the form of an entry (`has_entry` in
  `task-cycle/unread_material_check.py`), so all three are unchecked in fact. The commit alters no
  binding sentence and takes away no test, invariant or pair of examples.
- **WAY-442 against the code.** The script lists each report that lacks its entry, writes no file,
  lists a report without the section with no change of the exit code, and takes a section for empty
  only where its first entry begins with `none`. `task-cycle/skill/SKILL.md` gives the run before the
  next dispatch and before the copy of the record is made, and the record template gives the form.
- **Row 1 of *Settlements to record*** is WAY-442 in full, with the relation `narrows WAY-344`.
  Questions 3 and 4 of the change, the limit on checks and the name beside a range, stay in the
  skills, as question 5 of the task settles.
- **Parts and their checks (WAY-419).** I opened each test the author's report names. Each part of
  the binding sentences has a test or is named in *Verification*. The table of the report gives
  `test_the_script_writes_nothing` for the listing as well, which that test does not assert; the
  other test it gives there, `test_one_entry_serves_a_report_and_each_report_needs_its_own`, holds
  the part, so no part is without its check.
- **Other places.** I repeated the search by `unread`, `remarks_check`, `unread_material_check`,
  `three checks` and `checks on the record`, outside `docs/`. No place states what the change made
  untrue.
- **Prose.** The altered sentence keeps the rules of `guidelines/prose.md`.

No invariant test was changed.

## Declined to judge

none

## Checks run

| Command | Exit |
|---|---|
| `python -B elements/common/foundation_check.py` | 0, 0 errors |
| `python -B -m unittest task-cycle/test_unread_material_check.py` | 0, 19 tests |
| `python -B task-cycle/unread_material_check.py .runs/task-cycles/unread-material-decisions` | 0, 5 reports read, 1 with unread material, 0 without an entry |
| `git diff --check d1746f45..e99c7a07` | 0 |

Not run: `python -B gate/run_tests.py`, the whole gate, held back by the handoff; CI runs it on the
request.

No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `foundations/decisions.md`: WAY-344 and WAY-419 whole, for the narrowed rule and the grade of an
  unchecked part; WAY-148, WAY-261, WAY-294 and WAY-309 without their *Rationale* and *Rejected*, as
  neighbours whose rules the change could contradict.
- `guidelines/prose.md` and `task-cycle/skill/return_step.md`, whole: the rules for the altered
  sentence and what the step owes.
- `reports/review-fix-report.md` and `reports/author-return-handoff.md`, whole: what was already
  judged, and what the step was given.
- `task-cycle/unread_material_check.py`, its test file and the diff of the skills and the record
  template from d1746f45: the code WAY-442 describes.

## Working copies

none made. `.runs/index.md` and `.runs/sections.md` stood there before this review and are not mine.

**Unread material:** none

**Searches not found or unclear:** none
