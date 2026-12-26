PASS f878a59a8cb3032d68b866738567798ec7582416

# Review of the return step

Range `3f191c558eb0554c8ee90a4d656a72f6a1ce6b0e..f878a59a8cb3032d68b866738567798ec7582416`, one
commit, two files: `foundations/decisions.md`, `process-audit/SKILL.md`.

## Critical

None.

## Important

None.

## Minor

1. `process-audit/SKILL.md:286-288` and `process-audit/SKILL.md:372-376`: the step attaches a reason
   to sentences that already hold several thoughts. The first now says how the command knows a
   series, which version that is, what it does not go by, and why. The second says what starts the
   window anew, which runs then count, that the date is irrelevant, and why. `guidelines/prose.md`,
   "One thought in a sentence" (WAY-433), reaches both, since the change alters them. Consequence:
   slower reading only; neither sentence can be read wrongly. A sentence of its own for each reason
   would do. Evidence: the added lines of the range.

## What was judged

- WAY-436, *Verification*: the added sentence is true. No test of `process-audit` has a line
  `decision:` that names WAY-436, and outside `docs/` only the entry itself and
  `process-audit/SKILL.md:291` name it. Each part of its two binding paragraphs is thus named as
  unchecked, and the pair of examples stands (WAY-419). The wording is the one other entries use.
  Binding sentences are unchanged by this range.
- Row 2 of *Settlements to record*: the reason added is true. `split_series` in
  `process-audit/version_analysis.py:730` runs over the versions in the order of their dates, so a
  cycle counted later on an earlier version can add a series before others and shift their numbers.
- Row 4: both reasons agree with the task's question "Co jest zmianą tego, co czynność robi" and
  its source. The rule itself is unchanged.
- Row 3: the range leaves `task-cycle/change/walkthrough.md` alone, as the author reports.
- The `awk` command and the scripts are not in the range. `task-cycle/cycle_stages.py` and
  `task-cycle/stage_transcripts.py` are not touched.
- No walk is due, and the range alters no script (WAY-437).

## Declined to judge

None.

## Checks

| Command or method | Exit | Result |
|---|---|---|
| `git rev-parse HEAD` | 0 | the head given |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests |
| `python -B task-cycle/test_private_paths_check.py` | 0 | 54 tests |
| `git diff --check` of the range | 0 | nothing |
| search of the added lines for an em or en dash | n/a | none |
| search outside `docs/` for `WAY-436`, "30 runs", "window anew", "begins at the same", "renumber" | n/a | no other place states what the range changed |

Not run: the whole gate, by the handoff; the tests of `process-audit`, since the range changes no
script and no test; the `awk` command, since the range does not change it.

No command ran longer than 15 minutes.

## Reaches beyond the dispatch

- `foundations/decisions.md`: WAY-419, whole except the end of its rationale, for the grade of an
  unchecked part; WAY-339, whole except the end of its rationale, for how series begin.
- `process-audit/version_analysis.py:640-830`, to verify the reason about the numbers of series.

## Working copies

None made.

## Unread material

Of the dispatch: none.

## Searches not found or unclear

none
