# Handoff - correction 1 for the human's remarks

- Method: `task-cycle/change/SKILL.md`, variant "a correction for the human's remarks".
- Remarks: `reports/correction-1-remarks.md` of `.runs/task-cycles/unannounced-test-unread-material/`, word for word as given (in Polish). Point 1 is yours. Points 2 and 3 concern the request's description, which the orchestrator writes; you change nothing for them.
- Branch head: `e49d51ea`; the target branch `foundations` has not moved.
- Point 1 names `task-cycle/skill/SKILL.md`, and asks you to check `task-cycle/plan/SKILL.md` and the binding sentence in `foundations/decisions.md`. The same phrase also stands in `task-cycle/skill/planning.md` ("A slice's handoff"): judge it as the other places. A changed binding sentence keeps the limits of a decision, which `elements/common/foundation_check.py` reports; WAY-136 is close to its word limit.
- Take the return step for what you change too, as `task-cycle/skill/return_step.md` gives, in the same commit or a following one.
- Checks: `python -B elements/common/foundation_check.py`, and `python -B gate/run_tests.py <directory>` for a directory your change can affect; no whole gate. Commit by explicit paths, do not push.
- Directory for working copies: `.runs/author/`, with the rules of your first handoff.
- Report path: `.runs/task-cycles/unannounced-test-unread-material/reports/correction-1-report.md`. The report file is the input of the cycle's scripts, so write it.
