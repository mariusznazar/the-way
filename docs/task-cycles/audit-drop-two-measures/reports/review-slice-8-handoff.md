# Handoff: review of slice 8

Method: `task-cycle/review/SKILL.md` in the worktree (review of a slice, number 8).
Range to review: 80f90dc2..HEAD of the worktree (name the head in your report).
The author's report: `.runs/task-cycles/audit-drop-two-measures/reports/executor-8-report.md`.
Your directory for working copies: `.runs/review-slice-8/`
Report: `.runs/task-cycles/audit-drop-two-measures/reports/review-slice-8-report.md`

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

Judge the executor's first two choices against *To do* 5 of the task (a cycle whose `cycle.md` cannot be read; only subagent turns count as naming the file) and the change of an existing test it names. Check crafted input at the record reading.

## The selection the executor got

## Answers of the two questions at start

- Trust boundary: yes — the audit scripts read records of cycles from git history; see the *Risk* of your slice.
- Irreversible operation: no.

The-way has no walk through a running product (WAY-437): where your slice changes a script that reads records of cycles, give in your report the result of its run on a real record, or why it was not run. Run long test files in the background (`run_in_background`).

## Your slice (copied from plan.md)

### Slice 8 — A cost that lacks a whole correction is marked incomplete

- **Goal:** Where the copy of a record holds `reports/correction-<n>-remarks.md` and `stages.md` holds
  no turn whose message or handoff file names it, the cost of the cycle is incomplete. Each correction
  is checked apart.
  - A correction given as `target-branch · none` alone in *Corrections after the request opened* does
    not count. Where the files that the turns were given cannot be read from `stages.md` — an older
    form, or a turn that reads `unknown` — nothing is marked. Choice 6: "Where a handoff file that a
    turn names cannot be read, the cost is not marked incomplete for a correction that no turn is
    seen to name."
  - Choice 2: "The cell of the cost reads `<amount> (incomplete)`, and *Unknown values* gives the
    reason under the value `Complete cost`, naming the file of the correction." Both shares, the one
    of the fixes after a review and the one of the corrections after the human's remarks that Slice 7
    brought, are unknown with the same reason. This holds before any tie of turns to rounds is
    judged.
  - A cycle that changed the script that measures the cost has its cost unknown and no mark.
  - The working time and the mechanism measures of the cycle are not marked.

  Slice 9 takes the incomplete cost out of the medians and the comparisons and describes the mark in
  `process-audit/SKILL.md`. Each test that holds a sentence of WAY-337 carries its line `decision:`.
  The change is run once on real records (WAY-437), with a locations file whose key `audit_results`
  names a directory made in the executor's own directory for working copies; the report names the
  cycles marked, of which the task expects `wiedza` and `odrzucony-zapis-bez-utraty` alone.
- **Change:** `process-audit/record_reading.py` · `process-audit/audit_count.py` ·
  `process-audit/version_analysis.py` · `process-audit/audit_report.py` ·
  `process-audit/test_audit_count.py`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:60-66` To do, item 5 ·
  `.runs/task-cycles/audit-drop-two-measures/task.md:81-86` the first question ·
  `foundations/decisions.md:9608-9670` WAY-337 · `foundations/decisions.md:8160-8195` WAY-437 ·
  `foundations/invariants.md:562-570` audit-count-refuses-record-links ·
  `foundations/part_map.md:131-145` process-audit ·
  `task-cycle/record_template.md:264-275` Corrections after the request opened ·
  `process-audit/test_audit_count.py:1-346` helpers ·
  `process-audit/test_audit_count.py:640-746` a changed stage script ·
  `process-audit/test_audit_count.py:1095-1510` the fix rounds of Cost ·
  `guidelines/coding.md` · `guidelines/coding-measuring-report.md` ·
  `guidelines/coding-shared-module.md` · `guidelines/testing.md` · `guidelines/prose.md`
- **Model:** same — the incomplete cost crosses the reading, counting and report modules near the limit of reading
- **Risk:** trust boundary — `process-audit/record_reading.py` and `process-audit/audit_count.py`,
  which read records of cycles from git history
- **Checks:** first a failing test: a copy with a remarks file that no turn names gives the marked
  cost and both shares unknown with the reason. Tests also cover a handoff that names the file, the
  exceptions, and two corrections of which one is missing. Then
  `python -B process-audit/test_audit_count.py` in the background;
  `python -B -m unittest discover -s process-audit -p test_process_versions.py` in the background;
  `python -B agent-instructions/test_size_invariant.py`;
  `python -B elements/common/foundation_check.py`; the run on real records in the background
  (`python -B process-audit/audit_count.py --locations <file>`), about five minutes.
- **Depends on:** Slice 7 · Foundation entries, row 5

Rows of the task's *Settlements to record* that the section above names:
- Settlements to record, row 5 — Koszt cyklu, w którego raporcie etapów brakuje całej poprawki po uwagach człowieka, jest pokazany jako niepełny i nie wchodzi do median ani porównań, a przy medianie stoi liczba pominiętych cykli. — WAY-337

Rows of the plan's *Foundation entries* that the section above names:
- Foundation entries, row 5 — WAY-337: a cost that lacks a whole correction is shown as incomplete and stays out of medians and comparisons, with the number of cycles left out — WAY-337

## Current ranges of the entries of your *Read* (they replace the line numbers above for foundations files)

- foundations/decisions.md:9607-9708 WAY-337
- foundations/decisions.md:8160-8195 WAY-437
- foundations/invariants.md:562-570 audit-count-refuses-record-links
- foundations/part_map.md:131-145 process-audit
- foundations/decisions.md:10063-10114 WAY-438

The frozen task is `.runs/task-cycles/audit-drop-two-measures/task.md`; read the passages of it your *Read* names. Choices of the plan that your slice names are under *Choices* in `.runs/task-cycles/audit-drop-two-measures/plan.md`; read that section alone where your *Goal* cites a choice.

Current ranges of code your *Read* names, after the earlier slices, by the first lines of the classes of `process-audit/test_audit_count.py`: 349:class CycleFound(AuditCountCase): 583:class Times(AuditCountCase): 776:class CraftedInput(AuditCountCase): 1263:class Cost(AuditCountCase): 2397:class StagesForms(AuditCountCase):  (helpers above CycleFound). The item *Corrections after the request opened* stands at `task-cycle/record_template.md:253`. Slice 7 wrote `refresh_only_remarks` in `process-audit/record_items.py`, the exception of `target-branch · none`, which your slice can use. Read only the report files your handoff names: none of another agent.


