# Return step report

**Status:** done

## Commit

- `a774f2bf` Say which boundary the testing audit lists and whose measurements two rationales rest on (`foundations/decisions.md`, +22 -20; `0267145c..a774f2bf`). This commit follows the reviewed head.

## What was corrected

| Entry | What did not match | Correction | Marker |
|---|---|---|---|
| `WAY-235`, second paragraph (binding) | "a boundary of this kind" read as the boundary of the data on the user's side, while the audit skill (`product-guidelines/testing/audit.md`) lists every boundary that loses the only copy with no decision | says "a boundary that loses the only copy" | the cycle's (as before) |
| `WAY-423`, *Rationale* | it rested on the product's own reading of one product without saying so | says what was seen, that it is the product's own audit and that its record is not open | the cycle's (as before) |
| `WAY-420`, *Rejected* | "the repeat that prompted this" told how the decision was reached; "repeats are few" gave no conditions | the account of how it was reached is gone; the measurement says what was measured, that it is the product's own and that its record is not open | the cycle's (as before) |

The source of the figure in `WAY-420` is the frozen task's *Context* (1,22% of the lines of one product's source). Meaning for the list of the request is unchanged: the entry sentences of the author report still hold.

## Where each settlement went

| Row of *Settlements to record* | Place |
|---|---|
| 1 | `WAY-423` (decision), with the rule's text in `product-guidelines/coding/template.md` |
| 2 | `WAY-424` (decision), with the rule in `guidelines/coding.md` |
| 3 | `WAY-420` (sentences of the decision), with `task-cycle/change/SKILL.md`, `change/fix.md`, `skill/planning.md`, `skill/SKILL.md` |
| 4 | `WAY-235` (sentences), with the testing template, `settle.md`, `audit.md` and `guidelines/testing.md` |
| 5 | `WAY-235` (sentences), with the same texts |

No row and no projected entry was missed by the foundation step.

## Comparison

- **Entries the change writes or changes** (`WAY-235`, `WAY-360`, `WAY-420`, `WAY-423`, `WAY-424`): compared with the texts and the descriptions that carry them; the one mismatch is the `WAY-235` row above.
- **Entries the task names** (`WAY-02`, `WAY-13`, `WAY-168`, `WAY-173`, `WAY-198`, `WAY-379`, `WAY-392`): nothing they state was made false. The *Scope* of `WAY-379` and `WAY-392` needs no new part, since no part gained its first code or test.
- **Own search:** by "duplicate", "repeat", "shared helper", "taken over", "exemplar", "refused data", "crafted input", "saved game", "code comment", "doc comment", "docstring", "required headings" over the files git tracks (the log searched by entry, apart from *Rationale* and *Rejected*), and `README.md` and `agent-instructions/README.md` by "comment", "trust boundary", "guidelines" and "copy". No further place states the old thing.
- **Part map:** the parts touched keep their files, dependencies, responsibilities and trust boundaries; no new import, no new file.
- **Glossary:** no entry. "repeat" is used as anyone reads it, and the narrower "sender" of `WAY-235` is defined in its own sentence, so no sentence reads differently (`WAY-95`).
- **Environment facts:** none. The change rests on no source outside the product; the loop2 audit is the product's own.
- **Pairs of examples:** no test holds a part of a sentence of these decisions, so every pair stays and no clause `tests:` changes.
- **Invariants:** none written; the task, a decision and the human set none.
- **Choices that bind after the merge:** each already stands in a decision, a skill or a guidelines file; no new entry.

## Checks

| Command | Exit |
|---|---|
| `python -B elements/common/foundation_check.py` | 0 |
| `python -B task-cycle/tracked_private_paths_check.py tracked-file-private-paths` | 0 |

Test directories were not run again: the commit changes prose of the decision log only. The whole gate was not run.

**Own-work check:** the requirement most at risk is that the three edits change no meaning beyond the rows; read row 4 against the new words of `WAY-235` (every boundary that loses the only copy), and the diff shows no other binding sentence altered.

## Walk through the running product

The return step alters no behaviour a user sees: it changes the wording of three decision entries.

## Reach beyond the dispatch

- `WAY-11`, `WAY-36`, `WAY-95`, `WAY-161` and the headings of the glossary, to judge what the return step writes.

## Other places that state what changed

none

## Working copies

none made

## Unread material

none

## Searches not found or unclear

none
