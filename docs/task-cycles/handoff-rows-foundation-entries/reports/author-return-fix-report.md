# Author report — fix of the return step's finding

**Status:** done

## Commit and files

- `7bf76b70` — Give the planning route's warning sentence the two qualifications of WAY-429 (fix range starts at `814998b2`)

| File | Added | Removed |
|---|---|---|
| `foundations/decisions.md` | 6 | 6 |
| `task-cycle/skill/planning.md` | 4 | 4 |

## Findings

- **1, `planning.md` states the warning more broadly than WAY-429 — fixed.** The sentence now says the script warns of each line of either block "that counts for a row the section names and has nothing after its words but dashes", as WAY-429 and the head of the script say. In the same way, the *Verification* of WAY-429, which spoke of "a line with nothing after its words", now says "a line of a named row". My return report said `planning.md` already agreed with the code; that was wrong.

## Checks

| Command | Exit |
|---|---|
| `python -B elements/common/foundation_check.py` | 0 (0 errors) |
| `python -B -m unittest discover -s task-cycle -p test_handoff_rows_check.py` | 0 (61 tests) |
| `python -B gate/run_tests.py task-cycle` | 0 (659 tests, 2 skipped) |

No code changed, so no linter run. Not run: the whole gate (kept from the author).

## Own-work check

- Requirement most likely unmet: another file still states the warning without the qualifications.
- Check: the search below; no other place does. The hits in the *Rationale* and *Rejected* of WAY-429 are reasons, not statements of which lines are warned of, and the violating example of its pair speaks of a row whose entry stands.

## Choices

- The *Verification* clause qualified too, though the finding names `planning.md` alone. Cost if wrong: four words.

## Reaches beyond the dispatch

none

## Working copies

`.runs/author/` of the worktree (an edit script and the output of the foundation check): removed.

## Other places that state what changed

- Searched across tracked files, whitespace allowed between words: "warns of", "a warning for", "prints a warning", "after its words".
- Changed: `planning.md`, the *Verification* of WAY-429. The head of the script already carries both qualifications.

**Defects left uncorrected:** `task-cycle/skill/planning.md`, the same sentence, first half: "The script itself ends a line of the second block with the identifier that begins the row's cell *Entry*" — the script does so only for a line it writes (its head says so), not for a line already in the handoff. It restates the script and no entry.

**Unread material:** none

**Searches not found or unclear:** none
