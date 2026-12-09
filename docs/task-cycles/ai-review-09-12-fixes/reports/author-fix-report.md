# Author fix report — ai-review-09-12-fixes (M1, M2)

**Status:** done

## Commits and files

- `233eaec5` "Name the kinds of change that are no rule alike in both skills and attach the cited section to the search alone" (range `b347b850..233eaec5`).
- `task-cycle/change/SKILL.md` — +4 −4 (the new passage, lines 47–51, reflowed).
- `task-cycle/review/SKILL.md` — +2 −2 (lines 44–46).

## Findings

- **M1 — fixed.** Used the reviewer's wordings, which sit inside the task's answers. Change skill: "Where what changed is a rule or a principle and not a count, a name, a list or a path, other places state it in other words: …", the four kinds in the order of the sentence before it (line 40) and of the review skill. Review skill: "repeat the search, as section 1 of `task-cycle/change/SKILL.md` gives it, before you rely on it: by the old value alone where a count, a name, a list or a path changed, by the distinctive words of the rule where a rule or a principle changed" — the reference to section 1 now governs only "repeat the search", and "by the old value alone" stands as the review skill's own words (the task's answer to question 3). The rest of both passages is unchanged. Lines stay at the width of their neighbours (checked by `awk 'length>101'`: only lines outside the passages exceed it, as before).
- **M2 — fixed here, in the report, as the finding asks.** The change alters no behaviour a user sees in the running product, because it adds two passages of prose to two skill files that agents read and changes no script, test or output of the-way; so there is no walk of `walkthrough.md`.

## Checks

- `python -B instruction-files/check_instructions.py .` — exit 0, "0 error, 0 warn, 5 info" (the check of instruction files that the own-work check named, rerun after the edit).
- Search for the other places that state what the passages say, `git ls-files -z -- ':!.the-way' | xargs -0 rg -U -n` over "not a name or a count", "name, a count", "and not a count", "old value alone", "distinctive words": the hits are the four lines of the two passages only (`task-cycle/change/SKILL.md:47-48`, `task-cycle/review/SKILL.md:45-46`). No file states the old wording of the sentences ("not a name or a count") any more. Exit code of `rg` read from the printed matches, not from the pipeline (as the skill gives).
- Gate and full suite not run (not mine). No test: prose.

## Other places that state what changed

none beyond the two files of the fix. (`task-cycle/change/fix.md`, `task-cycle/skill/return_step.md` send to section 1 and repeat nothing of the passages; unchanged.)

## Defects left uncorrected

none (O1 was not given to this fix and not touched; `foundations/` untouched).

## Unread material

none beyond the handoff's own exclusions (`cycle.md` and other files of the cycle directory not read).

## Searches not found or unclear

none

## Choices

- Took the reviewer's wording for both passages rather than another: it closes M1 and uses the task's answers unchanged. Rejected: dropping "by the old value alone" from the review skill (task's answer 3 settles that search; cost if wrong: the reviewer's search would lose its stated form).

## Working copies

none made; none to remove.

## Problems observed

none.
