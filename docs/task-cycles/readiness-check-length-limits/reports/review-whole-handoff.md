# Handoff — review of the whole change, `review-change`

Delegation: the person who requested this cycle has delegated intermediate choices to the orchestrator; you ask no human. Worktree: `the root of the task's worktree` (work from its root). Method: `task-cycle/review/SKILL.md`, read whole; a file it names only when its step comes. Your own directory for working copies: `.runs/review-whole/` (directly under `.runs/`; remove copies before returning, state it in the report). The files of the cycle's record directory other than those named here are not yours to read. Do not run the full gate (`gate/run_tests.py` without a directory); focused runs of one directory are fine.

Range to review: `389d57f1` (base) .. `75ecc5c8` (head), the whole diff (`git diff 389d57f1 75ecc5c8`). Commits: `6b9b100c`, `75ecc5c8`. One author, no plan, no spec, no slices.

Task (frozen, read whole): `.runs/task-cycles/readiness-check-length-limits/task.md`. Author's report: `.runs/task-cycles/readiness-check-length-limits/reports/author-report.md`.

Answers at start: the change touches a **trust boundary** (`project-level/readiness_check.py` is named by the part map): check crafted input at that boundary — odd headings, no `### Decisions` subsection, huge or empty paragraphs, quote characters, and that no crash or hang is reachable. No irreversible operation.

Select your own foundation and guidelines by the parts of the change (parts: `project-level`, `elements-common`, `decisions`, `invariants`), as "Reading the foundation" in `elements/common/way_of_working.md` gives. Decisions named by the task: WAY-05, WAY-118, WAY-344. Judge each task item and the settlement row (row 1 → WAY-118), question answers 1–3, the "Out of scope" part, that `foundation_check.py` reports exactly as before, that the one shared code is used by both scripts without a copy, that approved definitions stay green for `plan_state.py`, and the quadratic `QUOTED` regex the author names as left.

Report to `.runs/task-cycles/readiness-check-length-limits/reports/review-whole-report.md`; its first line is `PASS <sha>` or `FAIL <sha>`. Include **Unread material** and **Searches not found or unclear** sections (`none` is an answer), Minor findings in their own list, findings outside the task's scope marked as such, and for each blocking finding whether it contradicts the settlements (`Contradiction: yes|no`). Return the first line, a one-line check result and the report path.
