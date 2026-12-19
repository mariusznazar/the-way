PASS 0e60b637f590b978e0c119775a1253c1566bba5e

# Review of correction 1 — rejected-ways-and-rule-reasons

Range: `f061d701..0e60b637f590b978e0c119775a1253c1566bba5e` (one commit, `0e60b637`, which changes only
`foundations/decisions.md`; `git rev-parse HEAD` confirmed). What I reviewed against: the human's
remarks in `reports/correction-1-remarks.md`, which bind and stand in place of a findings file; and the
author's report `reports/author-correction-report.md`.

Counts: 0 blocking. 1 Minor within the task: part of remark 1 was not made. Out of scope: 0.

## The remark

**Remark 1 — made in part.**

What was made:
- **The move.** WAY-428 now stands at the end of "Decision entries and the decision log"
  (`foundations/decisions.md:1218`), after WAY-293, the last entry of that section, and before the
  heading "## Accepting and applying decisions" (`:1254`). The old place, after WAY-134 (base line 5903),
  is removed. That is the section the remark names first, and the right one by WAY-18: the question of
  WAY-428 is about a field of a decision, which falls under that section's sentence ("How a decision is
  written ..."). The decision index of that section, run on the head, lists WAY-428 last.
- **No change of meaning.** I took the removed lines and the added lines and squeezed every run of
  spaces and line breaks into one space. The two texts compare byte for byte equal (`cmp`). So the diff
  is a move and a rewrap alone.
- **References intact.** The identifier is unchanged. `git grep WAY-428` finds WAY-134's pointer
  (`:5816`), the decisions template (`elements/decisions/template.md:110`) and the heading. All three
  name the entry by its identifier alone, and none depends on where it stands. Its *Relations*
  (`narrows WAY-134 · derives from WAY-07`) are unchanged. The foundation check reports 0 errors.
- **The wrap of WAY-428.** Every line of WAY-428 is now at most 100 characters, except its heading at
  102. Headings are not wrapped in the log, so the heading is no defect.
- **No other change.** The commit changes no other file and no other part of the log.

What was not made:
- **M-c1 (Minor, within the task) — the pointer line in WAY-134 is not wrapped.** The remark asks to
  wrap the moved lines "(i linię odsyłacza w WAY-134) do 100 znaków". The correction did not touch
  WAY-134. `foundations/decisions.md:5817` still runs to 170 characters: "or has several sources); where
  that meaning cannot hold, or the entry needs any other value neither the row nor the cycle's work
  gives, the cycle asks the human through a". The author's report says "the pointer line in WAY-134
  was already wrapped at 100". That is true of line 5816, which ends in "(WAY-428 where the entry is
  changed in a sentence", but not of the next line, which holds the rest of the pointer. Minor: polish
  only, and no check reads line length. The handoff says a remaining Minor does not block. The fix is to
  rewrap that line, with no change of a word.

The human also asked that the request's description name the section the entry stands in. That
belongs to the orchestrator's description, not to this diff, and I do not judge it here.

## Declined to judge

- none.

## Checks

- `git rev-parse HEAD` → `0e60b637f590b978e0c119775a1253c1566bba5e`. `git diff` and `git log` of the range
  read whole.
- The removed text against the added text, each with every run of spaces and line breaks squeezed to one
  space — `cmp` exit 0, the texts are equal.
- `python -B elements/common/foundation_check.py` — exit 0, "0 errors".
- `python -B elements/common/decision_index.py --section "Decision entries and the decision log"` — exit
  0. It lists WAY-428 as the last of the section's 11 entries.
- `git grep -n WAY-428` — 3 hits (heading, WAY-134, `elements/decisions/template.md:110`).
- The lengths of WAY-428's lines, and of WAY-134's lines 5810-5822 — line 5817 is 170 characters
  (M-c1). WAY-428's longest line besides its heading is 100.
- Not run: the full gate (the cycle's own run). No command ran longer than 15 minutes.

## Reaches beyond the dispatch

- none.

## Working copies

`.runs/review-correction/` held the two squeezed texts for `cmp` and the section index. I removed it
before writing this report.

## Unread material

none. I read the whole diff, both reports and the section index. WAY-18 I read by its binding sentences,
as in my earlier reviews, and the correction does not change it.

## Searches not found or unclear

- none.
