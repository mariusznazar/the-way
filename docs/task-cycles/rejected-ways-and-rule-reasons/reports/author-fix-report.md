# Author fix report — fix 1

**Status:** done. Commit `150e9592` (on top of reviewed head `4e88c184`).

## Findings

- **I1, I3 (fixed together).** WAY-134's 600-word budget leaves room for about two more words, and the per-sentence rule with the whole-field clause needs about 24. I split the rule into a new decision, WAY-428, marked `the cycle's`, as WAY-05 and the skill give; WAY-134 is restored to its original text plus one pointer ("WAY-428 where the entry is changed in a sentence or has several sources"), so its "only" keeps the old meaning (derived ways never enter) and no longer collides with WAY-07. WAY-428 (`narrows WAY-134 · derives from WAY-07`) holds the whole rule in its binding sentences: the ways of the untouched parts stay, a rewritten sentence keeps its ways as WAY-07 gives, a row sentence adds the row's ways, a sentence of the cycle's own adds `unknown`, a mixed new entry takes the same mix, `unknown` for the whole field only for an entry the cycle writes whole. I chose the split over trimming other words of WAY-134 because trimming would rewrite sentences that are not mine and risk their meaning, while a new entry is reversible (withdraw it). Cost if wrong: one more entry the human sees at the merge. The moved Verification, Rationale and Rejected of WAY-134 now stand in WAY-428. EN: the *Rejected* of a decision follows the source of each sentence, not the mark of the entry. PL: pole *Rejected* idzie za źródłem każdego zdania, nie za znacznikiem wpisu.
- **I2.** WAY-07 *violates* now reads "loses the ways its *Rejected* held, whether or not the ways of its row or a line `unknown` take their place".
- **I4.** `product-guidelines/styleguide/template.md` now gives the reference alone, "the case of a rule from a human's settlement included (WAY-168)".
- **I5.** `task-cycle/skill/request_template.md` item 6 (accepted by merging, blocks nothing) gets a sentence for each rule written `reason unknown`: the reason the agent would give, marked as a guess, as a question the human may answer or leave. `product-guidelines/template.md` names item 6. This file is outside the first commit's files. WAY-29's treatment of a human's decision is kept: the guess goes to the human, never into the rule.
- **M1.** The decisions template bullet and WAY-428 give the two exceptions (ways that move with a part of another entry; a statement of the human naming the ways), which then stand.
- **M2.** WAY-168 and `product-guidelines/template.md`: "A change writes a reason of its own ... only where the agent set the rule itself".
- **M3.** The WAY-168 *violates* line is rewrapped.

## Checks

- `python -B elements/common/foundation_check.py` — exit 0, 0 errors.
- `python -B gate/run_tests.py elements/common` — exit 0 (329 OK); `task-cycle` — exit 0 (642 OK, 2 skipped); `product-guidelines` — exit 0 (14 OK). `task-cycle/skill` has no tests of its own (exit 1, "no test found"); no request-template test found elsewhere than in `task-cycle`.
- Not run: the whole gate.

## Other places that state what changed

Searched `request_template.md` for the item that carries questions (items 2, 6, the foundation entries part) and the Rejected rule in `foundation_step.md` (still true; it points to the template). The new decision is linked from WAY-134, the template and WAY-07 by identifier. Changed: `task-cycle/skill/request_template.md` (outside the first commit's files).

## Unread material

`task-cycle/skill/request_template.md` read in parts (lines 215-345 and 548-560), not whole. `elements/common/rules.md` not read.

## Searches not found or unclear

none.

## Defects left uncorrected

none.

## Working copies

none made.
