# Handoff — the one author of the change

The person who requested this cycle has delegated intermediate choices to the orchestrator; no
answer of the cycle is that person's approval.

Worktree (work only here, from its root): the task's worktree
Branch: task/slice-size-range-beyond-file, base `fad4c659650a3cfa7fe161de0a5dcd2e400fcc6f`.
Method of your stage: `task-cycle/change/SKILL.md` (variant: "the whole change as the one author").
Read that `SKILL.md` whole; read a file it names, one beside it included, only when the step or
variant that names the file comes.
Frozen task (read it whole): `.runs/task-cycles/slice-size-range-beyond-file/task.md`
No spec, no plan. Route: one author without a plan.

Answers of step 4: trust boundary: no. Irreversible operation: no. Pin not moved, no checks carried.

## Working copies (copied word for word)

An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own
directly under the ignored `.runs/` of the task's worktree, the directory its handoff names; never
in the system's temporary directory, in the scratch directory of a session or in the main checkout
of the repository. Your directory: `.runs/author/`. Before you return, each time you return, remove
your copy by its path written out in full in the command, never through a shell variable, and state
in your report where each copy stood and that it was removed.

## What to read

- Foundation entries: WAY-136, WAY-394, WAY-424 (the task's *Decisions in play*); read them in
  `foundations/decisions.md` by their identifiers.
- Guidelines, each whole: `guidelines/coding.md`, `guidelines/coding-measuring-report.md`
  (`task-cycle/slice_size.py` is a file of the kind `measuring-report`), `guidelines/testing.md`.
- Files you change: `task-cycle/slice_size.py`, `task-cycle/test_slice_size.py` — and only these two
  (the task's *Out of scope*).
- Settlements to record: rows 1 and 2 of *Settlements to record* go to the description at the head of
  `task-cycle/slice_size.py`, with the tests of point 4; there is no other foundation entry to write.

## Boundary

Make the change of the task's *To do* 1–4 and meet its *Acceptance criteria*, commit it on the task
branch (add files by path, never `git add -A`; commit messages in English), run the checks of your
own work — `python -B gate/run_tests.py task-cycle` for the directory of the two files — and return
before review. Do not run the full gate; it is the orchestrator's or CI's. Do not read `cycle.md`
or other agents' files in the record directory; the files this handoff names are yours.

Report: write the full report to `.runs/task-cycles/slice-size-range-beyond-file/reports/author-report.md`
(the file is the input of the cycle's scripts, `task-cycle/remarks_check.py` reads it, which the
notice against a file whose name starts with `report` leaves open); if the write is refused, return the
report whole as your answer. The report holds the sections `make-change` gives, **Unread
material**, **Searches not found or unclear** and your own-work check with its command and exit code.
