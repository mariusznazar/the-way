# Findings of the review of the whole change

Blocking findings: none. The Minor findings within the task, in the reviewer's words:

### Minor

1. `process-audit/SKILL.md`, step 3, point 4, the `awk` command (`key = series`) - within the task,
   mandated by its item 2. The key of a comparison holds the number of the series. The number is a
   position (`enumerate` in `process-audit/audit_report.py:228` and `:292`), and `split_series` in
   `process-audit/version_analysis.py` cuts the versions in the order of their dates, so a cycle that
   is counted later but ran on an older version can add a series before others and renumber them.
   Each old comparison of a renumbered series is then listed as new. The replaced sentence looked
   for "the series of the same kind that begins at the same version", which does not move.
   Evidence: `reports/review-whole-probe.md`; on a copy of the count of 2026-12-26 with only the
   number of one cost series changed, the command printed 13 rows where nothing was new.
   Why Minor: across all the saved counts no series changed its start under its number, and no
   comparison stands in two series of one kind, so today the fault can only add rows, whose heading
   names the series, and cannot hide a new one.
2. `task-cycle/change/walkthrough.md:21`, `process-audit/record_reading.py:7` and
   `process-audit/SKILL.md`, step 3, point 4 ("Name the other series in one") - within the task. The
   inserted text leaves short lines in the middle of paragraphs ("report." stands alone on its line).
   The rendered text is right. Item 3 of the same task mends the wrapping of another paragraph.
   Evidence: the diff.
3. `process-audit/SKILL.md`, step 3, point 4, the `awk` command - within the task, mandated by its
   item 2 and row 2 of *Settlements to record*. WAY-38 has every script of the-way run on Python, and
   its *Rejected* turns down shell scripts, since they run differently on Windows and on Linux. The
   command is a program of twelve lines with a rule of its own, and no test covers it, so a change of
   the form of the count's tables can break it with no sign. The task weighed a separate script and
   refused it, without naming WAY-38. Why Minor: the command stands in a skill and is no script file,
   so the invariant `script-language` ("Every script git tracks is a Python file") holds; the skill
   names the shell; and the output is right on the real counts. Evidence: WAY-38; the runs below.
