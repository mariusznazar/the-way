# Author report — return step

**Status:** done

## Commit and files

- `814998b2` — State in WAY-429 which lines of a block the handoff script warns of (on `631ad9e6`)
- `foundations/decisions.md`: 4 lines added, 3 removed

## Corrected

WAY-429 said the script warns of "each line of either block after whose words nothing stands". The code warns only of a line that counts for a row the copied section names (*To do* 4 of the task says the same), and counts dashes after the words as nothing. The sentence now says both.

- WAY-429 — `the cycle's` (holds rows 1 and 2). EN: A slice's handoff carries under its section of the plan a block for the settlement rows and a second block for the foundation-entry rows of the plan that the section names, and the script warns, without changing its exit code, of each such line that has nothing after its words. PL: Zlecenie agenta kawałka niesie pod sekcją planu blok dla wierszy ustaleń i drugi blok dla wierszy wpisów fundamentu z planu, które sekcja nazywa, a skrypt ostrzega o każdej takiej linii, po której słowach nic nie stoi, bez zmiany kodu wyjścia.
- WAY-148 — `the cycle's`, unchanged in this step: the question of the block moved to WAY-429.

The pair of examples of WAY-429 covers only what no test holds (the orchestrator writing the identifier or `no entry` and leaving the section as the plan wrote it), so nothing was removed from it.

## Where each settlement went

| Row | Place |
|---|---|
| 1 | WAY-429, binding sentences (not a sentence of WAY-148: it does not fit, WAY-05) |
| 2 | WAY-429, binding sentences (the same reason) |
| 3 | `task-cycle/skill/foundation_step.md` |
| 4 | `task-cycle/change/SKILL.md` and `task-cycle/skill/planning.md` |

No row was missed. The cycle has no plan, so no entry has a plan row. No environment fact, glossary entry or invariant is written: the change rests on no source outside the product, uses no word that needs an entry, and neither the task, a decision nor the human sets a new rule for an invariant. No choice beyond those rows that binds after the merge needs an entry.

## Compared with the code

- Changed: WAY-429, WAY-148.
- Named by the task: WAY-148, WAY-344, WAY-394, WAY-12, WAY-424, WAY-150 — all match, WAY-429 corrected as above. For WAY-344: the reworked reading of the plan checks its heading, table and both columns, each missing one ending with exit code 2.
- Found by search: WAY-05, WAY-134 — match.
- Part map, `task-cycle`: its files and dependencies are unchanged by the change.

## Checks

| Command | Exit |
|---|---|
| `python -B elements/common/foundation_check.py` | 0 (0 errors) |
| `python -B -m unittest discover -s task-cycle -p test_handoff_rows_check.py` | 0 (61 tests) |
| `python -B -m unittest discover -s task-cycle -p test_tracked_files_private_paths.py` | 0 |

Not run: the whole gate (kept from the author); the `task-cycle` directory again, since this step changed one decision sentence and no code.

## Own-work check

- Requirement most likely unmet: the reworded sentence breaks a limit of WAY-05 or the quotation of a `decision:` line.
- Check: the foundation check, which counts both; 0 errors.

## Other places that state what changed

- The one search by the names and words the change's code adds, across `foundations/` ("Foundation entries", "warns", "warning") and, earlier in the step, across tracked files ("copied section", "`no entry`", "fits by ranges", "changes by search", "one sentence of its meaning", the report of the foundation step) and the glossary and part map ("handoff", "slice", "block").
- Changed: WAY-429. No other place states what was altered: WAY-429's *Verification* and *Rationale*, the head of the script and `planning.md` already agree with the code.

**Defects left uncorrected:** none

**Unread material:** none

**Searches not found or unclear:** none

## Working copies

`.runs/author/` of the worktree (an edit script and the output of the foundation check): removed.
