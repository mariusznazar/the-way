# Return step report - full-run-in-ci

**Status:** done

Nothing needed a correction. No file changed and no commit was made; the head stays `14f71f9a`.

## Compared with the code

- WAY-16 (the entry the change alters) against `installation/install.py` (`product_guidance`): matches. The block adds "on the last commit pushed to the request", which WAY-16 does not state, as the first report gives under choice 3.
- WAY-160 and WAY-418 (named by the task): WAY-160 matches WAY-16's new paragraphs. WAY-418 is unaffected.
- Part map, part `installation`: no new file or dependency, and the surface `installation-command` keeps its meaning.
- Glossary entry `gate`: unaffected.

## Settlements and places

| Row of *Settlements to record* | Place |
|---|---|
| 1 - who makes the full run, by whether CI runs on the request | WAY-16, binding sentences |
| 2 - CI with no result within 30 minutes | WAY-16, binding sentences |

WAY-16 stays marked `the cycle's` for the sentence on the orchestrator, added in the fix. The return step adds no environment fact, glossary term or further entry: the change rests on no new outside source, gives no word a new meaning and makes no further choice that binds after the merge. No pair of examples was added or removed, and WAY-16's *Verification* holds no description of tests.

## Parts and their checks:

WAY-16, the sentences the change writes. The test is `test_guidance_names_no_commit_and_covers_the_product_rules` in `installation/test_install.py`; it holds what the block tells agents.

| Part | Check |
|---|---|
| Where CI runs on a merge request, its run is the full run before the merge | the test, first `decision:` line |
| No full run before the merge is required on the machine where the change is made | the test, same line and sentence |
| Where CI does not run for a merge, whoever makes the change runs the command | the test, second line |
| Where CI gives no result within 30 minutes of the push, whoever makes the change runs it and says so | the test, third line |
| In a task cycle the orchestrator runs the command in those cases | unchecked, named in *Verification* |

No invariant was taken away from a part.

## Checks

- `python -B elements/common/foundation_check.py`: exit 0.
- No tests run: the step changed nothing.

## Other places that state what changed

The searches of the first two reports were reused. Searched besides them, over tracked files with `rg -U`: "30 minutes", "gives no result", "does not answer", "pushed last", "last commit pushed", "local merge", "merged locally", "where the change is made". Nothing to change: the hits in `task-cycle/` and in WAY-160 state the cycle's own rule, `agent-instructions/README.md` states the-way's own route, and both agree with the change.

## Defects left uncorrected

none

## Own-work check

Requirement: each binding part the change writes has a check or is named as unchecked. Check: the table above against the three `decision:` lines and *Verification*. All five parts are covered.

## Walk

the-way has no walk; the change alters no script that reads records.

## Choices

none

## Reaches beyond the dispatch

The glossary entry `gate`, the part map entry `installation` and the two passages of `agent-instructions/README.md` that the search found: read to compare.

## Working copies

none

## Unread material

none

## Searches not found or unclear

none
