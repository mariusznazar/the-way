PASS 03df47cbd422ffa32b5fecc4a1a5deed97112bb3

# Review of the return step: cut-by-independent-part

Range `0c962f2851e5d8296cae20bdf3331b309c5a0acb..03df47cbd422ffa32b5fecc4a1a5deed97112bb3`, one commit
(`03df47cb`, "Bring the handling of a move question in line with the retry rule and the planner's
return"), two files: `task-cycle/skill/SKILL.md`, `task-cycle/skill/correction.md`.
`git rev-parse HEAD` in the worktree is the head given. The return step writes and corrects no
foundation entry; it is reviewed against the task, WAY-365, WAY-229 and WAY-410.

## Findings

### Critical

none

### Important

none

### Minor

1. `task-cycle/skill/correction.md:62-64` — "For a request the question of a move where no part can
   be split off blocked (WAY-365), the answer goes the same way to the agent that asked, resumed
   where the harness can, or else to a fresh agent of its stage, the planner included." "The same
   way" leans on the sentence before it ("the human's answer is the input: resume the author with
   it, and run what has not run on the code it leads to"), so a reader has to carry over by
   inference that the stages not run on the resulting code (for a planner: every slice, the review
   of the whole change, the return step) are run after the answer. The fresh agent's class of model
   is also left to the reader: for the one author `SKILL.md:491` says "a fresh author of the same
   class"; for a slice's executor or the planner the sentence says only "of its stage". Why it
   matters little: the meaning carried over is the only sensible one, and WAY-229 gives each stage's
   class, so an orchestrator is unlikely to act wrongly. A clause such as "…, the planner included,
   and run what has not run on the code it leads to" would remove the inference. Evidence: the
   text of lines 58-64.

## Checked claims of the return report

- **Correction 1, the retry of an executor that returns the move question
  (`task-cycle/skill/SKILL.md:350-351`, `:543-545`).** Before the step, sub-step 4 of step 9 said
  without condition that such an executor "gets no retry either". WAY-229 (read whole) retries an
  executor that "returns `blocked` for a fact or permission no source supplies, reports a failing
  check of its slice, or fails the orchestrator's mechanical check". The question of a move is no
  fact or permission, so it brings no retry by itself; but WAY-365 (read whole) holds no sentence
  about a retry, and the foundation's own way of narrowing WAY-229 is explicit — WAY-410 says "which
  narrows the retry of WAY-229" and carries `narrows WAY-229` in its *Relations*. WAY-365 does
  neither. So the unconditional "no retry" narrowed WAY-229 for an executor that also reports a
  failing check, which no decision does; the corrected text ("calls for no retry either; an
  executor that returns it and also reports a failing check of its slice gets the retry above
  (WAY-229)") is what the two decisions together give. The measure of a failing check in sub-step 4
  (a test that also fails on the slice's base is none) keeps this narrow: the unfinished part of a
  slice stopped at the move question does not count as a failing check, only something the
  executor broke does. The general paragraph (`:344-354`, "gets no retry of its own") agrees with
  sub-step 4 and with the summary at `:16-27`. Confirmed.
- **Correction 2, the answer to a blocked move question in a correction
  (`task-cycle/skill/correction.md:58-64`).** Before the step it said "resume the author" for the
  question of a move, though `task-cycle/plan/SKILL.md:227` has the planner return `blocked` with
  it and `task-cycle/change/SKILL.md:108-118` has every agent of that skill (author, slice's
  executor, fix, correction) return it. The old sentence stated as holding today something the
  change altered (who asks the question), which `task-cycle/skill/return_step.md` puts within the
  return step (WAY-420). The new text sends the answer to the agent that asked, the planner
  included. Confirmed, with the Minor finding above on its wording.
- **No entry written.** The rows of *Settlements to record* (1-4 to WAY-365, 5 to
  `guidelines/coding.md`) are untouched by this range; WAY-365 as it stands says what rows 1-4
  give. The two choices the report names as binding after the merge (the planner's `blocked`, the
  request's variant for a move question) stand in the skill and template that take them. No
  source outside the product is relied on. Agreed.
- **Other places stating what changed.** Repeated the search by the old value ("gets no retry",
  "resume the author") and by "question of a move" / "no part can be split off" across the
  worktree outside `.runs/`: the remaining places (`SKILL.md:22`, `:345-354`, `:543`;
  `correction.md:62`, `:82`; `planning.md:13`; `request_template.md:4`, `:229`;
  `change/SKILL.md:117`, `:292`; `plan/SKILL.md:227`; `guidelines/coding.md:102`;
  `elements/decisions/template.md:158`) state nothing that contradicts the corrected text;
  `request_template.md` holds no word on a retry or a resumption.

No changed invariant test in the range. No screenshot in the range. No code of a product; no test
special-casing to look for. No trust boundary, no irreversible operation (handoff: no, no).

## Declined to judge

none

## Checks

| Command | Exit |
|---|---|
| `git rev-parse HEAD` (worktree root) | 0, `03df47cbd422ffa32b5fecc4a1a5deed97112bb3` |
| `git log` / `git diff 0c962f28..03df47cb` | 0 |
| `python -B elements/common/foundation_check.py` | 0, "0 errors" |
| `python -B instruction-files/check_instructions.py` | 0, "0 error, 0 warn, 5 info" |
| `python -B -m unittest test_request_check test_handoff_rows_check` (in `task-cycle/`) | 0, 123 tests OK |
| `python -B -m unittest test_skill_entry_points test_instruction_files` (in `agent-instructions/`) | 0 |
| Manual: WAY-229, WAY-365, WAY-410 read whole against `SKILL.md:344-354`, `:529-545` and `correction.md:58-64` | as above |

No check ran longer than 15 minutes. Not run: the full suite (the cycle's own run).

## Reaches beyond the dispatch

- `task-cycle/skill/return_step.md`, whole — to judge whether correction 2 lies within the return step.
- `task-cycle/skill/SKILL.md:15-27`, `:300-354`, `:490-570` — the context of the two changed passages.
- `task-cycle/skill/correction.md`, whole — the context of the changed passage.
- `task-cycle/change/SKILL.md:100-122`, `:284-293`, and `task-cycle/plan/SKILL.md:216-231` — who returns `blocked` with the move question.
- `task-cycle/skill/request_template.md:222-236` and a search of it for "retry|resume" — whether the template states the old handling.
- A search of the worktree for "question of a move|move question|no part can be split off" — the other places.

## Working copies

none made.

## Unread material

none

## Searches not found or unclear

none
