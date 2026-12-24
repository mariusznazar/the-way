PASS fc8cd754a050f8f2970da57176bfb72f7f7211bc

Review of the fix, range `d1d76a08..fc8cd754`.

## Findings of the findings file

1. **The new paragraph of WAY-148 has no check, and *Verification* does not say so** - **fixed**.
   *Verification* of WAY-148 (`foundations/decisions.md:6952-6954`) now says that no invariant and no
   test checks any part of the decision, which covers the four parts of the new paragraph. The
   definitions of the agent types now stand among the objects an agent compares. The statement is
   true by the rule of `elements/decisions/template.md`, under which a test counts only by its line
   `decision:`: no Python file has such a line for WAY-148, and `foundations/invariants.md` does not
   name it. The author's choice of no test is within what the finding offered. The entry keeps its
   pair of examples.

## New findings in the fix

none. The fix changes three lines of one field and no binding sentence, *Rationale* or *Rejected*. No other place states what it altered.

## Declined to judge

none

## Checks

| Command or method | Exit | Result |
|---|---|---|
| `git rev-parse HEAD` | 0 | the head of the range |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors, WAY-148 not listed |
| `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests |
| `git grep -n "WAY-148" -- '*.py' foundations/invariants.md` | 0 | three hits, none a line `decision:` or an invariant |
| search of the added lines for an em dash or an en dash | - | none |

Not run: the full gate, which is the orchestrator's.

## Reaches beyond the dispatch

none

## Working copies

none made

## Unread material

none

## Searches not found or unclear

none
