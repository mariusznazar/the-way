# Author report — rejected-ways-and-rule-reasons

**Status:** done

## Commits and files

One commit on `task/rejected-ways-and-rule-reasons`: "Make Rejected follow the source of each sentence and add reason unknown for rules with no source".

- `elements/decisions/template.md` (+13/-5): skeleton line of *Rejected* admits the joined form; the `the cycle's` bullet is limited to an entry the cycle writes whole on its own; new bullet "The *Rejected* follows the source of each part ..." (changed sentence keeps old ways of untouched parts; row sentence adds the row's ways; own sentence adds a line `unknown`; rewritten sentence keeps old ways except the one the new wording takes, and gains row ways or the `unknown` line; new mixed entry takes the same mix; whole-field `unknown` only for an entry written whole by the cycle).
- `product-guidelines/template.md` (+8/-1): the `reason unknown` rule after the WAY-168 sentence.
- `product-guidelines/styleguide/template.md` (+5/-1): the list of a screen's rules follows that rule; a screen whose rules all stand in decisions and general rules writes the list as `none`.
- `foundations/decisions.md` (WAY-134, WAY-07, WAY-168 edited in place).

## Entries (foundation step, by `elements/decisions/skill/SKILL.md` and `foundation_step.md`)

- WAY-134 — row 1. EN: a decision written from a row, or a sentence a row writes, takes the ways the row's source keeps, and a sentence the cycle writes on its own takes the line `unknown`. PL: decyzja pisana z wiersza albo zdanie wpisane przez wiersz dostaje drogi odrzucone zachowane przez źródło wiersza, a zdanie pisane przez cykl samodzielnie dostaje linię `unknown`. Verification and Rationale extended, Rejected gained two ways from the row's source (Context: "Odrzucone w sesji przeglądu"). The whole-field-`unknown`-only-for-own-entry part sits in the template (WAY-134's 600-word limit; the check first reported 617, then 603, cut to pass).
- WAY-07 — row 2. EN: a sentence a change rewrites keeps the ways not chosen that its *Rejected* holds, except the one the new wording takes. PL: zdanie przepisane przez zmianę zachowuje odrzucone drogi poza tą, którą przyjmuje nowe brzmienie. Rejected gained the way from question 1's *Not chosen*.
- WAY-168 — rows 3, 4, 5. EN: a rule with *Decision* `none` gets its reason written by a change only where the agent set the rule; for a rule the change does not set, or one from a human's settlement with no reason, and with no source, the reason reads `reason unknown` and the reason the agent would give goes to the human as a question. PL: powód reguły z *Decision* `none` pisze zmiana tylko dla reguły ustalonej przez agenta; dla reguły, której zmiana nie ustanawia, albo z ustalenia człowieka bez powodu, bez źródła, powód brzmi `reason unknown`, a powód, który agent by podał, idzie do człowieka jako pytanie. Added as a second paragraph (own part of the entry's question, WAY-05), Verification and Rationale extended, Rejected gained the three *Not chosen* ways of questions 2–4.

No entry is marked `the cycle's`: every sentence came from a row. Rationale sentences I added in WAY-134, WAY-07 and WAY-168 are the writer's wording of the rows' meaning.

WAY-422 unchanged, as the task says. No pair of examples added.

## Checks

- `python -B elements/common/foundation_check.py` — exit 0, "0 errors" (before the trim of WAY-134 it reported 1 error, binding sentences 617 words, then 603; fixed to pass).
- `python -B gate/run_tests.py elements/common` — exit 0, 329 tests OK (158 s).
- `python -B gate/run_tests.py product-guidelines` — exit 0, 14 tests OK.
- Not run: the whole gate (orchestrator's). `gate/run_tests.py elements` and `.../elements/decisions`, `foundations` found no tests (exit 1, "no test found"); no test reads the changed template sentences (only `elements/common/test_guidelines_place.py` mentions the templates, and it passed).
- Own-work check: requirement most likely missed — the 600-word limit of WAY-134 and the wording carrying rows 1–5. The foundation check counts the words (passed at 0 errors); I re-read each entry against the rows.

## Walkthrough

Alters no behaviour a user sees in a running product: only templates and foundation text.

## Unread material

- `foundations/part_map.md` and the invariants index were not read; no part-map change, and the foundation check passed. `elements/decisions/skill/projected.md`, `product-guidelines/coding/SKILL.md`, `product-guidelines/styleguide/audit.md` not read (not needed). `guidelines/coding.md`, `guidelines/testing.md` not read (no code or test changed). `elements/common/rules.md` and `elements/decisions/examples.md` not read whole (the skill's step 1 names them; the foundation check passed and no entry added).
- Read in part: `elements/common/way_of_working.md` (steps 1–4 and "Reading the foundation" only).

## Searches not found or unclear

- none. (The handoff's line numbers matched the files.)

## Reaches beyond the dispatch

- `elements/decisions/skill/read.md`, `decide_entry.md`, `elements/common/way_of_working.md` (the skill names them).

## Choices

- WAY-168's new rule is a second paragraph, not a fourth sentence in the first: the first paragraph already has three sentences (WAY-05).
- The whole-field-`unknown` rule is left in the template and in WAY-134's Verification, not in WAY-134's binding sentences, to stay under 600 words. Cost if wrong: a reviewer may want it in the binding part, which needs a split (WAY-05).
- WAY-134's *Rejected* additions: the two ways of the session review (only-one-sentence rule; old ways kept when the change leaves the question untouched).
- The skeleton line reads `... | unknown | those joined, each for the part of the decision it concerns`.

## Other places that state what changed

Searched (rg -U over git-listed files) for "rejected options/ways", "ways not chosen", `unknown` near Rejected, "reason unknown", "its (short) reason", "carries its reason" in each place of the repository outside `foundations/decisions.md`. Found: `task-cycle/skill/foundation_step.md` (says an entry marked `the cycle's` takes *Rejected* "as that template gives" — still true, unchanged); `project-level/task/*`, `project-level/lead/conversation_template.md` (ways not chosen carried in task documents — a different matter); `task-cycle/skill/request_template.md` and the product-guidelines skills (reasons of departures, not rules with *Decision* `none`). Changed: none beyond the files above. WAY-422 ("each with its reason") is covered by the derivation from WAY-168, unchanged.

Working copies: none made.
