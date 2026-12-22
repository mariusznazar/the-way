PASS 6814a8fb04bb96554559dfa7c7dc234265c6b827

# Review of the fix: range `1c8a770d..6814a8fb`

## Findings of the findings file

1. **Important, `remarks_check.py --apply` misses an item that stands in the opening line: fixed.** `held_remarks` (`task-cycle/remarks_check.py:356-365`) takes the opening words and a lone `none` out of the searched text. The probe of the first review now adds every item in the first run and 0 in the second, for all three inputs. The new test `test_the_opening_words_and_a_lone_none_hold_no_item` fails on the script of `1c8a770d` in its three subtests and passes on the head. My random trial found no record that a second run changed.
2. **Minor, two texts gave the count as the only condition of the reminder: fixed.** `README.md:142-144` and `foundation-review/SKILL.md:26-28` now name the open line in the backlog. The fix found the same omission in the docstring of `task-cycle/review_reminder.py` and corrected it, which WAY-420 asks for.

The author contests neither finding.

## New findings in the fix diff

- Critical: none
- Important: none
- Minor: none

No code exists only to make a test pass: `held_remarks` names no input of a test. The functions that the audit imports are untouched.

## Declined to judge

- An item whose words stand inside another remark still counts as held, such as `no` in "cannot" of a remark of the orchestrator, so a very short item can be missed there. The rule is older than this task and lies outside the fix diff. It gives the same result in each run, and the author names it among the choices of the fix report. It goes beyond the task.

## Checks

| Command or method | Exit | Result |
|---|---|---|
| `python -B .runs/task-cycles/slim-cycle-instructions/reports/review-whole-probe.py` | 0 | the fault is gone |
| the tests of the head beside the script of `1c8a770d` | 1 | 77 tests, failures=3, all of the new test |
| `python -B task-cycle/test_remarks_check.py` | 0 | 77 tests, OK |
| random trial of 1200 records with short items and six forms of the remarks: `--apply` twice, then the listing | 0 | 0 bad |
| `python -B task-cycle/test_review_reminder.py` | 0 | OK |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `python -B instruction-files/check_instructions.py` | 0 | 0 error, 0 warn, 6 info |
| `python -B agent-instructions/test_size_invariant.py` | 0 | OK |
| `git grep` outside `docs/` for the other texts on the reminder | - | no other text gives the count as the only condition |

Not run: the whole gate, as the handoff orders; `ruff`, which I did not install; the author's comparison of both versions over the 150 records of the history. The last two stand on the author's report. No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- The opening of WAY-24 in `foundations/decisions.md`, to see whether its sentence on the reminder went false. It did not.

## Working copies

`.runs/review-whole/` of the worktree held the script of `1c8a770d` with its tests, the random trial and the outputs. It is removed.

## Unread material

none

## Searches not found or unclear

none
