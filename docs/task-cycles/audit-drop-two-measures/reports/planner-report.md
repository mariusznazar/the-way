# Report: planner

- **Status:** done with concerns
- **Plan:** `.runs/task-cycles/audit-drop-two-measures/plan.md`, nine slices
- **Size report:** `.runs/task-cycles/audit-drop-two-measures/plan-size.md`. The script ended with exit
  code 0. Slices 1, 3 and 5 fit. Slices 2, 4, 6, 7 and 8 fit by ranges of
  `process-audit/test_audit_count.py`, and Slice 9 by ranges of
  `process-audit/test_process_versions.py`. Slice 7 stands nearest the limit, at about 145,000 of
  150,000 tokens.
- **Open design choice:** none found. The task settles the rules, the exceptions and the places. The
  choices the plan makes are names, places of texts and the division, listed under *Choices*.
- **Reserved choice:** none.

## Checks made

- `python -B task-cycle/slice_size.py <plan>`: exit code 0.
- `python -B task-cycle/handoff_rows_check.py <a trial handoff of all nine sections> <task> <plan>
  --fix`: every table row that the sections name was found; no warning of a row the plan lacks.
- `python -B elements/common/foundation_check.py` on the base: 0 errors.
- The commands of the *Checks* on the base: `test_series_summary.py` and `test_record_items.py` pass
  in about a second, and `test_process_versions.py` passes in 226 seconds.
  `test_process_versions.py` has no start of its own, so the plan runs it through `unittest
  discover`. `test_audit_count.py` passes in 378 seconds. The other commands of the *Checks* were not run on the base.
- `python -B process-audit/audit_count.py` on the real records of both repositories, on the base,
  with the results sent to my directory: exit code not read, 312 cycles in 2 of 2 repositories
  written, 5 minutes 10 seconds. 110 cycles have a known share and 295 a known cost. The task
  counted 309 cycles and 109 shares on 2026-12-22, so three cycles came since. All ten cycles that
  the acceptance criteria name are in the count, each with a known cost and an unknown share. Nothing
  was written into the directory of the audit's results.

## Concerns

1. **The check of the foundation fails from the foundation step until Slice 5.** The withdrawals of
   WAY-404 and WAY-405 and the changed sentences stand before the code and the texts that name them.
   Slices 1-4 say so in their *Goal*, and their *Checks* read which files the errors name.
2. **A cycle with one correction recorded as a round and another not.** Today's share holds the
   recorded correction. By *To do* 4 the share after the human's remarks is then unknown, and the
   share after a review alone does not equal today's value, which the acceptance criteria ask.
   Proposed answer: keep the rule of *To do* 4 and let Slice 9 report such a cycle by name. I did not
   look whether one exists.
3. **The marked cycles.** The task's *Context* says that in three cycles the file of the remarks stands
   only elsewhere in the record, while the acceptance criteria expect exactly two incomplete costs.
   A handoff, the exception of `target-branch · none` or an older form may explain it. Slice 8 reports
   the marked cycles before Slice 9 builds on them. Proposed answer to a difference: a question to the
   orchestrator with the cycle's evidence, never a special case in the code.
4. **The part map.** `process-audit` lists `gate` under *Depends on*. After Slice 2 the audit names no
   file of `gate/`. The task does not name this entry, so it is no part of the plan's table. The return
   step should judge whether the dependency still holds.
5. **WAY-337 may pass the limits of WAY-05.** It takes over most of the new sentences. The task allows
   the division without a question. The orchestrator then adds the new entry's range to the *Read* of
   Slices 4-9.
6. **WAY-339** calls the cost and the share "the two numbers of WAY-337". With two shares the words no
   longer fit. About ten lines `decision:` quote that sentence; Slices 1 and 2 bring them to the new
   words.

## Guidelines

None found missing or uncertain. The change touches no user interface, so the styleguide's example of
the order of work does not apply.

## Reaches beyond the dispatch

- `task-cycle/skill/SKILL.md`, `task-cycle/skill/planning.md` and the first part of
  `task-cycle/skill/foundation_step.md`: how the foundation step and a slice's handoff use the plan.
- `foundations/decisions.md`: WAY-385 for the thresholds of size; WAY-435 and WAY-436, which the task
  names; the ranges alone of WAY-03, WAY-12, WAY-48 and WAY-235.
- `elements/common/foundation_check.py`, its description: what a withdrawn decision and a changed
  quotation give.
- `task-cycle/handoff_rows_check.py`, its description: the form in which a section names table rows.
- `~/.the-way/locations.json`: the keys the counting command needs, for the run above.

## Working copies

`.runs/planner/` held a locations file, the results of the run on real records and three small helper
files. I removed the directory. A scratch file of entries, `.runs/_dec.txt`, stood outside that
directory by my mistake; it is removed too. No worktree was made.

## Unread material

- `foundations/decisions.md`: every entry the dispatch names was read whole. WAY-05 was read after the
  plan was written; nothing in it changes the plan.
- `cycle.md` and `common_handoff.md` of the record: not read, as the dispatch asks.
- The tests of `process-audit/` were read by their classes and names and in part, to cut the slices;
  the dispatch does not name them.

## Searches not found or unclear

- The task's *To do* 5 does not say what holds where a handoff file cannot be read. The plan settles it
  as Choices 5 and 6.
- The task does not say which files count as "a report given in the description of the round". The plan
  settles it as Choice 4, and the comparison of Slice 9 shows whether it holds.

## Questions still open

None that the plan waits for.
