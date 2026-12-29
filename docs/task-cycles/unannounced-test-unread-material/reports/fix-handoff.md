# Handoff - the fix of a review's findings

- Method: `task-cycle/change/SKILL.md`, variant "the fix of a review's findings".
- Findings file: `reports/review-whole-findings.md` of `.runs/task-cycles/unannounced-test-unread-material/`. The review passed; fix its Minor finding.
- Fix range: from the reviewed head `ca3d5b37`. Commit by explicit paths, do not push.
- Facts of the measurement, from the task's *Context* (`.runs/task-cycles/unannounced-test-unread-material/task.md`): name no task, request or path of the product in the text.
- Checks: `python -B elements/common/foundation_check.py`; no whole gate.
- Directory for working copies: `.runs/author/`, as your first handoff gives it, with the same rules.
- Report path: `.runs/task-cycles/unannounced-test-unread-material/reports/fix-report.md`. The report file is the input of the cycle's scripts, so write it.
