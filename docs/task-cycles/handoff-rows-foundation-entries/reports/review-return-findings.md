# Findings of the review of the return step, `631ad9e6..814998b2`

The blocking finding, in the reviewer's words:

**1. `planning.md` still states the warning more broadly than the corrected WAY-429.**

- Place: `task-cycle/skill/planning.md:64-65`; the entry is `foundations/decisions.md:7134-7137`.
- What is wrong: this commit narrows WAY-429 to "each line of either block that counts for a row the
  section names and after whose words nothing but dashes stands". `planning.md`, written by the same
  change, still says that the script "prints a warning for each line of either block that has nothing
  after its words". It drops the qualification "that counts for a row the section names", and does not
  say that dashes count as nothing. The author's report says `planning.md` "already agree[s] with the
  code"; it does not.
- Why it matters: `planning.md` is the text the orchestrator follows. By it, a run with no warning means
  that every line of both blocks carries an identifier or `no entry`. A line of a row the section does
  not name, or no longer names after the plan changed, gets no warning. The practical harm is small,
  since `--fix` writes only lines of named rows. The grade rests on the rule for a file of the change that
  restates an entry the change writes "more broadly or without a qualification" (WAY-263).
- Evidence: the probe in `reports/review-return-probe/`. Its section names row 1 and
  *Foundation entries*, row 1 (whose *From* gives row 2). Lines 8 (ends in dashes) and 9 (through
  *From*) are warned of; lines 10 and 14, which have nothing after their words but belong to rows the
  section does not name, are not. Exit code 0.
- Repair: give the sentence of `planning.md` the entry's two qualifications.
- Contradiction: yes — WAY-429
