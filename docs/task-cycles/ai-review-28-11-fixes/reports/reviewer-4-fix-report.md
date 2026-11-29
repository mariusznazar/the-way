PASS 6fa2d56c50f21c6cd34e9ca38c3931409c0ff06c

# Review of the fix — slice 4

Range `f87397d4..6fa2d56c` (one commit, `6fa2d56c`); `git rev-parse HEAD` in the worktree is
`6fa2d56c50f21c6cd34e9ca38c3931409c0ff06c`, the head given. Bounded by
`reports/review-4-findings.md` (one blocking finding) as `task-cycle/review/fix.md` gives.

## The findings of the findings file

1. **WAY-404 *Verification* restates the rule for the spec round differently from the entry and
   the code — fixed.** At `foundations/decisions.md:9167-9172` the clause now reads "no where every
   sub-item of a code review's round carries the mark of none …" and "unknown where a sub-item of a
   code review's round carries no mark", so a spec sub-item, which carries no mark, no longer falls
   under either part. The added sentence "A sub-item that opens with the word `spec` and names a
   findings file, with no mark, is a fix round whose file is counted and stays out of the answer,
   and one that carries a mark is in no form" names what the slice's tests hold
   (`SpecRound.test_the_findings_file_of_a_spec_round_stands_among_the_fix_rounds`,
   `…_answers_no`, `…_in_no_form`). The clause now agrees with WAY-404's second paragraph
   (`decisions.md:9148-9153`), with *Settlements to record* row 3 and with
   `process-audit/record_items.py:359` (`entry.kind != SPEC and entry.contradiction is None`). The
   fix touches no other binding sentence of the clause.

## New findings in the fix diff

- Critical / Important: none.
- Minor: the added sentence is a plain statement ("A sub-item … is a fix round …"), while the rest
  of the clause is in the form "tests: that …". WAY-12 (`decisions.md:768-770`) asks the clause to
  give in words the parts of the sentences that the tests hold. In context it reads as something
  tests hold, but "and that a sub-item that opens with the word `spec` …", joined to the clause,
  would keep the clause's form. It blocks nothing (WAY-162).

## Declined to judge

- The Minor findings 2–4 of the first review (`reports/reviewer-4-report.md`): outside this round,
  as the handoff gives. They stay for the review of the whole change.

## Checks run

- `python -B elements/common/foundation_check.py` at `6fa2d56c`, in the worktree (it changes no
  file) — exit 0, `0 errors`.
- `python -B -m unittest discover -s process-audit -p "test_record_items.py"` at `6fa2d56c` —
  exit 0, `OK` (41 tests).
- Manual: I read `decisions.md:9156-9173` after the fix and compared it with WAY-404's second
  paragraph and with `record_items.py:332-361`. They agree, as finding 1 above gives.

## Reaches beyond the dispatch

- none

## Working copies

- None made. `.runs/reviewer-4-fix/` was not created, since the checks change no file. `git status
  --short` in the worktree was empty before the checks.

## Unread material

- none. I read the fix report, the findings file and `task-cycle/review/fix.md` whole. I read
  WAY-404 whole in the first review and its changed clause again in this round. I read WAY-12 whole
  in the first review.

## Searches not found or unclear

- none
