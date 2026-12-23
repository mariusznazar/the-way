# Handoff: executor of slice 5

Method: `task-cycle/change/SKILL.md` in the worktree; your variant: "a slice, or the retry of a slice".
Your slice starts at commit d7e2566a: measure on it each test that fails for you. Make only your slice, commit it by path (English message), and return. Status: `done`, `done with concerns`, `questions`, `returned`, `reserved` or `blocked`.
Your directory for working copies: `.runs/executor-5/`
Report: `.runs/task-cycles/audit-drop-two-measures/reports/executor-5-report.md`

## Delegation and rules of this cycle

The person who requested this cycle has delegated intermediate choices to the orchestrator; return questions to it, never to the human, and never start the next stage. No handoff asks you to run the product's gate (`gate/run_tests.py` whole): run only focused tests. Start long runs in the background (`run_in_background`). Never run `process-audit/audit_count.py` without `--locations` naming a copy of the locations file whose key `audit_results` points to a directory in your own directory for working copies: without it the run overwrites the author's audit results outside the repository. Ruff is not installed on the system, and the invariant `formatter-layout` binds every Python file: before you commit Python, make a venv in your directory for working copies, install into it from `requirements-quality.txt`, and run its `ruff check` and `ruff format --check` on the files you changed.

Worktree: the worktree (branch task/audit-drop-two-measures, base d4770acb). Work from its root. The session's own directory is another checkout: never write there.

Do not read `cycle.md` or other files of the cycle's record directory that this handoff does not name. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file at the report path.

Before you delete or rewrite a test, name what else it held beside the behaviour the task removes (a rule of the reading it goes through, a refusal at a trust boundary, a rule of another file): such a rule keeps a test (`guidelines/testing.md`, Changing an existing test).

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

### Slice 5 — The instructions drop the two measures, and a correction counts its stages again

- **Goal:** No instruction describes what Slices 1-4 removed from the audit: the reading and
  comparison of the gate times, the answer Q1, the mark of contradiction and the fixed reasons of
  *Discarded attempt*.
  - `process-audit/SKILL.md` leads the session with Q2, Q3 and the mechanism measures, names no
    section *Gate runs* and no error of `gate_times.md`, and keeps the reading of *Review rounds* and
    *Discarded attempt* as plain text. `process-audit/price_list.md` and
    `process-audit/problem_register.md` name no series of gate times; the price list's date and
    prices do not change.
  - `task-cycle/review/SKILL.md` asks for no mark of contradiction; the grades of findings and what
    blocks stay as they are. `task-cycle/skill/SKILL.md` carries no mark into the findings file or
    the record.
  - `task-cycle/record_template.md` opens the sub-item of a round with
    ``findings `reports/<file>.md`:``, for a correction with
    ``findings `reports/correction-<n>-remarks.md`: …``; the forms `review` and `spec` keep their
    openings. *Discarded attempt* reads `none` or gives the reason in plain words and the other
    facts of the attempt that it lists now.
  - The places that point to WAY-405 in `task-cycle/skill/SKILL.md`, `task-cycle/skill/correction.md`
    and `task-cycle/skill/reserved_return.md` still say to record the attempt and its reason, with
    no marker and no withdrawn decision.
  - In "Verification" of `task-cycle/record_template.md` and in step 10 of
    `task-cycle/skill/SKILL.md` the row on a final gate in CI stays, and the clause "so that the
    audit … tells this cycle from one whose measuring script failed" goes. The cycle goes on
    recording gate times, which "Long checks" reads (WAY-421).
  - Settlements to record, row 8: in `task-cycle/skill/correction.md`, the paragraph "Before the
    record's copy is prepared, add the correction's line" also says that `stages.md` and
    `mechanism_measures.md` are counted again, with the sessions of the correction, before the new
    copy. It points to step 12 of `task-cycle/skill/SKILL.md` for the call and for a script that
    fails, and does not repeat them. The requirement that a message names the file of remarks stays.

  The description of the share of the cost in fix rounds in `process-audit/SKILL.md` stays, except
  its reference to WAY-404, which becomes WAY-337: Slices 7 and 9 change the rest.
- **Change:** `process-audit/SKILL.md` · `process-audit/price_list.md` ·
  `process-audit/problem_register.md` · `task-cycle/review/SKILL.md` · `task-cycle/skill/SKILL.md` ·
  `task-cycle/record_template.md` · `task-cycle/skill/correction.md` ·
  `task-cycle/skill/reserved_return.md`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:29-42` To do, items 1 and 2 ·
  `.runs/task-cycles/audit-drop-two-measures/task.md:67-70` To do, item 6 ·
  `foundations/decisions.md:9608-9670` WAY-337 · `foundations/decisions.md:9672-9844` WAY-339 ·
  `foundations/decisions.md:9846-9881` WAY-350 · `foundations/decisions.md:10008-10121` WAY-416 ·
  `foundations/decisions.md:10123-10166` WAY-417 · `foundations/decisions.md:9181-9254` WAY-421 ·
  `foundations/decisions.md:10168-10202` WAY-435 · `foundations/decisions.md:10204-10231` WAY-436 ·
  `foundations/part_map.md:106-118` task-cycle · `foundations/part_map.md:131-145` process-audit ·
  `guidelines/prose.md`
- **Model:** same — the change crosses the instructions of several parts of the process
- **Risk:** none
- **Checks:** `python -B elements/common/test_foundation_check.py
  FoundationCheckTest.test_the_way_foundation_passes`, which the earlier slices left failing;
  `python -B elements/common/foundation_check.py`; `python -B task-cycle/test_remarks_check.py` and
  `python -B project-level/test_blocked_request_line.py`, which read the template; from the root in
  a POSIX shell, reading the matches and not the exit code,
  `git ls-files -z -- ':!.the-way' ':!foundations' | xargs -0 rg -nU "contradiction\s+with\s+the\s+settlements|mark\s+of\s+(a\s+)?contradiction|contradiction\s+came\s+out|whose\s+measuring\s+script\s+failed"`,
  whose matches are only tests of the old sub-item form and, in `process-audit/`, sentences on a
  missing `mechanism_measures.md`;
  `git ls-files -z -- process-audit | xargs -0 rg -nUi "gate\s+times?|gate\s+runs|\bQ1\b"`, with no
  match that says the audit reads or compares them.
- **Depends on:** Slice 4 · Foundation entries, rows 1, 2 and 8-14

Rows of the task's *Settlements to record* that the section above names:
- Settlements to record, row 1 — Audyt nie czyta i nie porównuje czasów testów; cykl dalej je zapisuje, a do porównania można wrócić, bo dane zostają. — WAY-350
- Settlements to record, row 2 — Recenzent nie oznacza uwag jako sprzecznych z ustaleniami, a audyt nie pyta, czy sprzeczność wyszła dopiero po kodzie. — WAY-337
- Settlements to record, row 8 — Po poprawce po uwagach człowieka raport etapów i miary użycia kontekstu liczy się od nowa przed nową kopią zapisu. — no entry (skill file task-cycle/skill/correction.md)

Rows of the plan's *Foundation entries* that the section above names:
- Foundation entries, row 1 — WAY-350: the record and the registry of runs stay; the audit does not compare the times and the comparison can come back, since the data stay; the question follows the new content — WAY-350
- Foundation entries, row 2 — WAY-337: the reviewer marks no contradiction and the audit does not ask about one; *Rejected* takes the ways rejected in the row — WAY-337
- Foundation entries, row 8 — `task-cycle/skill/correction.md`: `stages.md` and `mechanism_measures.md` are counted again before the new copy of the record; written by Slice 5, not by the agent of these entries — no entry (skill file)
- Foundation entries, row 9 — WAY-337: the round of the review of a spec is a fix round and how the record writes it, taken over from the second paragraph of WAY-404 without its sentence on the answer of the audit — WAY-337
- Foundation entries, row 10 — WAY-404: withdrawn, successor WAY-337 — WAY-404
- Foundation entries, row 11 — WAY-405: withdrawn, no successor — WAY-405
- Foundation entries, row 12 — WAY-339: the times of the gate, the script that records them and the test runner go, as a measure and as the start of a series; an incomplete cost enters no comparison — WAY-339
- Foundation entries, row 13 — WAY-416: the paragraph on `gate_times.md` and the item *Discarded attempt* go; its first paragraph stays — WAY-416
- Foundation entries, row 14 — WAY-417: Q1 and the fall of a gate time go; Q2 and Q3 keep their names; the median cost leaves out incomplete costs; the relation to WAY-404 goes — WAY-417

## Current ranges of the entries of your *Read* (they replace the line numbers above for foundations files)

- foundations/decisions.md:9607-9708 WAY-337
- foundations/decisions.md:9710-9847 WAY-339
- foundations/decisions.md:9849-9883 WAY-350
- foundations/decisions.md:9885-9963 WAY-416
- foundations/decisions.md:9965-9996 WAY-417
- foundations/decisions.md:9181-9253 WAY-421
- foundations/decisions.md:9998-10032 WAY-435
- foundations/decisions.md:10034-10061 WAY-436
- foundations/part_map.md:106-118 task-cycle
- foundations/part_map.md:131-145 process-audit

The frozen task is `.runs/task-cycles/audit-drop-two-measures/task.md`; read the passages of it your *Read* names. Choices of the plan that your slice names are under *Choices* in `.runs/task-cycles/audit-drop-two-measures/plan.md`; read that section alone where your *Goal* cites a choice.

