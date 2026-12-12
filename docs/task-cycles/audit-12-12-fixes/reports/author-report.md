# Report of the one author — audit-12-12-fixes

**Status:** done

All nine points of *To do* are made. The return step is not taken: the handoff says to return before
review.

## Files and commits

Base `c81d2fa3`, branch `task/audit-12-12-fixes`.

- `1982c00a` — Read an empty gate times file and one slice returned too large, and show the mechanism
  measures apart for each repository (`process-audit`, `foundations/decisions.md`).
- `5306a5fd` — State how several slices returned too large are written, that a fix repeats no walk
  and which links leave a planned entry unmarked (`task-cycle`).

| File | Added | Removed | Point of *To do* |
|---|---|---|---|
| `process-audit/record_reading.py` | 27 | 13 | 1, 3 |
| `process-audit/audit_count.py` (description only) | 39 | 28 | 1, 3, 6 |
| `process-audit/SKILL.md` | 38 | 25 | 2, 6 |
| `process-audit/series_summary.py` | 48 | 42 | 6 |
| `process-audit/version_analysis.py` | 82 | 58 | 6 |
| `process-audit/audit_report.py` | 31 | 11 | 6 |
| `foundations/decisions.md` (WAY-339, WAY-416) | 46 | 18 | 7, 8 |
| `task-cycle/record_template.md` | 7 | 2 | 4 |
| `task-cycle/change/fix.md` | 4 | 2 | 5 |
| `task-cycle/change/SKILL.md` | 1 | 1 | 5 (its list of what `fix.md` holds) |
| `task-cycle/skill/foundation_step.md` | 4 | 3 | 9 |
| `process-audit/test_audit_count.py` | 42 | 5 | 1 |
| `process-audit/test_record_reading.py` (new) | 72 | 0 | 3 |
| `process-audit/test_series_summary.py` | 97 | 25 | 6 |
| `process-audit/test_process_versions.py` | 130 | 57 | 6 |

## Foundation entries written

Both were written by `elements/decisions/skill/SKILL.md`. No pair of examples was added.

- **WAY-416** — `row 1`.
  - EN: The audit count reads a gate times file of zero bytes as a copy without the file, with its
    runs unknown for the stated reason that it is empty and no error, while a file that holds any
    byte and no table is still a missing field.
  - PL: Liczenie audytu czyta plik czasów bramki o zerowej liczbie bajtów jak kopię bez tego pliku
    (przebiegi nieznane z powodem, że plik jest pusty, bez błędu), a plik z jakąkolwiek zawartością
    bez tabeli dalej daje błąd.
- **WAY-339** — `row 4`.
  - EN: The audit shows the measures of context and cache use apart for each repository, as it does
    the cost and the total gate time, so that no median joins two products.
  - PL: Audyt pokazuje miary kontekstu i cache osobno dla każdego repozytorium, tak jak koszt i
    łączny czas bramki, więc żadna mediana nie łączy dwóch produktów.

Rows written outside the decision log, with no entry: row 2 in `task-cycle/record_template.md`,
row 3 in `task-cycle/change/fix.md`, row 5 in `task-cycle/skill/foundation_step.md`.

`python -B elements/common/foundation_check.py`: exit 0, 0 errors (after the trim named under
*Choices*; the first run exit 1, "`WAY-339` ... binding sentences have 608 words in all (at most
600)").

## Tests that hold a sentence of a decision and were changed (WAY-03: the request names them)

The cause of each changed expectation is the requirement, never the data.

- `test_audit_count.py`: `test_an_empty_gate_file_is_a_missing_field_and_not_an_empty_list_of_runs`
  is replaced by `test_a_gate_file_of_no_byte_is_read_as_a_copy_without_it_and_says_it_is_empty`
  (exit 1 and `Error:` became exit 0 and a reason; To do 1, answers A1 and 1, row 1). New:
  `test_a_gate_file_that_holds_a_byte_and_no_table_is_still_a_missing_field` (holds WAY-416),
  `test_an_empty_gate_file_of_a_cycle_that_changed_the_gate_says_the_tool_changed`.
- `test_series_summary.py` and `test_process_versions.py`: the expected rows of the mechanism
  measures gained the repository as their first cell, and the names of their unknown values the
  repository (To do 6, row 4). Every line `decision: WAY-339 "Only the cost and the total time..."`
  now quotes "Only the cost, the total time of a gate run", since the sentence changed.
- No invariant test changed.

## Checks

Runs written first, failing for the expected reason:

| Command | Result |
|---|---|
| `python -B -m unittest discover -s process-audit -p "test_series_summary.py"` | failed: 4 failures, 7 errors (rows with no repository) |
| `python -B -m unittest discover -s process-audit -p "test_process_versions.py"` | 68 tests, 12 failures (version rows and headers; the image and comparison cases already passed, `series_summary.py` being changed before this run) |
| `python -B -m unittest discover -s process-audit -p "test_record_reading.py"` | 6 tests, 3 failures (one slice beside the colon read as unknown) |
| `python -B -m unittest test_audit_count.GateRunsMeasures` (in `process-audit/`) | 24 tests, 1 failure (the empty file gave the `Error:` line) |

The white-space, byte order mark and changed-tool cases of the empty gate file passed before the
code: they guard behaviour that already held.

Runs after the change:

| Command | Result |
|---|---|
| `python -B gate/run_tests.py process-audit` | exit 0, 386 tests, OK, 650 s, on the tree that was then committed |
| `python -B -m unittest discover -s agent-instructions -p "test_*invariant*.py"` (lint, format, size, scripts) | 22 tests, OK; the first run had 1 failure (two test files not as the formatter leaves them), mended with `ruff format` |
| `python -B -m unittest discover -s elements/part-map -p "test_*.py"` | 40 tests, OK |
| `python -B -m unittest discover -s agent-instructions -p "test_*.py"` | 53 tests, OK |
| `python -B gate/run_tests.py task-cycle` | exit 0, 642 tests, 2 skipped (POSIX only) |
| `python -B -m unittest discover -s elements/common -p "test_*.py"` | 317 tests, OK |

Not run: the whole gate (the handoff leaves it to the orchestrator or CI). No command ran longer
than 15 minutes.

## Own-work check (WAY-164)

- Requirement most likely unmet: point 6, that all the tables of the mechanism measures carry the
  repository consistently, in the image, the comparison and the rows per version, on a real history
  and not only on built cycles.
- Check: a script ran the whole count on the history of this checkout under two repository keys,
  with a register holding one fixed issue, and compared the cell count of every row with its header
  (`python -B .runs/author/real_history.py`, a script of my working directory, since removed;
  it showed no finding).
- Result: exit 0; 137 cycles per key, no read error; 148 tables, 0 rows of another width; 7 series
  of mechanism measures with rows of both keys; the comparison rows open with the repository;
  0 missing fields.
- Second check: the same count on the same history with the code of `c81d2fa3`, extracted into
  the working directory. The two results differ only in *Measure versions* (its opening text and
  the mechanism series) and in 93 lines of *Unknown values*, every one of them a line of the
  mechanism measures; *Cycles*, *Cost*, *Process versions*, the gate times and *Gate runs* are
  the same.

## Walk through the running product (WAY-406)

The change alters what a command in a terminal gives. The-way's foundation settles no way to a
running product of its own, so **the walk was not performed**; the cases stand for a check by hand.

| Case | By what | Verdict |
|---|---|---|
| The next weekly count on the real repositories ends with exit 0 where loop2's empty gate file was its only error, and *Unknown values* says the file is empty | `python -B process-audit/audit_count.py` in a terminal | unchecked: no way settled |
| The three loop2 records that write the slice on the field's line give a known Q2, the one that names two pieces on one line counting one | the *Process versions* section of the count file | unchecked: no way settled |
| The mechanism tables of a real two-product count show a median for each product | the *Measure versions* section of the count file | unchecked: no way settled |
| side observation | — | unchecked: no walk |

What I did not check: the history of any product repository (outside my boundary), the run of the
audit skill with a human, and how readable the longer mechanism tables are to the one who reads them.

## Choices

| Choice | Rejected | Cost if wrong |
|---|---|---|
| An empty gate file is told in `read_optional` by the size git gives and comes back as text `""` with a reason, so the copy still "holds" it and a cycle that changed the gate tool keeps the reason "changed the tool" (*Context* A1) | returning no text (the file drops from `held`, the changed-tool reason is lost); deciding by the decoded text (a file of the byte order mark alone would count as empty) | local to two functions |
| The rule "a comparison of the mechanism measures needs a value on either side" applies to each repository | applied to the whole group, which gives a repository with no value 15 pairs of `0` and `unknown` | rows absent or present in one table |
| The image of the mechanism measures has rows for every repository with cycles in the series, those with no value included, as the image of the cost does | only repositories with a value | a few `unknown` rows |
| Unknown-value names of the mechanism rows carry `repository <key>`, as those of the cost do | one name for both repositories, which would mix their reasons | wording |
| WAY-339: the rewritten sentence reads "the total time of a gate run", "wherever shown", "no median of them", to stay within 600 words | trimming another sentence of the entry, which is outside what the row changes | wording |
| WAY-339's binding sentence does not say separately that a fall is set against the same repository; *Verification* and the tests say it, as for the Q3 of the cost | one more clause, which does not fit the limit | the review may ask for it in the sentence |
| `fix.md`: the sentence is a bullet of *Read*; the file's opening line and the list in `change/SKILL.md` name it | a section of its own | wording |
| A new file `test_record_reading.py` for the unit cases of the field | cases through the whole count, which need git for a rule over lines | one more test file |

## Concerns and problems observed

- The binding sentences of WAY-339 now hold exactly 600 words of the 600 allowed (608 before a cut
  of 8): the next change that adds to them has no room and will have to rebuild the entry.
- I ran the pinned Ruff from `.runs/quality-venv` of the main checkout, where the linter test looks
  for it (Ruff is not on the path); it read and wrote only files of this worktree. I used
  `ruff format` to lay out the two test files the formatter invariant named.
- Before editing them I had not read two short spans of the test files I changed: lines 62-75 of
  `test_audit_count.py` and the class `CostFalls` of `test_process_versions.py` (neither is among
  the lines I edited).

## Reaches beyond the dispatch

- The files of the decision skill and what its step 1 gives (templates, rules, way of working,
  example WAY-03, glossary, the index of decisions by parts and the section *Process audit*) — to
  write the two entries, as the handoff says.
- WAY-30, WAY-33, WAY-404 — the rules on changing a decision and on the entries that derive from
  WAY-339; WAY-385 — the size thresholds before adding to `version_analysis.py`.
- `invariants.md`, `audit-count-refuses-record-links` — the trust boundary of the reading.
- `task-cycle/skill/SKILL.md` lines 425-450 — where the too-large field is written.
- `task-cycle/change/walkthrough.md` (the method names it) and `ui_check.md` (task point 5 takes its
  sentence as the pattern).

## Working copies

`.runs/author/` under the worktree (the index of decisions, one-off edit scripts, the script,
registers and results of the own-work check, the `process-audit` and `task-cycle` files of
`c81d2fa3` extracted for its second part, logs of test runs): removed. No worktree or clone was
made.

## Other places that state what changed

Searched with `git ls-files -z | xargs -0 rg -U` and `rg`: `gate_times.md`, "missing field", "reads
neither none nor", "sub-item per slice", "Slices returned too large", "link written", "into its
*Relations*", "does not repeat the walk", "report no walk", "`fix.md`, for", "apart for each
repository", "stand apart", "stay common", "median over both", "no median joins", "mechanism",
"image of a series", "in one row"; in the foundation also "median", "context and cache", "walk",
"empty file", "zero bytes".

- Changed: every place listed in the table of files above; in particular the descriptions of
  `audit_count.py`, `series_summary.py`, `version_analysis.py`, the text the result itself prints
  (`audit_report.py`), steps 2 and 3 of the audit skill, and the list of `change/SKILL.md`.
- Found and left as they are, since they still hold: WAY-417, WAY-404, WAY-344, WAY-406,
  `walkthrough.md`, the invariant `audit-series-script-paths`.
- Named only: none.

## Unread material

none

## Searches not found or unclear

- A way to the running product settled for the-way itself: looked for in `foundations/decisions.md`,
  `guidelines/`, `AGENTS.md` and `agent-instructions/README.md`, none found.
