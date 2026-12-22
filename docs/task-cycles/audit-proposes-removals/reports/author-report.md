# Report - the one author

**Status:** done

## Files and commits

Range `a093617b..826cf35a`:

- `6a29b85c` Record that the audit proposes activities of the cycle to remove
- `826cf35a` Propose activities of the cycle to remove in the audit session

| File | Added | Removed |
|---|---|---|
| `process-audit/SKILL.md` | 99 | 39 |
| `foundations/decisions.md` | 64 | 5 |
| `process-audit/audit_count.py` (docstring alone) | 4 | 3 |
| `process-audit/test_process_versions.py` (lines `decision:` alone) | 9 | 9 |
| `process-audit/test_series_summary.py` (a line `decision:` alone) | 1 | 1 |
| `README.md` | 2 | 1 |
| `.claude/skills/the-way-audit-process/SKILL.md`, generated | 1 | 1 |
| `.agents/skills/the-way-audit-process/SKILL.md`, generated | 1 | 1 |

## Foundation entries

- **WAY-435** (new), rows 1 and 2, marked `the cycle's`: it carries a pair of examples, the
  definition of an activity (point 1 of *To do*) and the relation to WAY-330, which the rows do not give.
  - EN: At each run the audit proposes to the human at most three activities of the cycle for removal,
    only ones that leave their own result in the record and whose error would show elsewhere; it reads
    the results from the records and the register, and neither the cycle nor the counting script gains
    anything for it.
  - PL: Audyt przy każdym przebiegu proponuje najwyżej trzy czynności cyklu do usunięcia, tylko takie,
    które same zostawiają wynik w zapisie i których błąd byłoby widać gdzie indziej; wynik czyta z
    zapisów cykli i z rejestru, a cykl i skrypt liczący nic w tym celu nie dostają.
  - Added pair: "complies: the session of the audit proposes to remove a check that found nothing in its
    last runs and whose error the review of the change would show, and names the cycles it read this
    from; the session proposes nothing, since no activity fits; violates: the session proposes to remove
    a safeguard whose error would return with no sign; a change adds to the cycle's record a field that
    only says what an activity gave, or adds to the count of the audit a table of activities."
- **WAY-339** (changed), marked `the cycle's`: the sentence "The audit shows each series as an image of
  all its cycles" now reads "The count gives each series as an image of all its cycles".
  - EN: The count still gives every series; the sentence no longer binds the session.
  - PL: Liczenie dalej daje każdą serię; zdanie nie wiąże już sesji audytu.
- **WAY-436** (new), marked `the cycle's`: what the session shows. Written into WAY-339 first, it took
  that entry to 626 words against the limit of 600 (`foundation_check.py`, exit 1), so it is split off,
  as `foundation_step.md` gives (WAY-05).
  - EN: The session shows the series that got a cycle since the earlier audit and names the others in one
    sentence.
  - PL: Sesja audytu pokazuje serie, które dostały cykl od poprzedniego audytu, a pozostałe nazywa jednym
    zdaniem.
  - Added pair: "complies: the count gives every series, and the session shows the two that got a cycle
    since the earlier audit and names the rest in one sentence; violates: the session goes through every
    series of the count, those with no new cycle included; the count leaves out a series because it got
    no new cycle."
- The sentence under `## Process audit` of the log now also names the proposals to remove.
- Rows 3-6 stand in `process-audit/SKILL.md`: row 3 in point 5 of step 3 (*Which activity to propose*,
  *What the audit cannot judge*); row 4 there and in *What came of earlier answers*, and in step 4;
  row 5 in step 2 and point 4; row 6 in point 5.
- The part map entry `process-audit` still holds. No invariant, glossary term or environment fact
  changed.

**Tests whose line `decision:` changed (WAY-03):** ten lines that quote WAY-339, nine in
`process-audit/test_process_versions.py` and one in `process-audit/test_series_summary.py`. No assertion
changed: the tests check the count, which the new wording names.

## Checks

| Command | Exit code and result |
|---|---|
| `python -B gate/run_tests.py process-audit` | 0, 386 tests, 15 min 10 s |
| `python -B gate/run_tests.py agent-instructions` | 0, 53 tests |
| `python -B gate/run_tests.py elements/common` | 0, 329 tests, 5 min 20 s |
| `python -B elements/common/foundation_check.py`, before the split of WAY-436 | 1, WAY-339 has 626 words |
| the same, on `826cf35a` | 0, `0 errors` |
| `python -B agent-instructions/skill_entry_points.py --write` | 0; wrote the two entry points, then `entry points are current` |
| the command for dashes of `guidelines/prose.md` | lists two decision headings (a form) and two lines of a sentence that was only wrapped anew |

- Long check: `process-audit` took over 15 minutes. I saw nothing of whether one directory can run in
  parallel; `--jobs` changes nothing for a single directory, by the runner's docstring.
- An earlier run of the same three directories was stopped by me after about 10 minutes, with no result,
  because the files were about to change. The run in the table started after the last change of the
  Python files. Later only the body of `process-audit/SKILL.md` changed, before `agent-instructions` ran,
  and the commits were made while `process-audit` ran.
- Not run: the full gate, as the handoff says. No linter by hand: `ruff` is not installed as a command.
- No test was written: the change is text that instructs agents (WAY-401).

## Own-work check

Requirement: point 8, a session can pick the series and their parts from the count and read little of it.
Check: `python -B author-probe.py` (beside this report) follows steps 2 and 3 of the skill on the counts of
2026-12-12 and 2026-12-19. It found 13 new cycles, as the task says, 6 newly fixed issues and 12 series
with a new cycle. Those series whole have 446 thousand characters of 1163; the three parts that point 4
names have 54 thousand. My first wording limited only which parts are shown, so I changed it to limit what
is read too. All 13 new records opened at the path and copy the skill names and hold *Strongest class*.
Not checked: a session that chooses activities by point 5.

The change alters no behaviour a user sees in the running product: it changes instructions of agents,
decisions and comments.

## Reaches beyond the dispatch

- `process-audit/audit_report.py`: which sections and columns the count writes, to define a new cycle.
- The counts and the headings of the newest note under the key `audit_results`: for the own-work check.
- WAY-03, WAY-10, WAY-29, WAY-95, WAY-100, WAY-102, WAY-130, WAY-131, WAY-404, WAY-405, WAY-416 and
  WAY-430 to WAY-434: the search of the foundation and the form of the entries.
- `guidelines/coding.md` and `guidelines/testing.md`: read after the edits of the docstring and the
  lines `decision:`; nothing in them called for a change.
- The record of the cycle `prose-guidelines` in git history: how the fields of a record look.

## Other places that state what changed

Searched with whitespace-tolerant patterns over the files git lists: `each series`, `every series`,
`image of all`, `audit shows`, `session of the audit`, `weekly session`, `count-latest`, `what still
waits`, `how often ... issue`, `propose ... remov`, `removal`, `false alarm`, `activity`.

- `process-audit/audit_count.py`, docstring: said that the session of the audit does not open the records
  of cycles. Changed. *Out of scope* names a change of the counting script; this is its description only,
  which would have turned false.
- The ten lines `decision:` and the clause `tests:` of WAY-339: changed.
- `README.md`, the line of `process-audit/`: changed.
- `foundations/part_map.md`, `process-audit/problem_register.md`, WAY-120: still true, left.
- No code was taken over.

## Unread material

- `process-audit/SKILL.md`, `elements/decisions/template.md` and the other files the handoff names: none
  unread.

## Searches not found or unclear

none

## Choices

- A cycle is new where the count of the earlier audit lacks its *Record*; an issue is newly fixed where
  that count lacks it. Rejected: by date, since a copy can be committed before an audit and counted after
  it. Cost if wrong: one sentence of step 2. Weak point: where the earlier session ended before point 4,
  its series are not shown by the next one unless its note names them under *Not reached*.
- An activity whose removal the human accepted and which still stands is not proposed again, and is no
  "elsewhere" for another. The task says "already removed"; rejected as leaving the wait for the task open.
  Cost if wrong: two clauses.
- Whether an error came back after a removal is read by the version of the cycle, as the skill's own rule
  for fixes gives. Rejected: by date. Cost if wrong: one sentence.
- A repeated line of the records is quoted once with its cycles. Rejected: up to 30 equal lines for each
  activity. Cost if wrong: one sentence.
- A run whose result the record does not give is not counted. Rejected: counted as "gave nothing", which
  would read `unknown` as zero. Cost if wrong: one sentence.
- "None" asks the human nothing, so the general rule of an open question holds for points 1-4.

## Working copies

`.runs/author/` held scripts of my edits, an index of decisions, a copy of the log at the base and the
outputs of the tests. Removed; the probe is kept beside this report as `author-probe.py`. No worktree or
clone was made.
