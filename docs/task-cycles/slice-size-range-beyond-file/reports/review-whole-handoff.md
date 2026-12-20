# Handoff — review of the whole change

The person who requested this cycle has delegated intermediate choices to the orchestrator; no
answer of the cycle is that person's approval.

Worktree (work from its root): the task's worktree
Method: `task-cycle/review/SKILL.md` (`review-change`); read it whole, and a file it names only when
the step that names it comes.
Range to review: `fad4c659650a3cfa7fe161de0a5dcd2e400fcc6f..6aae64d2` (one commit, one author, no plan, no spec).
Frozen task (read it whole): `.runs/task-cycles/slice-size-range-beyond-file/task.md`
Author's report: `.runs/task-cycles/slice-size-range-beyond-file/reports/author-report.md`
Answers of step 4: trust boundary: no. Irreversible operation: no. Pin not moved.
You select your own foundation entries and guidelines by the parts of the change (the task's *Decisions in play* are WAY-136, WAY-394, WAY-424).
Notes from the orchestrator's mechanical check: the author could not run the formatter or linter (`ruff` is not installed); judge the layout and the rules of `guidelines/coding.md` by reading.

Working copies: make them only in `.runs/review-whole/` of the worktree, never in the system temporary
directory or the main checkout; remove each by its full path before you return and say so in the report.

Report: write it to `.runs/task-cycles/slice-size-range-beyond-file/reports/review-whole-report.md`
(the file is the input of the cycle's scripts, which the notice against names starting with `report` leaves open);
if the write is refused, return it whole as your answer. Its first line is `PASS <sha>` or `FAIL <sha>`.
It holds **Unread material** and **Searches not found or unclear** (`none` is an answer), the coverage of every
task item and settlement row, and, for each blocking finding, the mark `Contradiction: yes|no`. Do not read `cycle.md` or other agents' files.
