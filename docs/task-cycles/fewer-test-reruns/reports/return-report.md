# Report: return step

**Status:** done. No commit: nothing needed a correction. The head stays
`a31f5f5ab4c662755641e61079788015dd48b867`.

## Foundation compared with the code

- **WAY-441**, the entry the change writes, against `task-cycle/change/SKILL.md`,
  `task-cycle/review/SKILL.md`, `task-cycle/skill/SKILL.md` (steps 9 and 12),
  `task-cycle/skill/ordered_runs.md`, `task-cycle/skill/reserved_return.md`,
  `task-cycle/skill/request_template.md` and `task-cycle/record_template.md`: they agree.
- **WAY-160, WAY-255, WAY-136, WAY-148**, named by the task, stay true. The ordered runs go to CI, so
  the gate's run on the cycle's own system stays the orchestrator's (WAY-160). An agent that runs a
  long command still waits as WAY-255 gives, and a measurement it leaves is one it does not start.
- **WAY-164, WAY-261, WAY-421**, named by the first handoff, stay true. A red ordered run stays in the
  record (WAY-261).
- **Found by my search** and still true: WAY-16, WAY-140, WAY-161, WAY-162, WAY-229, WAY-253,
  WAY-269, WAY-375, WAY-438, WAY-439. The branch of a run lies in the product's own remote repository,
  so it is no effect outside it (WAY-140). The request's branch holds no discarded commit, as WAY-269
  asks.
- **Part map:** `task-cycle/**` takes in the new file `task-cycle/skill/ordered_runs.md`. The part's
  responsibility and dependencies are unchanged.

## What the step writes

- Decisions, invariants, environment facts, glossary terms, part map: none. The change rests on no
  source outside the product that the foundation lacks, and it uses no word in a meaning that needs an
  entry.
- Row 1 of *Settlements to record*: WAY-441, written in the foundation step.
- Projected entries: none carried by the task.
- Choices that bind after the merge: the branch of a run, the review of a fix after a late measurement
  and the record of a fix after a red ordered run. Each is an instruction that stands in one skill
  file, with its reason, so it gets no entry (WAY-293).

**Parts and their checks:** every part of WAY-441 is unchecked by an invariant or a test, and its
*Verification* says so for the whole decision and gives a pair of examples:

- the agents that run only tests named by their file, and the exception of a directory: unchecked;
- the orchestrator's runs in CI after a merge between slices and after the last slice: unchecked;
- a product with no start by hand: unchecked;
- the long measurement, left to the orchestrator: unchecked;
- the agent that waits, when it tunes numbers or has no place to order the measurement: unchecked.

No invariant was taken from a decision.

## Checks

| Command | Exit code and result |
|---|---|
| `python -B elements/common/foundation_check.py` | 0, 0 errors |

No tests were run, since the step changes nothing. The full gate was not run, as the handoff says.

**Own-work check:** the requirement most likely unmet was that no other entry still states the old
rule. I ran the search below and read its hits. It showed none.

The-way has no walk through a running product (WAY-437).

## Other places that state what changed

- Searched, with any whitespace between words, in the foundation, `project-level/`, `process-audit/`,
  `installation/README.md`, `README.md`, `guidelines/`, `product-guidelines/` and `task-cycle/`: `by
  file`, `whole directory`, `gate's run`, `full gate`, `full tests`, `full run`, `waits for`, `run
  branch`, `branch of a run`.
- Found nothing that states the old rule. Changed: none. The places in `task-cycle/plan/SKILL.md` and
  `task-cycle/skill/planning.md` that `reports/author-report.md` names stay for the other task.
- Repeats of code: none.

## Reaches beyond the dispatch

- `foundations/decisions.md`: WAY-140, WAY-161, WAY-162, WAY-375, for the branch of a run and the
  fixes with and without a review.
- `project-level/plan_state.py`, in part: whether a branch of a run disturbs the reading of a plan's
  state. I found nothing that it disturbs.

## Working copies

None made.

**Defects left uncorrected:** none

**Unread material:** none

**Searches not found or unclear:** none
