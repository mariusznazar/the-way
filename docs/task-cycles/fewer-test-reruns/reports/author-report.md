# Report: author

**Status:** done

## Files and commits

Commit `c84f8cfd0c913863addfd73259a4a9fdf9337984`, base `f540a6a2b6bb3e739558151fedd8574eeee5d622`.

| File | Added | Removed |
|---|---|---|
| `foundations/decisions.md` | 54 | 0 |
| `task-cycle/change/SKILL.md` | 24 | 2 |
| `task-cycle/record_template.md` | 7 | 2 |
| `task-cycle/review/SKILL.md` | 7 | 0 |
| `task-cycle/skill/SKILL.md` | 17 | 0 |
| `task-cycle/skill/ordered_runs.md` (new) | 79 | 0 |
| `task-cycle/skill/request_template.md` | 2 | 1 |

## Foundation entries

- WAY-441, new, at the end of the section "The work of a cycle's agents". Row 1 of *Settlements to
  record*. Mark: `the cycle's`, because it adds to the row a pair of examples and the exception of a
  directory as the smallest selection of tests (item 1 of *To do*).
  - English: before the final gate the agents of a cycle run on the computer only tests named by their
    file, the orchestrator orders all the tests in CI between slices and before the review of the
    whole change, and nobody waits during a slice for a long measurement that the next change does
    not need.
  - Polish: przed końcową bramką agenci cyklu puszczają na komputerze tylko testy wskazane z nazwy
    pliku, wszystkie testy zamawia w CI sesja prowadząca między kawałkami i przed przeglądem całości,
    a na długi pomiar, od którego nie zależy następna zmiana, nikt nie czeka w trakcie kawałka.
  - The added pair, word for word:

    > - complies: an executor runs the two test files that its slice changes and the one that its
    >   *Checks* names; after a merge of the target branch between two slices the orchestrator pushes the
    >   branch, starts the run of all the tests in CI and dispatches the next slice at once; an author
    >   whose change is ready names a measurement of 40 minutes in its report, and the orchestrator
    >   orders it; in the-way an author runs the tests of one directory, the smallest selection its rules
    >   give;
    > - violates: an executor runs every test of a directory by a pattern, because the ban names only the
    >   full tests; a reviewer lists each file of a directory in one command; the reviewer of a merge
    >   repeats all the tests on the cycle's own system; the review of the whole change starts while the
    >   run after the last slice still goes and its wait has not passed; an agent waits 40 minutes for a
    >   measurement and then goes on to a change that the result does not touch.

- WAY-160, WAY-255, WAY-136 and WAY-148 are unchanged, as the task asks.

## Checks

| Command | Exit code and result |
|---|---|
| `python -B elements/common/foundation_check.py` | 0, 0 errors |
| `python -B instruction-files/check_instructions.py` | 0, 0 error, 0 warn |
| `python -B agent-instructions/skill_entry_points.py` | 0, entry points are current |
| `python -B gate/run_tests.py task-cycle` | 0, 661 tests, 161 s |
| `python -B gate/run_tests.py elements/common` | 0, 329 tests, 205 s |
| `python -B gate/run_tests.py product-guidelines` | 0, 14 tests |
| `python -B gate/run_tests.py agent-instructions` | 0, 53 tests |
| `python -B gate/run_tests.py process-audit` | 0, 344 tests, 519 s |
| `python -B gate/run_tests.py gate` | 0, 37 tests |
| `python -B gate/run_tests.py instruction-files` | 0, 122 tests |
| `python -B gate/run_tests.py installation` | 0, 74 tests, 382 s |
| the dash command of `guidelines/prose.md` on the staged change | one line, the heading of WAY-441, whose form has the dash |

The directory `task-cycle` ran while I made the last two small edits of text in
`task-cycle/skill/SKILL.md` and `task-cycle/change/SKILL.md`. The other directories started after the
first of them. The foundation check ran on the commit. No test was written or changed: the change is
text that instructs agents. The full gate was not run, as the handoff says.

## Own-work check (WAY-164)

- Requirement most likely unmet: item 5, that an agent does not wait for a long measurement. Other
  sentences of the cycle could send such a report back.
- Check: I read each sentence of `task-cycle/skill/SKILL.md` that returns a report for repair and
  each that asks for a check with its exit code, and compared them with the new report item.
- Result: it failed once. Step 9, sub-step 3, returns a report that gives a check without an exit code,
  so a measurement named in *Checks* and left to the orchestrator would have come back. I added a
  sentence there, and one in `task-cycle/change/SKILL.md` that the rule also holds where *Checks*
  names the measurement.
- A script then searched the five changed files of `task-cycle/` that carry the rule for one phrase of
  each requirement, line breaks ignored: 0 missing.

The-way has no walk through a running product (WAY-437). No script that reads records changed.

## Parts and their checks

Every part of the binding sentences of WAY-441 is unchecked, and its *Verification* says so.

## Choices

1. The procedure stands in a new file, `task-cycle/skill/ordered_runs.md`, and step 9 of
   `task-cycle/skill/SKILL.md` keeps the rule and two pointers. The task names step 9 as the place.
   WAY-256 puts a fragment of several instructions that only one variant needs into a file beside the
   skill. Rejected: all of it in step 9, against WAY-256. Cost if wrong: moving text.
2. A measurement that misses a requirement and is read after the review of the whole change started
   is still fixed, and that fix gets a review of its own. The task gives no rule for this case: its
   sentence that a late result goes only into the record speaks of the test runs, which the final
   gate repeats, and no gate repeats a measurement. Every change needs a review (WAY-13). Rejected:
   the record alone, which hides an unmet requirement. Cost if wrong: one more fix round.
3. The fix after a red ordered run stands in *Events* and not in *Review rounds*, and its failures
   stand in the handoff and not in a findings file. WAY-438 looks for two turns in each fix round,
   and a round with one turn leaves the cost shares of the cycle unknown. Rejected: the first form of
   *Review rounds*. Cost if wrong: the audit does not count these fixes.
4. The class of model of that fix is the one "The end of a code review" gives for findings on the
   planned route. The task names no class. Rejected: a class of its own. Cost if wrong: one sentence.
5. An ordered run with no result is not put before the human as an unrun check, since the final gate
   runs the same tests. A measurement with no result is (item 4 of `request_template.md`).
6. A measurement left by a fix or a correction made after the review of the whole change is awaited
   before the review of that fix or correction. The task speaks of the review of the whole change
   only. Cost if wrong: one sentence.
7. A plan's *Checks* that names a directory outside the exception is reported as a mismatch, as the
   full suite already is.

## Problems observed

- Pushing during the work makes one existing recovery harder. "Design and execution choice" resets the
  task branch to its base when an agent returns an open design choice, also after slices were made. If
  the branch was pushed by then, the next push is rejected, and step 12 forbids a forced push. The
  task's *Context* covers only the reset to the base of a slice. I did not change the recovery. The
  same gap exists today for a correction on an open request.

## Reaches beyond the dispatch

- `foundations/decisions.md`: WAY-256 and WAY-265 (where a fragment of a skill stands), WAY-438 (what
  counts as a fix round), WAY-253, WAY-254 and WAY-439 (checks of the reviewer), WAY-16, WAY-63,
  WAY-233, WAY-243, WAY-437, WAY-440.
- `task-cycle/record_template.md`, `task-cycle/skill/request_template.md` (items 3 and 4, *Checks*),
  `task-cycle/skill/planning.md`, `correction.md`, `blocked_stop.md`, `long_checks.md`,
  `return_step.md`, `task-cycle/review/whole_change.md`, `task-cycle/review/fix.md`,
  `task-cycle/change/fix.md`, `task-cycle/change/slice.md`, a part of `task-cycle/plan/SKILL.md`: to
  find the places that state the same rules.
- `process-audit/record_items.py`, its opening: how the audit reads *Review rounds*.

## Other places that state what changed

- Searched, over the files git lists and with any whitespace between words: `full suite`, `whole
  suite`, `focused checks`, `focused tests`, `tests of the code`, `tests you wrote`, `directory of
  tests`, `test file`, `affected`, `measurement`, `wait for`, `before the review of the whole change`,
  `CI run`, `run in CI`.
- Changed: `task-cycle/record_template.md` (*Review rounds*, *Verification*) and
  `task-cycle/skill/request_template.md` (item 4).
- Named only: `task-cycle/plan/SKILL.md`, *Checks* of a slice, and `task-cycle/skill/planning.md`, the
  review of the plan, ask for focused checks and do not say that tests are named by file. The task
  keeps `task-cycle/plan/` and `planning.md` for another task. They do not contradict the rule.
- `agent-instructions/README.md` gives the directory as the way to run a part of the tests in the-way,
  which is the exception of WAY-441. It stays.
- Repeats of code: none.

## Working copies

`.runs/author/` held the index of decisions, the scripts of the edits and the logs of the tests. It
was removed. No worktree was made.

**Unread material:** `guidelines/coding.md` and `guidelines/testing.md`, which the handoff asks for
only where code or a test is touched: `testing.md` in part (its rules on mutation, flaky tests and the
recipes), `coding.md` not at all. Nothing else.

**Searches not found or unclear:** The task does not say what happens to a measurement that misses a
requirement when its result comes after the review of the whole change has started (choice 2).
