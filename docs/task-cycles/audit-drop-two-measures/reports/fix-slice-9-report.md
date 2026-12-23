# Fix of the findings of the review of slice 9

**Status:** done

## Commit and files

`e1504495` Look in a handoff only for findings files and the human's remarks

| File | Added | Removed |
|---|---|---|
| `foundations/decisions.md` (WAY-438) | 5 | 4 |
| `process-audit/record_reading.py` | 11 | 4 |
| `process-audit/test_audit_count.py` | 38 | 0 |
| `process-audit/audit_count.py` (head) | 6 | 4 |
| `process-audit/audit_report.py` (text of *Cost*) | 2 | 1 |
| `process-audit/SKILL.md` | 3 | 2 |

`task-cycle/cycle_stages.py` and `task-cycle/stage_transcripts.py` are not changed.

## Findings

**I-1: fixed**, as the decision of the orchestrator gives. `tie_by_handoff` now looks in a handoff only
for the files of a lacking round that have `findings` in their name and for the human's remarks. A
file of another name that opens a sub-item, such as the report of the review that raised the findings,
counts in no handoff. The naming of a file in the message of a turn (the first rule) and the third
rule are unchanged. On the real records `sciany-drabiny` no longer gains a share.

Tests, both in `Cost` of `test_audit_count.py`, with `decision:` lines for WAY-438:

- `test_a_handoff_ties_no_turn_by_a_file_that_only_opens_a_round`: a round opened by a report, with
  one turn by its message and two handoffs naming the report. Both shares stay unknown.
- `test_a_handoff_ties_a_turn_by_the_findings_file_in_the_text_of_such_a_round`: the same round with a
  findings file in its text, named by the handoff of the fix's review. 28.9%, and the review that
  raised the findings is not counted.

## Checks

Failing run first, without the fix (output in `fix-slice-9-red.log`):

- `python -B -m unittest test_audit_count.Cost.test_a_handoff_ties_no_turn_by_a_file_that_only_opens_a_round test_audit_count.Cost.test_a_handoff_ties_a_turn_by_the_findings_file_in_the_text_of_such_a_round`
  (in `process-audit/`): exit 1, 2 failures, each with `73.3%` where the test expects `unknown` and
  `28.9%`.

After the fix, on the committed content:

| Command | Exit | Result |
|---|---|---|
| `python -B process-audit/test_audit_count.py` | 0 | 212 tests, 367 s |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py` | 0 | 52 tests, 200 s |
| `python -B process-audit/test_series_summary.py` | 0 | 46 tests |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `python -B agent-instructions/test_size_invariant.py` | 0 | |
| `ruff check process-audit` (venv from `requirements-quality.txt`) | 0 | |
| `ruff format --check process-audit` | 0 | 15 files |

The product's gate was not run, as the handoff gives.

## Comparison on real records

The-way has no walk. The run on real records is this comparison (WAY-437), made with the two scripts
beside the report of slice 9 (`executor-9-compare.py`, `executor-9-analyse.py`); its output is
`fix-slice-9-analysis.txt`. The base was a worktree of `d4770acb`. Each run took a copy of the
locations file with the key `the-way` / `audit_results` pointed into `.runs/executor-9/`, and both
ended with exit 0 over 317 cycles.

- Gains: exactly the eight the task names, `spotkanie-rzemieslnika` after a review alone. No other.
- Sums: 114 shares known at the base, none lost, no difference above 1E-26 (108 exactly equal); 18
  cycles with the share after a review alone.
- Marked incomplete: exactly `wiedza` and `odrzucony-zapis-bez-utraty`.
- No cost differs from the base.

## Own-work check

The requirement most likely unmet: the limit must keep the tie by the human's remarks, the other half
of the decision. Check: I removed `or is_remarks_file(path)` from the filter for a moment and ran
`test_a_turn_tied_to_a_correction_by_its_handoff_counts_after_the_remarks`: exit 1, both shares
`unknown` where it expects `25.0%` and `50.0%`. The code was restored from a copy, and the full run of
212 tests above is on the restored file.

## Choices

- WAY-438 and the texts say "the file of the human's remarks that opens its sub-item": a round holds
  such a file only where the sub-item opens with it. Rejected: "the human's remarks" alone, which reads
  as any file of remarks. Cost if wrong: a few words.
- The new tests stand in `test_audit_count.py` beside the other tests of the second rule. No existing
  test or expected value changed.

## Other places that state what changed

Searched the tracked files outside `docs/task-cycles` for "handoff names", "handoff file names",
"whose handoff", "handoff rule" and "by its handoff" (any whitespace between the words), tests left out
of the printed hits, and read the hits on the second rule.

Changed: WAY-438 in `foundations/decisions.md`; the head of `process-audit/audit_count.py`;
`process-audit/SKILL.md`; the text of *Cost* in `process-audit/audit_report.py`; the docstring of
`tie_by_handoff`.

Left as they are, since they stay true: the *Verification* example of WAY-438 ("a round that one turn
points to gains the turn whose handoff file names its findings file"); the sentences of WAY-337 and of
`record_reading.py` on the incomplete cost, which is another rule about handoffs.

## Defects left uncorrected

- `foundations/decisions.md`, *Verification* of WAY-438: "No invariant and no test checks any part of
  this decision." Tests of slice 6 and of this fix carry `decision:` lines for its sentences.
- `foundations/decisions.md`, *Verification* of WAY-337 (line 9650), WAY-339 (about line 9752) and
  WAY-417 (about line 9983): each says that no test checks a part that tests now check (named in the
  report of slice 9).
- `process-audit/audit_count.py`, the sentence of the first rule in the head: it calls the file a
  sub-item opens with a findings file of the round, while WAY-438 calls a findings file only a file
  with `findings` in its name. The code counts a message that names the opening file, whatever its
  name, as before this cycle.

## Reaches beyond the dispatch

- `process-audit/record_items.py`, `is_findings_file`, `is_remarks_file`, `is_handoff_file`: the tests
  of a name that the filter uses.
- `process-audit/audit_report.py`: its text of *Cost* states the rule.

## Working copies

All stood in `.runs/executor-9/` of the worktree: the venv, the worktree `base` of `d4770acb`, two
copies of the locations file, two directories of results, the scripts, logs and a copy of
`record_reading.py` for the own-work check. The worktree was removed with `git worktree remove --force`
and `git worktree prune`, then the directory. Nothing remains.

## Unread material

The findings file and `task-cycle/change/fix.md` were read whole. Read in part, by search and the
passages around each place: `record_reading.py`, `test_audit_count.py`, `audit_count.py`,
`audit_report.py`, `SKILL.md` (read whole for slice 9) and `foundations/decisions.md` (WAY-438 whole).
The reviewer's probe `review-slice-9-probe-sciany.py` was not read or run; the comparison shows the
case on the real record.

## Searches not found or unclear

none
