# Return step report: cut-by-independent-part

**Status:** done

## Commit and files

`03df47cbd422ffa32b5fecc4a1a5deed97112bb3` on `task/cut-by-independent-part`, on head `0c962f2851e5d8296cae20bdf3331b309c5a0acb`. Nothing pushed, no request.

| File | Added | Removed |
|---|---|---|
| `task-cycle/skill/SKILL.md` | 6 | 4 |
| `task-cycle/skill/correction.md` | 4 | 3 |

## What no longer matched, and its correction

1. **The retry of a slice against WAY-229.** `task-cycle/skill/SKILL.md` said that an executor returning the question of a move gets no retry, without condition. WAY-229 retries an executor that reports a failing check of its slice, and no decision narrows it for a move question, as WAY-410 does for a question about a test. The skill now says that the move question by itself calls for no retry (WAY-229 retries a blocked executor for a fact or permission only) and that an executor which also reports a failing check of its slice is retried. No decision changed. The way not taken: a sentence in WAY-365 that narrows WAY-229, which neither a row of the task nor its document carries.
2. **The correction of a blocked move question.** `task-cycle/skill/correction.md` said "resume the author" for it, though the question may come from a planner or a slice's executor, as `plan/SKILL.md` and `change/SKILL.md` give. The answer now goes to the agent that asked, resumed where the harness can, or else to a fresh agent of its stage. This was the item under Defects left uncorrected of the fix report; it is no review finding, and it states what the change altered.

## Where each settlement went

| Row | Place | Written by |
|---|---|---|
| 1 | WAY-365, `foundations/decisions.md` | foundation step |
| 2 | WAY-365 | foundation step |
| 3 | WAY-365 | foundation step |
| 4 | WAY-365 | foundation step |
| 5 | `guidelines/coding.md`, "Size of a function and a file", *Good* and *Bad*; no entry | foundation step |

This step writes no entry, no environment fact and no glossary term: the change rests on no source outside the product, and "move", "re-export" and "estimate" are used in their usual meaning. Entries, marks and the added pair of examples stand as in the author report.

The choices of the cycle that bind after the merge and are not rows (the planner's `blocked` status, the variant of the request for a move question) stand each in the skill or template that takes them, so none takes an entry.

## What was compared

- WAY-365 against `change/SKILL.md`, `plan/SKILL.md`, `skill/SKILL.md`, `guidelines/coding.md` and `request_template.md`: they match.
- The entries the task names (WAY-05, WAY-135, WAY-360, WAY-363, WAY-385): no sentence of them turned false.
- WAY-136, WAY-148, WAY-227, WAY-229, WAY-268, WAY-410, found by the search of the foundation: WAY-229 gave correction 1; the others match.
- Invariants `function-and-file-size`, `tracked-file-private-paths`, `own-foundation-check-report`, `outbound-link-reach`: none derives from WAY-365 and no script changed.
- Part map: the touched parts are decisions, task-cycle, agent-instructions and product-guidelines; the change adds no file, and its one new reach, from task-cycle to `elements/common/way_of_working.md`, is within *Depends on*.
- One search of `foundations/decisions.md`, `invariants.md`, `glossary.md` and `part_map.md` by the names and words the change adds: "re-export", "estimat", "split off", "blocked draft", "stops the cycle", "cycle stops", "planner returns", "move of", "move made", "a part".

## Checks

| Command | Exit |
|---|---|
| `python -B elements/common/foundation_check.py` (before and after the commit) | 0, "0 errors" |
| `python -B instruction-files/check_instructions.py` | 0 error, 0 warn, 5 info |
| `python -B -m unittest test_skill_entry_points`, `test_instruction_files` (in `agent-instructions/`) | 0, 0 |
| `python -B -m unittest test_request_check`, `test_handoff_rows_check`, `test_tracked_files_private_paths` (in `task-cycle/`) | 0, 0, 0 |
| `python -B -m unittest test_skill_references` (in `product-guidelines/`) | 0 |
| `python -B -m unittest test_skills_reach_the_way_sessions` (in `gate/`) | 0 |
| `python -B -m unittest test_element_directory_contents` (in `elements/common/`) | 0 |

The unit tests ran before the commit, after the edits; a later rewrap of one paragraph of `skill/SKILL.md` changed no word. Not run: the full suite (the cycle's run). No test was written: instructions to agents.

## Own-work check

Requirement judged most likely unmet: the handling of a move question agrees with the current decisions. Check: WAY-229 read whole against the two sentences of `skill/SKILL.md`; after the correction each retry the skill gives or withholds is one of WAY-229's cases.

## Walk through the running product

The change alters no behaviour a user sees in a running product: instructions to agents, one decision and guidelines.

## Other places that state what changed

Searched: "resume the author", "gets no retry", and the foundation words listed above. Changed: the two files above. Named only: none.

Repeats of code: none.

## Reaches beyond the dispatch

- WAY-148, WAY-227, WAY-229, WAY-268, WAY-410 (binding sentences; WAY-229 whole), found by the search.

## Working copies

`.runs/author/` held two edit scripts; removed.

## Unread material

- none

## Searches not found or unclear

- none
