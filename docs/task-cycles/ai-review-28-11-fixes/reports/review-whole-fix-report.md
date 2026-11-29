PASS 744e8b98a2be79c700c144cff595d46e9f69eddd

# Review of the fix of the Minor findings of the review of the whole change

Range `26756f33..744e8b98` (five commits: `df95b1e3`, `8b85663e`, `cb3b62a6`, `6b9dd7a3`,
`744e8b98`); `git rev-parse HEAD` in the worktree `the worktree's root`
is `744e8b98a2be79c700c144cff595d46e9f69eddd`, the head given. Bounded by
`reports/review-whole-findings.md` (my fifteen Minor findings), as `task-cycle/review/fix.md` gives;
the fix's report `reports/fix-whole-report.md` read as claims. Before judging the code and tests I
read `guidelines/coding.md` and `guidelines/testing.md` whole, as the handoff asks.

## The findings of the findings file

1. **"Three checks" on the copy — fixed.** `task-cycle/skill/SKILL.md:717` and
   `task-cycle/skill/request_template.md:48` say "the four checks on the copy", which agrees with
   step 7 (`task-cycle/skill/SKILL.md:961`); `grep -n "three checks" task-cycle/skill/*.md` finds
   nothing.
2. **Two forms counted in the reader and the skill — fixed.** `process-audit/record_items.py`
   (`round_of`, `read_rounds`) say three forms and "in none of its forms"; `process-audit/SKILL.md:281`
   says "with a sub-item in none of its forms". The same words in comments and one subtest label of
   the tests changed too, wording only; no assertion changed.
3. **The `decision:` line of WAY-404's Q1 sentence — fixed.** Both tests that hold "Among the rounds,
   the audit of the process reads for its answer" carry that quotation
   (`process-audit/test_record_items.py:741`, `:748`); the foundation check accepts it.
4. **No test of the end-of-text spec form — fixed.**
   `SpecRound.test_a_spec_sub_item_that_ends_after_its_path_is_in_its_form` reads a sub-item with
   nothing after its path as a spec round (`review_rounds` gives its file, Q1 `no`); its comment names
   the plan's choice as the source. The fix reports it failing on the mutation `(?=:|$)` → `(?=:)`;
   by reading, that mutation leaves `SPEC_ENTRY` unmatched on that sub-item, so the item is unread
   and both assertions fail.
5. **WAY-404's added clause not in the form of the clause — fixed.** It now reads "…and from no text
   of a record, and that a sub-item that opens with the word `spec` … is a fix round …, and that one
   that carries a mark is in no form" (`foundations/decisions.md:9189-9191`), joined to the `tests:`
   clause.
6. **WAY-339's `tests:` clause names no test of the new sentence — fixed.** The clause gains "that
   the cost and the total time of a run of the gate stand apart for each repository in the image of
   a series, in its comparison before and after a fix and in its rows per version, so that no median
   of either joins two products' cycles" (`:9011-9013`), which the 13 tests with the line
   `decision: WAY-339 "Only the cost …"` hold.
7. **WAY-337's rationale on two forms — fixed.** "a fix round stays tied to its findings file" and
   "The price: the item holds three forms, the third being that of the round of a spec's review
   (WAY-404) …" (`:8928-8932`); no binding sentence changed.
8. **New sentences held by no test and no pair — fixed.** WAY-148's *Verification* gains a `tests:`
   clause for the script (`:6577-6581`) and ten tests of `task-cycle/test_handoff_rows_check.py` carry
   `decision: WAY-148 "Where the section of the plan that a slice's handoff carries"`. WAY-120,
   WAY-136 and WAY-295 gain a clause in each half of their pairs. I compared each clause with the
   sentence it stands for and with `elements/decisions/template.md:288-292`:
   - WAY-120: complies "sends all its recommendations with the rows they rest on to one fresh critic
     before it shows the first", violates "shows its first recommendation before one critic has read
     them all, or leaves the critique to the human's asking" — the sentence at `:1722-1724` and the
     task's rejected "critique only where the human asks for it";
   - WAY-136: complies "reports an error of the check of the foundation that the check shows on its
     base too as no failing check of its slice", violates "takes [it] for a failing check of its
     slice, and is retried for it" — the sentence at `:6417-6418`;
   - WAY-295: complies the listing of the check of *Review rounds* held wrong with named evidence,
     archived and held in the remarks and the request; violates the script changed in the same cycle
     or the archive held back — the paragraph at `:8327-8331`.
   Each violating clause is conduct that goes against the decision while the entry stays as it is,
   as the template asks, and none covers a part a test holds. A choice of the fix I accept: these
   three are rules of what agents do, which the-way's tests do not check (WAY-401), so a pair, not a
   test. One new Minor below on the quotation of WAY-148's lines.
9. **`--fix` writing after text under the block, and only the first section read — fixed, both
   parts.** `block_end` ends the block at the first line under the marker that is neither blank nor a
   list item, and `copied_sections` reads every `### Slice ` section with its own block; `--fix` writes
   into each section from the last to the first, so earlier insertions do not move later ones. My
   probe of the review, on copies, now gives: `--fix` on `handoff.md` writes `- row 3 — Third row
   words.` right under the row 2 line, before "Current ranges"; `group.md` exits 1 listing row 1 under
   `Under "### Slice 4 — x":` and rows 2 and 3 under `Under "### Slice 5 — y":`. The five new tests
   fail on the script of `26756f33` (6 failures of 24, the subtest counted) and pass at the head. The
   fix's choice to read every section, not to end with exit 2: I accept it. It meets the finding in
   full: a group reviewer's handoff, which WAY-136 allows, needs no split. The output of a one-section
   handoff is unchanged, so the 19 earlier tests stand as they were, and the docstring gives the
   `Under "…":` line. One new Minor below, which this change of `block_end` brings.
10. **"each naming one findings file" in the template — fixed.** `task-cycle/record_template.md:65`
    says "each naming one file of `reports/`", true of all three forms.
11. **The command in `planning.md` with no root, no product path and no word on TASK — fixed.**
    `task-cycle/skill/planning.md:42-47`: run from the worktree's root, in a product with the path
    starting `.the-way/`, HANDOFF the handoff and TASK the frozen task of the record.
12. **Inserted passages not wrapped — fixed.** `process-audit/SKILL.md:169-175`,
    `task-cycle/plan/SKILL.md:179-190`, `task-cycle/skill/spec_review.md:14-22` and
    `task-cycle/skill/request_template.md:509-516` are wrapped at 100 columns; a word diff
    (`git diff --word-diff=porcelain`) of these four files shows no word changed by the rewrap, only
    the words of findings 2, 13 and 1.
13. **An image of the gate times with no row — fixed by a sentence.**
    `process-audit/SKILL.md:306-308`: "An image of the gate times of a series that holds no run has no
    row, only the header, and the rows per version, with the reason in *Unknown values*, say that no
    run gave a time." I accept the fix's choice of a sentence over a `—` row. My finding named both
    ways. The sentence keeps the plan's "once for each repository whose runs the group holds" and the
    test that pins the empty image. It gives the reader who quotes the image the reason the bare
    header stands.
14. **No test of the order of the totals in the comparison — fixed.**
    `GateComparison.test_the_totals_of_the_comparison_stand_in_the_order_of_their_keys_not_of_their_labels`
    (`process-audit/test_series_summary.py:720-738`). The keys `a` and `a b` sort one way and their
    labels the other, since a space sorts before `)`, so a sort by label in `gate_comparison` turns it
    red. Its comment names the break caught.
15. **WAY-339's purpose clause broader than the code — fixed.** It reads "so that no median of either
    joins two products' cycles" (`:8976`); the 13 `decision:` lines still quote the start of the
    sentence, and the foundation check passes.

## New findings in the fix diff

### Critical / Important

none

### Minor

1. **A block whose lines are indented, or written with another list marker, now ends at its first
   line, and `--fix` then writes every row a second time** (`task-cycle/handoff_rows_check.py:146-152`,
   `block_end`, commit `df95b1e3`). `block_end` keeps in the block only lines that start with `- ` at
   the left margin, while `covers` (`:171-174`) still folds whitespace and reads a line indented under
   the marker as a line of its row. Before the fix such a block ran to the next heading and passed.
   Now the check exits 1 listing rows that stand, and `--fix` writes them again at the marker, so the
   handoff carries each row twice. The second run then passes, since the new lines are at the margin.
   Why it matters: a block the orchestrator writes or edits by hand with an indent — the script
   itself writes at the margin — gets a false listing and duplicate lines. Evidence: the probe
   `reports/review-whole-fix-probe/` (`indented.md`, `indented-after-fix.md`, `commands.txt`): at
   `744e8b98` exit 1 and two lines written again; at `26756f33` the same file exits 0. Fix: take a
   line whose stripped text starts with `- ` as a list line, as `covers` reads it.

2. **The `decision:` lines of WAY-148 quote the start of the paragraph's first sentence where most of
   the tests hold its second** (`task-cycle/test_handoff_rows_check.py`, ten tests, commit
   `744e8b98`). The quotation "Where the section of the plan that a slice's handoff carries" opens the
   sentence on what the block holds. The tests of exit 1, of the printed lines and of `--fix` hold the
   next sentence, "Before the orchestrator sends such a handoff it runs on it a script of the-way that
   ends with an error …" (`foundations/decisions.md:6549-6552`). WAY-12 has the line give "the start of
   that sentence", the one the test holds; the template allows the start of a paragraph, so the
   foundation check accepts it. The block tests hold the first sentence as well, so it is not wrong
   for all ten. Why it matters: a reader who follows the sentence on the script to its tests finds
   them only through the paragraph's opening, and a later change of the second sentence names no
   test by its words. This is the same kind as finding 3 of the findings file.

## Code that passes a test without meeting the requirement

None found. The new branches of `handoff_rows_check.py` (`copied_sections`, `section_lacks`,
`printed`) are general over sections and lines, with no value made for a test's input; the new
tests of findings 4 and 14 pin behaviour of code the fix did not change.

## Declined to judge

- A handoff that quotes the heading of another slice (`### Slice …`) in a passage outside its own
  section now gets that heading checked as a section of its own. This was the intended reading for a
  group reviewer. For any other handoff it gives at most a listing that `--fix` answers. The
  findings file does not reach it.

## Checks run

| Check | Command | Exit | Result |
|---|---|---|---|
| head | `git rev-parse HEAD` | 0 | `744e8b98…` |
| tests of the handoff check, head | `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"` in a worktree of `744e8b98` | 0 | 24 tests OK |
| the head's tests on the script of `26756f33` | the same command on a directory holding the base script and the head's test file | 1 | `FAILED (failures=6)`: the five new tests, one with two subtests |
| tests of the reader | `python -B -m unittest discover -s process-audit -p "test_record_items.py"` (head worktree) | 0 | 42 tests OK |
| tests of the series summary | `python -B -m unittest discover -s process-audit -p "test_series_summary.py"` (head worktree) | 0 | 64 tests OK |
| foundation check | `python -B elements/common/foundation_check.py` (head worktree) | 0 | 0 errors |
| gate, agent-instructions (linter, formatter, size, entry points) | `python -B gate/run_tests.py agent-instructions` (head worktree) | 0 | 53 tests OK |
| probe of the review, again | `python -B task-cycle/handoff_rows_check.py <copy of handoff.md> <task.md> --fix`; the same on `group.md` without `--fix` | 0; 1 | as finding 9 above |
| probe of an indented block | `python -B task-cycle/handoff_rows_check.py <probe>/indented.md <probe>/task.md` at the head, with and without `--fix`; the script of `26756f33` on the same file | 1, 0; 0 | new Minor 1 |
| word diff of the rewrapped texts | `git diff --word-diff=porcelain 26756f33..744e8b98 -- process-audit/SKILL.md task-cycle/plan/SKILL.md task-cycle/skill/spec_review.md task-cycle/skill/request_template.md` | 0 | only the words of findings 1, 2, 13 |
| stale words | `grep -rn "neither form\|two forms" process-audit/`; `grep -n "three checks" task-cycle/skill/*.md` | 1; 1 | nothing found |

I did not rerun the gates of `process-audit` and `task-cycle`. The fix reports both at exit 0, and
the code under them is covered by the focused runs above (`record_items.py` changed in docstrings
alone). One gate ran at a time.

## Reaches beyond the dispatch

- `foundations/decisions.md`, the changed passages of WAY-120, WAY-136, WAY-148, WAY-295, WAY-337,
  WAY-339 and WAY-404 (each entry read whole in the review of the whole change), and
  `elements/decisions/template.md:268-296`: to judge findings 5 to 8 and 15.

## Working copies

- `.runs/review-whole-fix/head` (worktree of
  `744e8b98`) and `.runs/review-whole-fix/` (copies
  of the probe files and the base script with the head's test file): the worktree removed with
  `git worktree remove --force`, then `git worktree prune`, and the directory removed with `rm -rf` on
  its full path; no remainder. The probe of new Minor 1 is kept in
  `.runs/task-cycles/ai-review-28-11-fixes/reports/review-whole-fix-probe/`.

## Unread material

none. I read the findings file, the fix's report, `task-cycle/review/fix.md`, `guidelines/coding.md`
and `guidelines/testing.md` whole, and the whole fix diff.

## Searches not found or unclear

none
