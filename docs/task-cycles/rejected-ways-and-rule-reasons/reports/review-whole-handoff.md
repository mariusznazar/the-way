# Handoff — review of the whole change, `review-change`

You review the whole change of a task cycle of the-way; you made none of it. Do not ask the human anything.

- Worktree (work from its root): `the root of the task's worktree`
- Method: read `task-cycle/review/SKILL.md` whole; read a file it names only when the step that names it comes. Variant: the review of the whole change (one author, no plan, no spec, no slices).
- Range: base `0a0ec260aa37f28f1bb379df6ab8ecebaf06c116` to head `4e88c184` (use `git rev-parse HEAD` to confirm). Read the full diff.
- Frozen task (read whole): `.runs/task-cycles/rejected-ways-and-rule-reasons/task.md`. Its To do 1-5, answers to questions 1-4 and rows 1-5 of *Settlements to record* are what the change must carry out. The sketches of wording in its *Context* are material, not binding wording.
- The author's report: `.runs/task-cycles/rejected-ways-and-rule-reasons/reports/author-report.md`. The author put the rule "only an entry the cycle writes whole on its own takes `unknown` for the whole field" in the template and in WAY-134's *Verification*, not in WAY-134's binding sentences (600-word limit); judge whether row 1 is carried.
- Answers of the cycle's start: no trust boundary touched; no irreversible operation; no open design choice. The return step of the foundation has not run yet and comes after your review; do not fault its absence.
- You select your own foundation entries and guidelines by the parts the change touches (`foundations/part_map.md`, decisions WAY-134, WAY-07, WAY-168, WAY-29, WAY-422, WAY-05, WAY-114 among them). Run no full gate (CI or the orchestrator runs it); you may run focused checks, e.g. `python -B elements/common/foundation_check.py`.
- Working copies only in `.runs/review-whole/` of the worktree; remove them before returning and say so.
- Report: write it to `.runs/task-cycles/rejected-ways-and-rule-reasons/reports/review-whole-report.md` (the file is the input of the cycle's scripts: `task-cycle/remarks_check.py` reads it); its first line `PASS <sha>` or `FAIL <sha>`; include **Unread material** and **Searches not found or unclear**, the Minor findings within the task listed separately, and for each blocking finding the mark of a contradiction with the settlements. If the harness refuses the write, return the report whole as your answer. Return the status, a one-line check result and the report's path.
