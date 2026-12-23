# Handoff: review of slice 9

Method: `task-cycle/review/SKILL.md` in the worktree (review of a slice, number 9).
Range to review: 611539ea..HEAD of the worktree (name the head in your report).
The author's report: `.runs/task-cycles/audit-drop-two-measures/reports/executor-9-report.md`.
Your directory for working copies: `.runs/review-slice-9/`
Report: `.runs/task-cycles/audit-drop-two-measures/reports/review-slice-9-report.md`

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

The executor's full run of `test_audit_count.py` came before its last edits of comments and one docstring. It names three *Verification* fields of `foundations/decisions.md` that now read wrong; they are outside the range, and the return step of the cycle corrects them. Judge the comparison of its report (`reports/executor-9-analysis.txt`) against the *Acceptance criteria* of the task; you may rely on it without repeating the long runs where its method holds.

## The selection the executor got

## Answers of the two questions at start

- Trust boundary: yes — the audit scripts read records of cycles from git history; see the *Risk* of your slice.
- Irreversible operation: no.

The-way has no walk through a running product (WAY-437): where your slice changes a script that reads records of cycles, give in your report the result of its run on a real record, or why it was not run. Run long test files in the background (`run_in_background`).

## Your slice (copied from plan.md)

### Slice 9 — An incomplete cost enters no median, and the shares are compared on real records

- **Goal:** A cost that Slice 8 marks incomplete, because the report of the stages holds no turn of a
  correction after the human's remarks, enters no median of the cost, no Q3 and no comparison before
  and after a fix. Choice 3: "Each table that gives a median cost has the column `Cycles left out,
  cost incomplete` beside it, `0` where none was left out." `Cycles with a known cost` counts the
  costs of the median alone. The head of `audit_count.py`, the text of the result and
  `process-audit/SKILL.md` describe the mark `(incomplete)`, the value `Complete cost` of *Unknown
  values*, the column and what the session says of them. Each test that holds a sentence of WAY-337,
  WAY-339 or WAY-417 carries its line `decision:`.

  The executor then makes the comparison of the acceptance criteria once, on the real records of
  the-way and loop2, and gives its result in the report. It sets the command as the change leaves it
  against the command at the plan's base, d4770acb, both with today's price list, each with a
  locations file whose key `audit_results` names a directory of its own in the executor's directory
  for working copies. Nothing is written into the directory of the audit's results, and the report
  names the keys and no path that they hold. It shows that:
  - for each cycle whose share is known at the base, the sum of the two shares, or the share after a
    review alone where the one after the human's remarks is unknown, equals that share, compared as
    unrounded values;
  - eight cycles gain a share: `mapy`, `przyciecie-komentarzy`, `siedziba-i-postac`,
    `testy-karty-i-python`, `ci-przy-pr`, `przywrocic-decyzje-drogi-agenta`, `spotkanie-rzemieslnika`
    (after a review alone) and `installer-preview-ignores-line-endings`;
  - exactly `wiedza` and `odrzucony-zapis-bez-utraty` are marked incomplete.

  A cycle whose record came after 2026-12-22, when the task counted these lists, is reported apart.
  A difference among the earlier cycles is reported with its cause and is never settled by a name of
  a cycle in the code. `task-cycle/cycle_stages.py` and `task-cycle/stage_transcripts.py` are not
  changed.
- **Change:** `process-audit/series_summary.py` · `process-audit/version_analysis.py` ·
  `process-audit/audit_report.py` · `process-audit/audit_count.py` · `process-audit/SKILL.md` ·
  `process-audit/test_series_summary.py` · `process-audit/test_process_versions.py`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:43-66` To do, items 3-5 ·
  `.runs/task-cycles/audit-drop-two-measures/task.md:72-86` Acceptance criteria and the first question ·
  `.runs/task-cycles/audit-drop-two-measures/task.md:99-111` Context ·
  `foundations/decisions.md:9608-9670` WAY-337 · `foundations/decisions.md:9672-9844` WAY-339 ·
  `foundations/decisions.md:10123-10166` WAY-417 · `foundations/decisions.md:8160-8195` WAY-437 ·
  `foundations/part_map.md:131-145` process-audit ·
  `process-audit/test_process_versions.py:1-160` helpers ·
  `process-audit/test_process_versions.py:1895-2030` CostFalls and the helpers of SeriesImages ·
  `process-audit/test_process_versions.py:2202-2362` the comparisons of the cost ·
  `guidelines/coding.md` · `guidelines/coding-measuring-report.md` ·
  `guidelines/coding-shared-module.md` · `guidelines/testing.md` · `guidelines/prose.md`
- **Model:** same — the comparison on real records asks for a diagnosis of every difference
- **Risk:** trust boundary — `process-audit/audit_count.py`, of which only the description at its
  head changes
- **Checks:** first a failing test in `process-audit/test_series_summary.py`: a median, a Q3 and a
  comparison leave the marked cycle out and count it. Then
  `python -B process-audit/test_series_summary.py`;
  `python -B -m unittest discover -s process-audit -p test_process_versions.py` in the background;
  `python -B process-audit/test_audit_count.py` in the background;
  `python -B agent-instructions/test_size_invariant.py`;
  `python -B elements/common/foundation_check.py`; the two runs of the comparison in the background
  (`python -B process-audit/audit_count.py --locations <file>`), about five minutes each;
  `git diff --quiet d4770acb -- task-cycle/cycle_stages.py task-cycle/stage_transcripts.py`.
- **Depends on:** Slice 8 · Foundation entries, rows 5, 12 and 14

Rows of the task's *Settlements to record* that the section above names:
- Settlements to record, row 5 — Koszt cyklu, w którego raporcie etapów brakuje całej poprawki po uwagach człowieka, jest pokazany jako niepełny i nie wchodzi do median ani porównań, a przy medianie stoi liczba pominiętych cykli. — WAY-337

Rows of the plan's *Foundation entries* that the section above names:
- Foundation entries, row 5 — WAY-337: a cost that lacks a whole correction is shown as incomplete and stays out of medians and comparisons, with the number of cycles left out — WAY-337
- Foundation entries, row 12 — WAY-339: the times of the gate, the script that records them and the test runner go, as a measure and as the start of a series; an incomplete cost enters no comparison — WAY-339
- Foundation entries, row 14 — WAY-417: Q1 and the fall of a gate time go; Q2 and Q3 keep their names; the median cost leaves out incomplete costs; the relation to WAY-404 goes — WAY-417

## Current ranges of the entries of your *Read* (they replace the line numbers above for foundations files)

- foundations/decisions.md:9607-9708 WAY-337
- foundations/decisions.md:9710-9847 WAY-339
- foundations/decisions.md:9965-9996 WAY-417
- foundations/decisions.md:8160-8195 WAY-437
- foundations/part_map.md:131-145 process-audit
- foundations/decisions.md:10063-10114 WAY-438

The frozen task is `.runs/task-cycles/audit-drop-two-measures/task.md`; read the passages of it your *Read* names. Choices of the plan that your slice names are under *Choices* in `.runs/task-cycles/audit-drop-two-measures/plan.md`; read that section alone where your *Goal* cites a choice.

Current first lines of the classes of `process-audit/test_process_versions.py`, which replace the line numbers your *Read* names for it: 58:class VersionsCase(AuditCountCase): 98:class ProcessVersions(VersionsCase): 870:class MeasureVersions(VersionsCase): 1305:class CostFalls(unittest.TestCase): 1340:class SeriesImages(VersionsCase): 1520:class SeriesComparisons(VersionsCase): 
Known from the earlier slices: on the real records the two shares, rounded apart, add up to the old share within 0.1 in 10 cycles, so compare unrounded values, as your *Goal* says (call the reading of the records from a script of your own directory where the result's text is not enough). The run of Slice 6 found 9 cycles that gain a share where the task counted 8: name which cycles gain one and why each differs from the task's list. Slice 8 marked exactly `wiedza` and `odrzucony-zapis-bez-utraty`. Read only the report files your handoff names: none of another agent.


