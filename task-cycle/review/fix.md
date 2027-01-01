# Reviewing a fix or a correction

What the review of a fix of a review's findings, or of a correction made for the human's remarks on
the request, reads, what bounds it and which findings it leaves to the return step.

## Read

- For the review of a fix, the findings file — the blocking findings of the review it answers and,
  in the fix after the review of the whole change, its Minor findings within the task — and the fix
  report. For the review of a correction made for the human's remarks on the request,
  those remarks and the correction report.

## Review of a fix

The findings file bounds this review; it holds the blocking findings and, after them, the Minor
findings within the task of the review of the whole change, since out-of-scope findings and other
Minor findings are not fixed (WAY-161). For each finding in it, say whether it is **fixed** — the
defect no longer exists on the new head; tried is not fixed — or **remains**, with evidence. For a
finding the author contests with evidence, say whether you keep it. Inspect the fix diff for what
the fix itself broke, code that passes a test without meeting the requirement among it (section 2 of
`SKILL.md`): a new Critical or Important finding there counts as one that remains. A
Minor finding that remains, or that you find new in the fix diff, blocks nothing; in a fix whose
file holds Minor findings alone, only a new Critical or Important finding fails the review
(WAY-162).
An issue outside the fix diff is a Minor or out-of-scope note; it does not reopen the review. A
place that still states what the fix itself altered, and that the fix left unchanged, is no such
issue, also outside the diff: the fix was to change it (WAY-420), so it is a finding in the fix,
graded as any other, and a new Critical or Important one counts as one that remains.

In the review of the fix of the return step's findings, a finding that carries the line
**For the return step:** remains where the fix named a part as unchecked and the line does not say
`yes` (WAY-162).

### A finding the return step takes over

This holds only for the review of the fix after the review of the whole change, and only where the
findings file holds a blocking finding. In the review of any other fix, and of a fix made for Minor
findings alone, write no such line.

Decide for each blocking finding that remains, or that is new in the fix, whether the return step
takes it over (WAY-162). It does where the working code is right and stays as it is, and a test, an
invariant, a decision, a description or a comment is enough to close the finding. A sentence of an
instruction, a skill or a template that only repeats out of date a rule stated elsewhere is a
description. A change of what an agent is to do counts as a change of the code.

Write this line under each such finding, filling in the two fields and changing no other word:

```
**For the return step:** the code is right and stays as it is. Required outcome: <outcome>. Unchecked in place of a test: <yes | no>.
```

- The outcome is concrete enough for another reviewer to see whether it is there, such as a test of a
  case you name or the sentence that has to follow the code.
- `yes` allows the return step to name the part as unchecked in the decision's *Verification* in
  place of a test. Write `no` for a part that already had a test or a pair of examples (WAY-419), and
  where the outcome is not a test.
- The finding keeps its grade, and the first line of the report stays `FAIL`.
- A finding without the line stops the cycle. Leave the line out where the code may have to change.
- In your short return, give beside the count of blocking findings how many carry the line.

For a correction made for the human's remarks, the remarks take the findings file's place: say for
each whether the correction makes it, then review the correction's diff as section 2 gives.
