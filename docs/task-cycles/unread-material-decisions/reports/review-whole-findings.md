# Findings of the review of the whole change (PASS b2ca6b4e): Minor findings within the task


**M1. Two places still count three checks on the record, and the change adds a fourth.**
`task-cycle/skill/SKILL.md:747` ("in the same edit fill in under *Checks* the runs of the three checks
on the record") and `task-cycle/skill/request_template.md:47` ("also fills in *Checks* with the runs of
the three checks on the record and its copy, which did not exist when the description was first
written"). The change makes *Checks* also name the last run of the check of unread material on the
original (`request_template.md:557`), and that run is made in step 1 of "The record before it is
committed", so it too does not exist when the description is first written. An orchestrator that
follows the count fills in three runs and can leave the fourth out. Both sentences speak of the record
as well as of its copy, so the author's reason for leaving them (the new check does not run on the
copy) does not hold. WAY-420 has the one author change every place that states a count the change
alters. Step 7 of "The record before it is committed" (`SKILL.md:978`) speaks of the copy alone and is
right as it stands. Within the task. Evidence: the lines named.

**M2. A test takes the source of its expected value from the task document.**
`task-cycle/test_unread_material_check.py:119`: "The task's To do 1: the report of the reviewer of the
whole change has no exception." WAY-394 lets a test take its expected value from the foundation, the
glossary, the templates and skills, or the description of the script, "and from no other document". A
reader of the test cannot open the task. The value follows from WAY-442, "The section counts as empty
where its first entry begins with `none`", and from the description of the script. Within the task.

**M3. Two rules in the description of the script have no test.**
`task-cycle/unread_material_check.py:113-117`: under a heading that names unread material alone, the
lines above the first label count as well. With `end = first` replaced by `continue`, all 17 tests
pass, and a gap written there would then pass with exit 0 whenever the label below reads `none`.
`task-cycle/unread_material_check.py:81-83`: a bold label with neither colon nor full stop opens a
section only at the start of a paragraph. With the condition replaced by `if False:`, all 17 tests
pass. The code does both rules correctly today. Within the task. Evidence: the probe of mutants under
*Checks run*.

