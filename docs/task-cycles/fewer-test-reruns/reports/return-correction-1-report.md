# Report: return step of correction 1

**Status:** done. No commit: nothing needed a correction. The head stays
`4b712168c6cd4705b6fb7d0cb9250d1f4b181bd2`. The range compared is
`7ee877981bb1d4e6e3aac85a20efd48679d7b0e0..4b712168c6cd4705b6fb7d0cb9250d1f4b181bd2`.

## Foundation compared with the correction

- **WAY-441:** agrees. The two new sentences for a plan's *Checks* give the rule its binding sentences
  hold for the agents that run the tests, with the same exception of a directory. It says nothing of
  the branch of a run, so the later deletion alters none of it.
- **WAY-160:** agrees. A plan's *Checks* still name no run of the gate. A run that is cancelled gave no
  result, and the final gate runs the same tests.
- **WAY-136:** agrees. The *Checks* of the slice that makes a test pass still hold the tests of the
  named file.
- **WAY-140 and WAY-269**, for the branch of a run: still true, also where a branch stays longer. The
  request's own branch holds no discarded commit.
- **Part map:** the part `task-cycle` is unchanged. The correction adds no file.

## What the step writes

- Decisions, invariants, environment facts, glossary terms, part map: none.
- Rows of *Settlements to record* and projected entries: none beyond WAY-441, which stands.
- Choice that binds after the merge: a run that cannot be cancelled keeps its branch. It is an
  instruction that stands in one skill file, so it gets no entry (WAY-293).

**Parts and their checks:** none. The correction writes and alters no binding sentence and takes away no
invariant.

## Checks

| Command | Exit code and result |
|---|---|
| `python -B elements/common/foundation_check.py` | 0, 0 errors |

No tests were run, since the step changes nothing. They passed on this head in the correction. The
full gate was not run.

**Own-work check:** the requirement most likely unmet was that no other place still states the old rule
on the deletion or on a plan's *Checks*. I ran the search below and read its hits. It showed none.

The-way has no walk through a running product (WAY-437).

## Other places that state what changed

- Searched the Markdown files of the repository, with any whitespace between words: `cancel`,
  `temporary branch`, `branch of a run`, `names tests by`, `no smaller selection`, `smallest
  selection`, and `*Checks*` in the decision log.
- Found nothing that states the old rule. Changed: none.
- Repeats of code: none.

**Defects left uncorrected:** none

## Reaches beyond the dispatch

None.

## Working copies

None made.

**Unread material:** none

**Searches not found or unclear:** none
