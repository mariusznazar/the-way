# Handoff: executor of slice 3

Method: `task-cycle/change/SKILL.md` in the worktree; your variant: "a slice, or the retry of a slice".
Your slice starts at commit a4f41f44: measure on it each test that fails for you. Make only your slice, commit it by path (English message), and return. Status: `done`, `done with concerns`, `questions`, `returned`, `reserved` or `blocked`.
Your directory for working copies: `.runs/executor-3/`
Report: `.runs/task-cycles/audit-drop-two-measures/reports/executor-3-report.md`

## Delegation and rules of this cycle

The person who requested this cycle has delegated intermediate choices to the orchestrator; return questions to it, never to the human, and never start the next stage. No handoff asks you to run the product's gate (`gate/run_tests.py` whole): run only focused tests. Start long runs in the background (`run_in_background`). Ruff is not installed on the system, and the invariant `formatter-layout` binds every Python file: before you commit Python, make a venv in your directory for working copies, install into it from `requirements-quality.txt`, and run its `ruff check` and `ruff format --check` on the files you changed.

Worktree: the worktree (branch task/audit-drop-two-measures, base d4770acb). Work from its root. The session's own directory is another checkout: never write there.

Do not read `cycle.md` or other files of the cycle's record directory that this handoff does not name. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file at the report path.

## Working copies (copied from task-cycle/skill/SKILL.md)

An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own
directly under the ignored `.runs/` of the task's worktree, the directory its handoff names; never
in the system's temporary directory, in the scratch directory of a session or in the main checkout
of the repository. In a product, a worktree or checkout made to run checks gets its `.the-way`
populated, and the dependencies those checks need installed as the product's own rules give,
before they run; otherwise they fail for that reason. The screenshot that a screenshot tool, such as the Playwright server, saves by
itself under its session's directory is moved into the agent's directory and the original removed,
except a screenshot that is shown to the human: that one goes where `task-cycle/change/ui_check.md`
says, to the place the product's foundation settles for screenshots, and into the agent's directory
only where no such place is settled. The files that a product's own tools and tests make by
themselves are no working copy of the agent and stay outside this rule. Before the agent returns,
each time it returns, it removes its copy — a worktree with `git worktree remove --force`, then
`git worktree prune` — keeps in `reports/` beside its report what the report needs, the input and
command of a probe that shows a finding among them, and states in
the report where each copy stood and that it was removed. Where a removal fails, the agent finishes
all the same and names in the report the remainder, with its full path and the reason it stayed. It
removes a copy, as any directory, by its path written out in full in the command, never through a
shell variable: an empty variable turns the removal on the directory the shell stands in.

## Answers of the two questions at start

- Trust boundary: yes — the audit scripts read records of cycles from git history; see the *Risk* of your slice.
- Irreversible operation: no.

The-way has no walk through a running product (WAY-437): where your slice changes a script that reads records of cycles, give in your report the result of its run on a real record, or why it was not run. Run long test files in the background (`run_in_background`).

## Your slice (copied from plan.md)

### Slice 3 — The groups of cycles give no Q1

- **Goal:** No series, version or side of a comparison gives an answer Q1. The column and the text of
  Q1 go from *Process versions*, and the code that counted it for a group goes from
  `series_summary.py` and `version_analysis.py`, with its tests. Q2 and Q3 keep their names, their
  values and their columns. `process-audit/test_process_versions.py` no longer tests how a mark of
  contradiction or a marker of *Discarded attempt* gives an answer, names neither WAY-404 nor
  WAY-405, and holds no assertion that rests on the row *Discarded attempt* of *Unknown values*:
  Slice 4 removes that row together with the reading of the marks. This slice leaves
  `elements/common/test_foundation_check.py` failing (`test_the_way_foundation_passes`); Slice 5
  makes it pass. The quotations of the removed sentence of WAY-417 on Q1 in `process-audit/test_series_summary.py` go with the tests that held them, so that no quotation of a changed sentence stays in that file. The fixtures of `process-audit/test_process_versions.py` that build a `gate_times.md`, its gate-run rows or a change of `task-cycle/gate_times.py`, which tested a reading Slice 2 removed, go or are reduced to what their test still checks, with the import of `GATE`, `gate_file` and `gate_row` from `process-audit/test_audit_count.py`.
- **Change:** `process-audit/series_summary.py` · `process-audit/version_analysis.py` ·
  `process-audit/audit_report.py` · `process-audit/test_process_versions.py` ·
  `process-audit/test_series_summary.py`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:35-42` To do, item 2 ·
  `foundations/decisions.md:9608-9670` WAY-337 · `foundations/decisions.md:10123-10166` WAY-417 ·
  `foundations/part_map.md:131-145` process-audit · `guidelines/coding.md` ·
  `guidelines/coding-measuring-report.md` · `guidelines/coding-shared-module.md` ·
  `guidelines/testing.md` · `guidelines/prose.md`
- **Model:** cheaper
- **Risk:** none
- **Checks:** first the expected header and rows of the count of remarks in
  `process-audit/test_process_versions.py` without Q1, failing before the change. Then
  `python -B process-audit/test_series_summary.py`;
  `python -B -m unittest discover -s process-audit -p test_process_versions.py` in the background;
  `python -B agent-instructions/test_size_invariant.py`;
  `python -B elements/common/foundation_check.py`, whose errors name no line of
  `process-audit/test_process_versions.py`; a search
  `git ls-files -z -- process-audit | xargs -0 rg -n "Q1"`, whose matches lie only in files that
  Slices 4 and 5 change.
- **Depends on:** Slice 2 · Foundation entries, rows 2, 10, 11 and 14

Rows of the task's *Settlements to record* that the section above names:
- Settlements to record, row 2 — Recenzent nie oznacza uwag jako sprzecznych z ustaleniami, a audyt nie pyta, czy sprzeczność wyszła dopiero po kodzie. — WAY-337

Rows of the plan's *Foundation entries* that the section above names:
- Foundation entries, row 2 — WAY-337: the reviewer marks no contradiction and the audit does not ask about one; *Rejected* takes the ways rejected in the row — WAY-337
- Foundation entries, row 10 — WAY-404: withdrawn, successor WAY-337 — WAY-404
- Foundation entries, row 11 — WAY-405: withdrawn, no successor — WAY-405
- Foundation entries, row 14 — WAY-417: Q1 and the fall of a gate time go; Q2 and Q3 keep their names; the median cost leaves out incomplete costs; the relation to WAY-404 goes — WAY-417

## Current ranges of the entries of your *Read* (they replace the line numbers above for foundations files)

- foundations/decisions.md:9607-9708 WAY-337
- foundations/decisions.md:9965-9996 WAY-417
- foundations/part_map.md:131-145 process-audit

The frozen task is `.runs/task-cycles/audit-drop-two-measures/task.md`; read the passages of it your *Read* names. Choices of the plan that your slice names are under *Choices* in `.runs/task-cycles/audit-drop-two-measures/plan.md`; read that section alone where your *Goal* cites a choice.

