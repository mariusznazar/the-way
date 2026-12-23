# Foundation entries - report

Status: done with concerns

Commit: 2b7e1d7b on `task/audit-drop-two-measures` (`foundations/decisions.md`, `foundations/invariants.md`).

`elements/common/foundation_check.py --skip-test-citations`: 82 errors, none in `foundations/`; one `listed:` line, for `audit-series-script-paths`. It reports no limit of sentences or words. The errors are references to WAY-404 and WAY-405 and quotations of changed sentences in files of `process-audit/` and `task-cycle/`.

## Concerns for the orchestrator

1. `process-audit/test_series_summary.py` holds 13 errors of the check: quotations of WAY-339 ("Only the cost, the total time of a gate run", now "Only the cost and the context and cache measures") and of WAY-417 (the removed Q1 sentence). Slices 1 and 3 change the file, but their goals ask to requote `test_process_versions.py` alone. Slice 5 needs the check to pass, so give the lines of WAY-339 to Slice 1 and those of WAY-417 to Slice 3.
2. `process-audit/test_process_versions.py:2408` quotes the removed sentence of WAY-350. Slice 1 removes the comparison of gate times; its goal and its check name WAY-339 and WAY-417 only.
3. WAY-337 could not hold row 6 within 600 words. The turn-to-round sentence and row 6 stand in the new WAY-438, which stands for WAY-337 in Slice 6 (and in the *Read* lists of the later slices). Its Rationale and *Rejected* took the parts of WAY-337 that belonged to the tie.
4. The request names the invariant test: `audit-series-script-paths` now says that the paths are the script that measures the cost, its module and the script that counts the measures of context and cache use. The gate paths and the part `gate` left it. Slice 2 changes `process-audit/test_audit_series_scripts.py`.

## Entries

Plan rows are `Foundation entries, row <n>`, counted in the plan's table.

| Entry | Plan row | Mark | Meaning (English) | Znaczenie (polski) |
|---|---|---|---|---|
| WAY-337 changed | rows 2, 3, 4, 5, 7, 9 | rows 2-5, 7; the cycle's | Cost is the amount and two shares (fixes after a review, corrections after the human's remarks); a cost lacking a whole correction is incomplete; no mark of contradiction. | Koszt to kwota i dwa udziały (poprawki po recenzji i po uwagach człowieka); koszt bez całej poprawki jest niepełny; sprzeczności nikt nie oznacza. |
| WAY-438 new | row 6 | row 6; the cycle's | A turn is tied to a round by its findings file, then by a handoff, then by the round's report, the last two only where turns are lacking. | Turę wiąże z rundą plik uwag, a gdy tur brakuje, także plik zlecenia i raport rundy. |
| WAY-350 changed | row 1 | row 1; the cycle's | The cycle keeps recording the gate times; the audit neither reads nor compares them, and the comparison can come back. | Cykl dalej zapisuje czasy testów; audyt ich nie czyta i nie porównuje, a do porównania można wrócić. |
| WAY-339 changed | row 12 | the cycle's | Gate times no longer form a series; an incomplete cost enters no comparison. | Czasy testów nie tworzą już serii; koszt niepełny nie wchodzi do porównań. |
| WAY-416 changed | row 13 | the cycle's | The rules on `gate_times.md` and the item *Discarded attempt* are gone. | Znikają reguły o pliku z czasami testów i o punkcie o porzuconej próbie. |
| WAY-417 changed | row 14 | the cycle's | Only Q2 and Q3 are given; the median cost leaves out incomplete costs. | Zostają Q2 i Q3; mediana kosztu pomija koszty niepełne. |
| WAY-421 changed | row 15 | the cycle's (only *Rejected* changed) | The rejected way no longer says that the audit compares gate runs. | Odrzucony wariant nie mówi już, że audyt porównuje przebiegi testów. |
| WAY-404 withdrawn, successor WAY-337 | row 10 | the cycle's | No mark of contradiction; the round of a spec moved to WAY-337. | Nie ma oznaczenia sprzeczności; runda projektu przeszła do WAY-337. |
| WAY-405 withdrawn, no successor | row 11 | the cycle's | The reason of a discarded attempt has no fixed form. | Powód porzuconej próby nie ma stałej formy. |
| invariant `audit-series-script-paths` changed | row 16 | the cycle's | The paths that start a series are git-tracked files; the gate paths left. | Ścieżki zaczynające serię są plikami śledzonymi przez git; ścieżki testów znikają. |

Row 8 (`task-cycle/skill/correction.md`) is Slice 5's and was not written.

Choices made in writing:
- WAY-421's Verification is untouched, as only *Rejected* changed.
- WAY-339 states the exclusion of an incomplete cost with a pointer to WAY-337; the ways rejected for it stand in WAY-337 and WAY-417.
- The *Rejected* of the split into two shares and of the turn serving both kinds reads `unknown`: the sources of rows 3 and 7 keep no way.
- Plan choices 1, 2 and 4-6 are not written into entries. Choice 3 is only partly there ("beside a median it shows the number of cycles left out").

## Added pairs of examples, word for word

They stand in the appendix at the end of this report.

## Places outside the files of the entries that still state what was altered

- `process-audit/SKILL.md`: 57, 68-76, 141-143, 165-168, 210, 217-236, 255-309, 315-352, 411 (Slices 5, 7, 9).
- `process-audit/price_list.md`: 10; `process-audit/problem_register.md`: 77 (Slice 5).
- `process-audit/audit_count.py`: 76-108, 131-192, 209-305, 364-376, 889 (Slices 1-4, 7, 9).
- `process-audit/audit_report.py`: 60, 78, 179-214, 267-334, 392-409, 478-500 (Slices 1-3, 7).
- `process-audit/record_items.py`: 2-26, 50-62, 92-97, 144-146, 248-362 (Slice 4).
- `process-audit/record_reading.py`: 6, 43, 114-176, 202-224, 610-695, 793-794, 870-1057 (Slices 2, 4, 7).
- `process-audit/series_summary.py`: 4-43, 97-102, 126-130, 205-239, 320-389 (Slices 1, 3).
- `process-audit/version_analysis.py`: 4-12, 109-123, 619, 677-679, 771-780, 887-1052 (Slices 1-3).
- `task-cycle/gate_times.py`: 2 (Slice 2).
- `task-cycle/record_template.md`: 43-52, 74-99 (Slice 5).
- `task-cycle/review/SKILL.md`: 192-210; `task-cycle/skill/SKILL.md`: 205-211, 385, 392; `task-cycle/skill/correction.md`: 57; `task-cycle/skill/reserved_return.md`: 35-36 (Slice 5).

No place outside the files that the plan's slices change was found. `guidelines/testing.md:127-145` names WAY-350 for the registry of running gates, which still stands.

## Unread material

- The entries named by `elements/decisions/examples.md` and `elements/invariants/examples.md` (WAY-03 and six invariants).
- WAY-03, WAY-114, WAY-134, WAY-330 and WAY-344 whole.
- The invariant `audit-count-refuses-record-links`.
- The part map outside the entries task-cycle, foundation-review, process-audit and the head of gate.
- The glossary: searched for the words of the entries, not read whole.

## Searches not found or unclear

None.

## Working copies

Scripts for the edit and the output of the check stood in `.runs/foundation/` of the task's worktree and were removed.

## Appendix: the pairs of examples as committed

### WAY-337

```markdown
  - complies: the cost of a cycle is shown as an amount at the prices of one dated list with the two
    shares of it; the fix of a red CI counts in the share after a review; a cycle whose record names
    a correction's file of remarks in no round gets an unknown share after the human's remarks and
    keeps the share after a review; the reviewer grades a finding and adds no mark about the
    settlements; the fix of a spec whose review failed counts in the share after a review; a
    correction given as `target-branch · none` alone marks no cost as incomplete;
  - violates: the cost is a sum of tokens of every kind and model; the cost is divided by the lines
    a cycle changed; a record that names a fix round in any form gets a share of `0.0%`; a median of
    the cost holds an amount that lacks a whole correction; a turn that serves a round of each kind
    counts in both shares; the round of a spec is left out of the fix rounds; a cost is marked as
    incomplete although the report of the stages does not give the files that the turns were given;
    the reviewer marks a finding as a contradiction, or the audit counts the cycles that had one.
```

### WAY-438

```markdown
  - complies: the share counts once each turn whose message named a findings file of a round the
    record names; a round that one turn points to gains the turn whose handoff file names its
    findings file; a record that tells its rounds in prose, without their findings files, leaves the
    shares unknown; a findings file named only in a further line of a round's sub-item belongs to
    that round; a round that one turn points to gains a later turn whose message names the round's
    report and no findings file;
  - violates: a turn is put in a fix round by the words in the name of a report or of an agent; the
    handoff rule adds a turn to a round that two turns already point to; the message that resumes
    the agent of a fix names its findings file only inside its handoff; a findings file that stands
    in the text of a sub-item counts as one the record does not name; a later turn whose message
    names the human's remarks is tied to a round by that round's report.
```

### WAY-350

```markdown
  - complies: a run of the gate records how many other runs went beside it; the cycle keeps the
    times in its record; the audit counts its result without opening them;
  - violates: the audit lists the runs of the gate or takes a median of their times; the cycle stops
    recording the times; the count of other runs is taken for the load of the machine as a whole.
```

### WAY-339

```markdown
  - complies: a later change that adds one more measure of context or cache use adds it to the
    script and the file of those measures, and the stage report keeps the columns it has; the file
    of those measures gives for the reviewer of the whole change the bytes of the decision log that
    entered its context and in how many reads, and the bytes and reads of the index of decisions it
    wrote, beside its other figures; a comparison before and after a fix takes no amount from a
    cycle whose cost is incomplete;
  - violates: a change adds to the stage report a column of a measure of context or cache use other
    than the tokens written to the cache by lifetime that the cost is priced from; the script of
    those measures writes its numbers into the stage report; the script that measures the cost takes
    the tokens written to the cache from the file of the measures, or the script of the measures
    takes them from the stage report; the bytes of the decision log are counted once for the whole
    cycle and not for each agent, or the reads of the index of decisions are left out of them; a
    comparison sets an incomplete amount against whole ones.
```

### WAY-417

```markdown
  - complies: the median cost of a version is taken over its cycles whose cost is whole, and the
    number left out stands beside it;
  - violates: a marked amount enters the median of a group or decides its answer Q3.
```

## Full run of the foundation check

- Command: `python -B elements/common/foundation_check.py`, from the worktree root, at commit 2b7e1d7b.
- Exit code: 1.
- Errors: 82.
