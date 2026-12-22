# Fix report: the Minor findings of the review of the whole change, `prose-guidelines`

**Status:** done

Range: `9c648a1b..64b3f840` on `task/prose-guidelines`, not pushed.

- `7c1de09b` — the three findings
- `64b3f840` — rewrap of two long lines that the first fix commit still left

Files (added / removed): `foundations/decisions.md` 17 / 15, then 6 / 6; `guidelines/prose.md` 2 / 1.

## Findings

1. **Sources in the *Rationale* of WAY-433: fixed.** It names both: the author's notes on his own style, and rules for agents that write Polish text to an issue tracker and a wiki. The sentence on readers and the dash is given to the second alone. No path or title. In *Rejected* of the same entry, "the source's" became "a source's" three times, since the entry now names two sources.
2. **WAY-09: fixed.** *Rationale* says "code, tests and prose"; the altered sentence is split in two, with the identifier at its end. *Rejected* gains one sentence: "For the guidelines of prose: the rules of writing whole in the root instruction file - they load into every session, even when nobody writes a text (WAY-128)." The older sentences of the field are unchanged.
3. **Wrapping: fixed** in `foundations/decisions.md` and `guidelines/prose.md`.

## Choices (rejected way; cost if wrong)

- WAY-09 *Rejected* takes a way of row 1 (question 1 of the task, which *Decisions in play* says covers this change) rather than the line `unknown`. The other way of that question, rules in the part of the process that products take, stays in WAY-430 alone, since it is about whom the rules bind. Cost if wrong: one sentence to swap for `unknown`.
- WAY-09 keeps the mark `the cycle's` from the author report. The other marks and the added pairs of examples are unchanged, and no binding sentence changed its words.

## Checks

- `python -B elements/common/foundation_check.py` — exit 0, `0 errors` (after each commit's edit)
- `python -B instruction-files/check_instructions.py` — exit 0, `0 error, 0 warn, 6 info`
- `python -B gate/run_tests.py elements/common` — exit 0, 329 tests (before the second rewrap)
- `python -B gate/run_tests.py agent-instructions` — exit 0, 53 tests (also on `64b3f840`)
- Command of the dash rule, on `7c1de09b`: the same lines as before the fix (headings of form, the quoted *Bad* line, the command). The second commit adds no dash.
- Not run: the full gate (the handoff forbids it); `elements/common` again after the second rewrap, which moves line breaks only.

## Other places that state what changed

Searched for "private notes", "code and tests" and "the source's" in `foundations/`, `guidelines/`, `README.md` and `AGENTS.md`, on the lines of the entries this change writes and of WAY-09. The description of the sources stands in WAY-433 alone. "code and tests" about the-way's guidelines stands elsewhere only in the old sentence of the part map and in places that speak of coding and testing alone, as the author report lists. No code was taken over.

## Defects left uncorrected

none

## Reaches beyond the dispatch

none

## Working copies

`.runs/author/` held two edit scripts and one check log. It is removed.

## Unread material

none

## Searches not found or unclear

none
