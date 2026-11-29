# Handoff — the review of correction 1 (resumed reviewer of the whole change)

Review the correction's range `16f4bb0d..4672bacf` (two commits, `5a433cb4` and `4672bacf`) once, with
`review-change`, in the worktree `the worktree's root`. The remarks stand in
place of a findings file.

- The human's remarks, which bind: `.runs/task-cycles/ai-review-28-11-fixes/reports/correction-1-remarks.md`
  (word for word). The correction's report:
  `.runs/task-cycles/ai-review-28-11-fixes/reports/correction-1-report.md`.
- Judge whether each remark is carried out and the change brings no Critical or Important finding: the block of
  `task-cycle/handoff_rows_check.py` (an indented list line counts; no false listing and no row written twice;
  check also a line of text under the block that begins with spaces and `- ` — it is then part of the block —
  and compare with the docstring and the tests), the `decision:` lines of WAY-148 in
  `task-cycle/test_handoff_rows_check.py` (each quotes the start of the sentence its test holds; the foundation
  check must pass), and the sentences of `task-cycle/skill/correction.md` and `task-cycle/skill/SKILL.md` (the
  correction's messages name the remarks file; no other sentence of those files, of `task-cycle/record_template.md`
  or of WAY-337 says the opposite).
- The change touches no trust boundary of the part map; a Minor finding that remains blocks nothing and goes to
  the request's list.
- Your directory for working copies: `.runs/review-correction-1/`. Write your report to
  `.runs/task-cycles/ai-review-28-11-fixes/reports/review-correction-1-report.md`; its first line is `PASS <sha>`
  or `FAIL <sha>`. It holds your checks with command and exit code, **Unread material**, **Searches not found or
  unclear** and the line on working copies. Run one gate at a time.
