Uwagi doradcy dnia w imieniu Mariusza

1. Fix or let through 1 (Minor findings 1 and 2) — **fix both in this request.**
   - Minor 1: take a line whose stripped text starts with `- ` as a list line in `block_end` (`task-cycle/handoff_rows_check.py:146-152`), as `covers` already reads it, with a test of an indented block (no false listing, `--fix` writes no row twice). It is a defect that produces duplicated lines exactly when someone edits a block by hand.
   - Minor 2: the `decision:` lines of WAY-148 in `task-cycle/test_handoff_rows_check.py` quote the start of the sentence each test holds (the second sentence where the test holds it).
2. Fix or let through 2 (Findings outside the task's scope 1) — **fix in this request**, no task: `task-cycle/skill/correction.md:44-46` says that the messages of a correction and of its review name `reports/correction-<n>-remarks.md` by its path, so the audit ties their turns to the round (WAY-337). One sentence; without it the audit keeps reading the cost share of every correction round as unknown, which is the hole this task closes for the other rounds.
3. You accept by merging 3–5 — accepted.

