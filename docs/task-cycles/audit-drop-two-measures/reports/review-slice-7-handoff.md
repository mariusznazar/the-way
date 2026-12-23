# Handoff: review of slice 7

Method: `task-cycle/review/SKILL.md` in the worktree (review of a slice, number 7).
Range to review: dfd97906..HEAD of the worktree (name the head in your report).
The author's report: `.runs/task-cycles/audit-drop-two-measures/reports/executor-7-report.md`.
Your directory for working copies: `.runs/review-slice-7/`
Report: `.runs/task-cycles/audit-drop-two-measures/reports/review-slice-7-report.md`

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

Judge the two concerns of the executor about behaviour: the shares are rounded separately; where every turn of a review round also serves a correction round, the share after a review reads `0.0%` although the record has a review round (*To do* 4 asks both the counting rule and that `0.0%` stands only where the record says there was no round of the kind). Check crafted input at the record reading.

## The selection the executor got

## Answers of the two questions at start

- Trust boundary: yes — the audit scripts read records of cycles from git history; see the *Risk* of your slice.
- Irreversible operation: no.

The-way has no walk through a running product (WAY-437): where your slice changes a script that reads records of cycles, give in your report the result of its run on a real record, or why it was not run. Run long test files in the background (`run_in_background`).

## Your slice (copied from plan.md)

### Slice 7 — Two shares in place of one

- **Goal:** The section *Cost* gives two shares for each cycle in place of one. Choice 1: "The columns
  are `Share of the cost in fixes after a review` and `Share of the cost in corrections after the
  human's remarks`; in *Unknown values* the values are `Share after a review` and `Share after the
  human's remarks`."
  - The second share takes the rounds whose sub-item opens with
    `reports/correction-<n>-remarks.md`; the first takes every other fix round, the fix of a red gate
    and the round of a spec's review included. A turn that serves rounds of both kinds counts once,
    in the second. The sum is the share the command gave before.
  - `0.0%` stands only where the record says that the cycle had no round of that kind.
  - Where the copy holds a file `reports/correction-<n>-remarks.md` and no sub-item of a round opens
    with it, the second share is unknown; its reason says that the record of the cycle and the
    report of its stages do not agree, and names the file. The first share stays given.
  - A correction that *Corrections after the request opened* gives as `target-branch · none` alone
    does not make it unknown.
  - Where the rounds cannot be tied to their turns, both shares are unknown with the reason the one
    share has now. The rules that tie a turn, those of Slice 6 included (the findings file in the
    round's text, the handoff file, the later turn with the round's report), do not change.

  No version, series or comparison gets a share or a median of one, and *Fix rounds* stays one
  number of all rounds. A cycle that changed the script that measures the cost has both shares
  unknown for that reason. The head of `audit_count.py` and `process-audit/SKILL.md` describe the
  two shares and the rules that tie a turn to a round. Each test that holds a sentence of WAY-337
  carries its line `decision:`. The test
  `Cost.test_the_stage_report_cycle_stages_writes_gives_the_share` keeps its name, by which WAY-400
  and `guidelines/testing.md` name it as the exemplar of its level. The change is run once on real records
  (WAY-437), with a locations file whose key `audit_results` names a directory made in the
  executor's own directory for working copies. The sentence of the result at `process-audit/audit_report.py` on which turns the share counts ("given one of those findings files") says the tie as WAY-438 gives it since Slice 6.
- **Change:** `process-audit/record_items.py` · `process-audit/record_reading.py` ·
  `process-audit/audit_count.py` · `process-audit/audit_report.py` ·
  `process-audit/version_analysis.py` · `process-audit/SKILL.md` ·
  `process-audit/test_record_items.py` · `process-audit/test_audit_count.py`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:50-59` To do, item 4 ·
  `.runs/task-cycles/audit-drop-two-measures/task.md:87-92` the second question ·
  `foundations/decisions.md:9608-9670` WAY-337 · `foundations/decisions.md:8160-8195` WAY-437 ·
  `foundations/part_map.md:131-145` process-audit ·
  `task-cycle/record_template.md:68-99` Review rounds ·
  `task-cycle/record_template.md:264-275` Corrections after the request opened ·
  `process-audit/test_audit_count.py:1-346` helpers ·
  `process-audit/test_audit_count.py:640-746` a changed stage script ·
  `process-audit/test_audit_count.py:1095-1510` the fix rounds of Cost ·
  `guidelines/coding.md` · `guidelines/coding-measuring-report.md` ·
  `guidelines/coding-shared-module.md` · `guidelines/testing.md` · `guidelines/prose.md`
- **Model:** same — two shares cross the reading, counting and report modules near the limit of reading
- **Risk:** trust boundary — `process-audit/record_items.py`, `process-audit/record_reading.py` and
  `process-audit/audit_count.py`, which read records of cycles from git history
- **Checks:** first a failing test: a record with a round after a review, a round after the human's
  remarks and a turn that serves both gives the two shares, worked out by hand. Tests also cover each
  zero, a remarks file that no round opens with, and the exception of `target-branch · none`, also
  beside another pair. Then `python -B process-audit/test_record_items.py`;
  `python -B process-audit/test_audit_count.py` in the background;
  `python -B -m unittest discover -s process-audit -p test_process_versions.py` in the background;
  `python -B agent-instructions/test_size_invariant.py`;
  `python -B elements/common/foundation_check.py`; the run on real records in the background
  (`python -B process-audit/audit_count.py --locations <file>`), about five minutes.
- **Depends on:** Slice 5 · Slice 6 · Foundation entries, rows 3, 4 and 7

Rows of the task's *Settlements to record* that the section above names:
- Settlements to record, row 3 — Udział poprawek w koszcie to dwie liczby: poprawki po recenzji i poprawki po uwagach człowieka. — WAY-337
- Settlements to record, row 4 — Gdy zapis nie wymienia poprawki po uwagach człowieka jako rundy, jej udział jest nieznany z powodem, a udział po recenzji zostaje podany. — WAY-337
- Settlements to record, row 7 — Turę, która służy rundom obu rodzajów, liczy się raz, w udziale po uwagach człowieka. — WAY-337

Rows of the plan's *Foundation entries* that the section above names:
- Foundation entries, row 3 — WAY-337: two shares in place of one; the definition of a fix round of *To do* 4; its *Rationale* says that the second number is work the human ordered — WAY-337
- Foundation entries, row 4 — WAY-337: the share after the human's remarks is unknown with its reason where the record names no such round; the share after a review stays given — WAY-337
- Foundation entries, row 7 — WAY-337: a turn that serves rounds of both kinds counts once, in the share after the human's remarks — WAY-337

## Current ranges of the entries of your *Read* (they replace the line numbers above for foundations files)

- foundations/decisions.md:9607-9708 WAY-337
- foundations/decisions.md:8160-8195 WAY-437
- foundations/part_map.md:131-145 process-audit
- foundations/decisions.md:10063-10114 WAY-438

The frozen task is `.runs/task-cycles/audit-drop-two-measures/task.md`; read the passages of it your *Read* names. Choices of the plan that your slice names are under *Choices* in `.runs/task-cycles/audit-drop-two-measures/plan.md`; read that section alone where your *Goal* cites a choice.

Current ranges of code your *Read* names, after the earlier slices: see the classes' first lines of `process-audit/test_audit_count.py`: 349:class CycleFound(AuditCountCase): 583:class Times(AuditCountCase): 770:class CraftedInput(AuditCountCase): 922:class Locations(AuditCountCase): 1240:class Cost(AuditCountCase): 2258:class StagesForms(AuditCountCase): (helpers above CycleFound); `task-cycle/record_template.md:60-89` Review rounds, the item *Corrections after the request opened* at `:253`. Read only the report files your handoff names: none of another agent.


