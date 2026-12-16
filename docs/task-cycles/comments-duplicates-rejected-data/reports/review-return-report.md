PASS a774f2bfd98104164181bc54887dbf212e390b1d

# Review of the return step — comments-duplicates-rejected-data

Range `0267145c..a774f2bf` (one commit, `a774f2bf`, `foundations/decisions.md` +22 -20).
`git rev-parse HEAD` in the worktree is `a774f2bfd98104164181bc54887dbf212e390b1d`, the head given.

Counts: blocking 0, Minor 1, out of scope 0.

## What the range changes

A word diff (`git diff --word-diff=plain 0267145c..a774f2bf`) shows three edits; every other line
of the diff is a rewrap of unchanged words.

1. `foundations/decisions.md:11243-11244` (WAY-235, third paragraph, binding): "lists as a problem a
   boundary of this kind" becomes "lists as a problem a boundary that loses the only copy". The old
   words followed a sentence on data the product keeps on the user's side, so they could be read as
   that narrower boundary. The new words agree with the audit the change wrote,
   `product-guidelines/testing/audit.md:22-24` ("At each boundary where a refusal loses the only copy
   of the data ... where none does, that is also a cause of the list"), with point 6 of the task's
   *To do* and with row 4 of *Settlements to record* ("produkt, który już ma wytyczne testów, dostaje
   pytanie przez audyt"). The binding meaning moves toward the code, not away from it; nothing else
   in the paragraph changed. Correct.
2. `foundations/decisions.md:10981-10983` (WAY-423, *Rationale*): the claim that a sentence in one
   product's decision did not stop the style now says what was seen (most of the criticised comment
   blocks were written after that sentence), that it comes from the product's own audit, and that the
   record is not open to a reader. It agrees with the task's *Context* ("krytykowane bloki są w
   większości późniejsze (`git blame`)") and with the rule of `elements/decisions/template.md:62-67`
   that a measurement of the product's own people stands in *Rationale* with that statement.
3. `foundations/decisions.md:7795-7799` (WAY-420, *Rejected*): "the author of the repeat that
   prompted this" — an account of how the decision came about — becomes a statement of what was seen
   ("an author who saw such a repeat justified it by the scope of the task all the same"), and "repeats
   are few" gains its measurement, about 1% of the lines of one product's source, marked as the
   product's own with a record not open to a reader. The task's *Context* gives 1,22% of the lines of
   `src/` by jscpd; "about 1%" is a fair rounding. This *Rejected* paragraph was written by this
   change (base `58f27efd`), so correcting it does not rewrite an earlier decision's history
   (WAY-420's first paragraph).

## Findings

### Critical

none

### Important

none

### Minor

- `foundations/decisions.md:7797-7798` (WAY-420, *Rejected*) and
  `foundations/decisions.md:10981-10983` (WAY-423, *Rationale*): `elements/decisions/template.md:62-66`
  asks that the prose give "what was measured and under which conditions". Both corrections name what
  was measured and whose measurement it is, but not how: WAY-420 does not name the tool that counted
  repeated lines (jscpd, per the task's *Context*), and WAY-423 does not say that "written after it"
  comes from `git blame` against the date of the product's decision. A reader cannot tell what a
  detector counted as a repeat. The content agrees with the task's facts and the code; this is a
  departure from the template's form, Minor by WAY-364. No sentence a reader would read wrongly
  through it.

## Declined to judge

none

## Checks

| Command | Exit | What it showed |
|---|---|---|
| `git diff 0267145c..a774f2bf` and `git log --stat 0267145c..a774f2bf` | 0 | one commit, one file |
| `git diff --word-diff=plain 0267145c..a774f2bf` | 0 | exactly the three edits above; the rest is rewrap |
| `python -B elements/common/foundation_check.py` | 0 | `0 errors` |
| `python -B task-cycle/tracked_private_paths_check.py tracked-file-private-paths` | 0 | `checked: 351 files, 0 listed` |
| `git grep -n "boundary of this kind"`, `git grep -n "repeat that prompted"` | 1 (no match) | the old wording stands nowhere else among tracked files |
| `git grep -l "WAY-235" -- '*.py' '*.json' '*.yaml' '*.toml'` | 1 (no match) | no test or data file pins the text of WAY-235 |
| Manual: WAY-235's new third paragraph read against `product-guidelines/testing/audit.md:17-24`, `product-guidelines/testing/settle.md:39-41`, `product-guidelines/testing/template.md:193-206`, `guidelines/testing.md:139-145` | — | the audit lists every boundary that loses the only copy with no decision, as the entry now says |
| Manual: WAY-424 (`foundations/decisions.md:12465-12505`), the other entry of this change resting on a measurement, read for the same defect the return step corrected in WAY-420 and WAY-423 | — | its measurement is already marked as the product's own with a record not open to a reader |

Test directories were not run: the range changes prose of the decision log only, and no test reads
the wording changed. The whole gate was not run, as the handoff gives. No check ran longer than 15
minutes.

The author's own-work check (that the three edits change no meaning beyond the rows) fits where this
range is weakest, the one binding sentence; the word diff confirms that no other binding sentence
changed. The author's report says the return step alters no behaviour a user sees; the range is
prose of the decision log only, which agrees.

## Reach beyond the dispatch

- `task-cycle/skill/return_step.md`, whole: what the return step is to correct, to judge the range
  against it.
- `.runs/task-cycles/comments-duplicates-rejected-data/reports/author-return-handoff.md`: the
  return step's dispatch.
- `elements/decisions/template.md:50-84`: the rule on a measurement of the product's own people,
  which the WAY-420 and WAY-423 corrections apply.
- `product-guidelines/testing/audit.md:17-25`, `product-guidelines/testing/settle.md:35-51`,
  `product-guidelines/testing/template.md:190-206`, `guidelines/testing.md:135-149`: the texts that
  carry WAY-235, to compare the corrected sentence with.
- WAY-424 (`foundations/decisions.md:12465-12505`), whole: to see whether the return step left the
  same defect in another entry the change writes.

## Working copies

none made; the directory `.runs/review-return/` was not created.

## Unread material

none

## Searches not found or unclear

none
