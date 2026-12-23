# Handoff: review of slice 6

Method: `task-cycle/review/SKILL.md` in the worktree (review of a slice, number 6).
Range to review: e9bf0dcc..HEAD of the worktree (name the head in your report).
The author's report: `.runs/task-cycles/audit-drop-two-measures/reports/executor-6-report.md`.
Your directory for working copies: `.runs/review-slice-6/`
Report: `.runs/task-cycles/audit-drop-two-measures/reports/review-slice-6-report.md`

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

The executor's report names `task-cycle/cycle_stages.py:68` as stating the old tie: the task keeps that file, its descriptions included, out of scope. It names `process-audit/audit_report.py:404` too, which Slice 7 changes. Check crafted input at the handoff reading, since this range adds it at a trust boundary.

## The selection the executor got

## Answers of the two questions at start

- Trust boundary: yes — the audit scripts read records of cycles from git history; see the *Risk* of your slice.
- Irreversible operation: no.

The-way has no walk through a running product (WAY-437): where your slice changes a script that reads records of cycles, give in your report the result of its run on a real record, or why it was not run. Run long test files in the background (`run_in_background`).

## Your slice (copied from plan.md)

### Slice 6 — A turn is tied to its round also where its message did not name the round's file

- **Goal:** The command ties a subagent's turn to a fix round by three more rules, and the one share
  of the cost in fix rounds uses them. A review's findings file is a file with `findings` in its
  name, as now; the human's `correction-<n>-remarks.md` is none.
  - First rule: a review's findings file that stands only in the text of a round's sub-item, its
    continuation lines and nested lines included, belongs to that round and is no longer a file the
    record does not name.
  - Second rule, only for a round that fewer than two turns point to: a turn also counts whose
    handoff file names a file of that round, also where its message names the file of another round.
    A handoff file is a file of `reports/` that the message names and that has `handoff` in its name.
  - Third rule, only for a round that exactly one turn points to after the second: each later turn
    also counts whose message names a report given in the round's text and names no findings file,
    neither a review's nor the human's remarks. Choice 4: "A report given in the round's text is each
    file of `reports/` named there that is neither a findings file, nor the human's remarks, nor a
    handoff."
  - Where a round still has fewer than two turns, or a findings file remains that the record does
    not name, the share is unknown with its reason, as now.

  Handoff files are read from the copy of the record in git history with the safeguards of its other
  files: a regular file of the copy only, at most `MAX_BYTES`, UTF-8, no link followed, a git
  failure giving a reason and never a crash. Each is read at most once for a cycle and only where a
  rule needs it, and each search of a text costs no more than its length. Choice 5: "A handoff file
  that cannot be read names no file for the second rule." No known share changes.
  Each test that holds a sentence of WAY-337 carries its line `decision:`.
  The function
  `fix_rounds_share` is divided so that each function stays under the threshold of WAY-385. The
  change is run once on real records (WAY-437), with a locations file whose key `audit_results`
  names a directory made in the executor's own directory for working copies; the report compares the
  shares with a run on the slice's base. The rules of the tie stand in WAY-438 now: each test that holds one of its sentences carries its line `decision:` for WAY-438.
- **Change:** `process-audit/record_items.py` · `process-audit/record_reading.py` ·
  `process-audit/audit_count.py` · `process-audit/test_record_items.py` ·
  `process-audit/test_record_reading.py` · `process-audit/test_audit_count.py`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:43-49` To do, item 3 ·
  `.runs/task-cycles/audit-drop-two-measures/task.md:99-111` Context ·
  `foundations/decisions.md:9608-9670` WAY-337 · `foundations/decisions.md:10008-10121` WAY-416 ·
  `foundations/decisions.md:8160-8195` WAY-437 · `foundations/decisions.md:12481-12527` WAY-385 ·
  `foundations/invariants.md:562-570` audit-count-refuses-record-links ·
  `foundations/part_map.md:131-145` process-audit ·
  `task-cycle/record_template.md:68-99` Review rounds ·
  `process-audit/test_audit_count.py:1-346` helpers ·
  `process-audit/test_audit_count.py:749-898` CraftedInput ·
  `process-audit/test_audit_count.py:1095-1510` the fix rounds of Cost ·
  `guidelines/coding.md` · `guidelines/coding-measuring-report.md` ·
  `guidelines/coding-shared-module.md` · `guidelines/testing.md` · `guidelines/prose.md`
- **Model:** same — new rules that tie turns to rounds cross the reading and counting modules of a trust boundary, near the limit of reading
- **Risk:** trust boundary — `process-audit/record_items.py`, `process-audit/record_reading.py` and
  `process-audit/audit_count.py`, which now also read handoff files from git history
- **Checks:** first a failing test for each rule: a findings file only in the round's text; a turn
  tied by its handoff; a later turn tied by the round's report. Tests also show that the second and
  third rules change nothing where two turns already point to the round, and that a handoff that is a
  symbolic link, too large or not UTF-8 ties no turn and ends the run in no error. Then
  `python -B process-audit/test_record_items.py`; `python -B process-audit/test_record_reading.py`;
  `python -B process-audit/test_audit_count.py` in the background;
  `python -B agent-instructions/test_size_invariant.py`;
  `python -B elements/common/foundation_check.py`; the two runs on real records in the background
  (`python -B process-audit/audit_count.py --locations <file>`), about five minutes each, in which
  no known share differs from the base.
- **Depends on:** Slice 4 · Foundation entries, row 6

Rows of the task's *Settlements to record* that the section above names:
- Settlements to record, row 6 — Turę wiąże z rundą także plik uwag z opisu rundy, a gdy brakuje tury, plik zlecenia i późniejsza tura z raportem tej rundy. — WAY-438

Rows of the plan's *Foundation entries* that the section above names:
- Foundation entries, row 6 — WAY-337: the three rules that tie a turn to a round — WAY-337

## Current ranges of the entries of your *Read* (they replace the line numbers above for foundations files)

- foundations/decisions.md:9607-9708 WAY-337
- foundations/decisions.md:9885-9963 WAY-416
- foundations/decisions.md:8160-8195 WAY-437
- foundations/decisions.md:12364-12410 WAY-385
- foundations/invariants.md:562-570 audit-count-refuses-record-links
- foundations/part_map.md:131-145 process-audit
- foundations/decisions.md:10063-10114 WAY-438

The frozen task is `.runs/task-cycles/audit-drop-two-measures/task.md`; read the passages of it your *Read* names. Choices of the plan that your slice names are under *Choices* in `.runs/task-cycles/audit-drop-two-measures/plan.md`; read that section alone where your *Goal* cites a choice.

Current ranges of code your *Read* names, after the earlier slices: `process-audit/test_audit_count.py:1-430` helpers, `:769-920` CraftedInput, `:1239-2044` the class Cost (the fix rounds); `task-cycle/record_template.md:60-89` Review rounds; the item *Corrections after the request opened* at `:253`. Read only the report files your handoff names: none of another agent.


