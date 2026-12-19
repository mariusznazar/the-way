PASS 150e9592caeb407b5c8b16c4924dc903200d6439

# Review of fix 1 — rejected-ways-and-rule-reasons

Range: `4e88c184..150e9592caeb407b5c8b16c4924dc903200d6439` (one commit, `git rev-parse HEAD`
confirmed). Bounded by `reports/fix-1-findings.md` (I1-I5, M1-M3). Read: the findings file, the author's
fix report, the full fix diff, and the entries and files the diff touches.

Counts: 0 blocking. Each of the 8 findings is fixed. The fix brings 3 new Minor findings within the
task; none blocks (WAY-162). Out of scope: 0.

## The findings

- **I1 — fixed.** WAY-134's second paragraph is back to its base wording. "only the ways not chosen that
  the row's source keeps" again applies to "a decision written from a row" alone, and the change adds
  the pointer "(WAY-428 where the entry is changed in a sentence or has several sources)"
  (`foundations/decisions.md:5778-5781`). The rule for a changed or mixed entry now stands in the new
  WAY-428 (`:5903`). WAY-428's *Relations* say `narrows WAY-134` and `derives from WAY-07`, and it says
  that "a sentence the change rewrites keeps its ways as WAY-07 gives". So WAY-134's "only" no longer
  covers a rewritten sentence, and WAY-428 prevails in its narrower area through `narrows`. The old
  meaning of "only", that derived ways never enter, stays in WAY-134. WAY-428 repeats it ("a way the
  writer derives never enters it"), and the template repeats it ("the old ways it keeps are no way the
  writer derives (WAY-07)"). The two entries no longer collide.
- **I2 — fixed.** WAY-07's violating example now reads "a rewritten sentence loses the ways its
  *Rejected* held, whether or not the ways of its row or a line `unknown` take their place"
  (`foundations/decisions.md:552-553`). The way that question 1 turned down is now a breach.
- **I3 — fixed.** Row 1 is written whole in binding sentences, as the new decision WAY-428 marked
  `the cycle's`. That is the route WAY-05 gives for a kept row the decision named in its column cannot
  hold within the limits. WAY-428's binding sentences now carry everything that before stood only in
  the template and in WAY-134's *Verification*: the ways of the untouched sentences stay, the
  per-sentence mix, and "only an entry the cycle writes whole on its own takes `unknown` for the whole
  field". Those examples, and the two ways of *Rejected* from the review session, moved from WAY-134 to
  WAY-428, as `elements/decisions/template.md:165-167` has the ways move with a moved part. WAY-428 has
  a pair of examples, so it is held (WAY-12). The foundation check reports 0 errors, so WAY-134 and
  WAY-428 are both within the limits of sentences and words. By WAY-05, the human accepts WAY-428 at the
  merge; the request has to put it in item 6.
- **I4 — fixed.** `product-guidelines/styleguide/template.md:168-170` now gives the reference alone:
  "follows the rule of `product-guidelines/template.md` for a rule with *Decision* `none`, the case of
  a rule from a human's settlement included (WAY-168)". It no longer gives a narrower summary.
- **I5 — fixed.** `task-cycle/skill/request_template.md:340-343` gives item 6 (*You accept by merging*)
  a place for "each guidelines rule whose reason the change wrote as `reason unknown`, with the reason
  the agent would give, marked as the agent's guess, as a question the human may answer ... or leave;
  the question blocks nothing, and a rule left unanswered keeps `reason unknown`". The item does not
  block the request, and nothing in it waits on an answer, so "the human answers those they know, and
  the rest stay `reason unknown`" can now happen. `product-guidelines/template.md:96-97` names the place.
  The edit lies outside the task's named files, and I judge it by WAY-420 and To do 3. To do 3 names the
  request's description as where the question goes, and the request template is the one place that
  builds that description, so the edit is within the task. It is the smallest change that makes the
  rule possible to carry out: one sentence in an item that already holds a non-entry kind, the
  guidelines rule the cycle found itself (WAY-172). `task-cycle/test_request_check.py` passes (74 OK).
- **M1 — fixed.** The per-sentence rule in `elements/decisions/template.md:113-115` and in WAY-428 now
  keeps both exceptions: "unless the ways move to it with a part of another entry or a statement of the
  human names the ways weighed, which then stand".
- **M2 — fixed.** WAY-168 (`foundations/decisions.md:10114-10115`) and
  `product-guidelines/template.md:94-95` now say "A change writes a reason of its own ... only where the
  agent set the rule itself". A reason a source gives is no longer covered.
- **M3 — fixed** for the line it named: WAY-168's violating example is rewrapped (`:10135-10136`). The
  fix leaves long lines elsewhere (see N2).

## New Minor findings in the fix (within the task; none blocks)

- **N1** — `foundations/decisions.md:5903`: WAY-428 stands right after WAY-134, in the middle of the
  section "Task refinement and readiness" (WAY-140 through WAY-427 follow it, up to the next section at
  line 6440). WAY-18 says: "in a log so divided a new entry stands at the end of the section of its
  topic". It belongs at the end of that section, after WAY-427. Or, since its question is about a field
  of a decision, at the end of "Decision entries and the decision log". The request then names the
  section. Minor: no check reads the order, and readers find entries by number and through the index.
  But it is a departure from a binding decision, and costs one move to fix.
- **N2** — `foundations/decisions.md:5780-5781` (WAY-134, a line of 170 characters after the inserted
  pointer), `:5905` (WAY-428's binding paragraph on one line of 885 characters), `:552` and the WAY-428
  heading and *Rejected* lines (101-103 characters). The log otherwise wraps at 100. Polish only: no
  check reads line length.
- **N3** — `product-guidelines/template.md:96`: "The question stands in item 6 of the description of the
  request" names the item by number alone. It does not name the file `task-cycle/skill/request_template.md`
  (in a product, `.the-way/task-cycle/skill/request_template.md`) that gives the numbers. A reader of a
  product's guidelines template has nothing that leads to it. Also, item 6 is titled *Foundation
  entries the human did not see at the task document*, and a question about a rule's reason is no
  foundation entry. The item already holds the guidelines rule of WAY-172 the same way, so the title
  misleads no more than before. Minor.

## Declined to judge

- WAY-287's enumeration of what the decisions section holds (`foundations/decisions.md`, WAY-287) does
  not name the new questions about reasons. I set this aside because it does not name the guidelines
  rule of WAY-172 that item 6 already holds either, and the new questions need no yes from the human to
  merge, which is what that list covers. This lies outside the fix diff.

## Checks

- `git rev-parse HEAD` → `150e9592caeb407b5c8b16c4924dc903200d6439`. `git diff` and `git log` of the
  range read whole.
- `python -B elements/common/foundation_check.py` (reviewed worktree) — exit 0, "0 errors".
- `python -B gate/run_tests.py product-guidelines` — exit 0, 14 tests OK.
- `python -B -m unittest test_request_check` (from `task-cycle/`, the test that reads
  `request_template.md`) — exit 0, 74 tests OK.
- Manual: `git grep` for the replaced wordings ("each sentence a row writes", "sentence of its own the
  line", "is written by a change only") — no hit left. `git grep` for "item 6" and the title of item 6 —
  only the two places above. `grep` of the log's `## ` headings around WAY-428 — the section bounds
  given in N1. The highest number before the fix was WAY-427, and the list of withdrawn identifiers
  holds no 428, so WAY-428 is the next free number (WAY-19). Line lengths of the added lines — N2.
- Not run: `gate/run_tests.py elements/common` and `task-cycle` as a whole (the author ran both, exit
  0; the full gate is the cycle's own run). No command ran longer than 15 minutes.

## Reaches beyond the dispatch

- WAY-287 (searched by its heading and read up to *Scope*): to see whether a list of what the request's
  decisions section holds also needed the new item 6 content (Declined to judge).
- `task-cycle/test_request_check.py`: found by a search for tests that read `request_template`, and run.

## Working copies

None made. `.runs/review-fix/` was not created.

## Unread material

The decisions the fix touches I read whole on the new head: WAY-07, WAY-134, WAY-168 and the new
WAY-428. The decisions my whole-change review read whole (WAY-29, WAY-422, WAY-263, WAY-419, WAY-05)
I did not read again; the fix leaves them unchanged. `task-cycle/skill/request_template.md` was read
in parts (items 2, 5, 6, the state table), not whole. WAY-18 was read through its binding sentences in
my earlier index, not whole.

## Searches not found or unclear

- none.
