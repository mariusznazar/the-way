# Fixing a review's findings

What the fix of a review's findings reads and reports, what it does with a handoff that asks it for a
walk through the running product, how it checks the parts of a decision's sentences that it writes or
alters, and what it does with a finding of a reserved choice and with one that the return step took
over.

## Read

- For a fix, the findings file — the blocking findings of the review, and after them, in the fix
  after the review of the whole change, its Minor findings within the task — and the code it names.
  A finding the file does not hold is not yours to fix: the review's out-of-scope findings and its
  other Minor findings (WAY-161).
- Make the fix of a Minor finding as small as the finding asks. A fix that grows beyond its
  findings is the likeliest to draw a new serious finding, and a new Critical or Important finding
  in a fix made for Minor findings alone gives the whole fix up. Changing the other places that
  state what your fix itself altered, as section 1 of `SKILL.md` gives, is no such growth: a place
  left saying the old thing is an effect of the same change (WAY-420). Nor is merging the code your
  fix itself repeated, as that section gives.
- A handoff that asks for a walk through the running product does not make the fix walk it: the fix
  of a review's findings does not repeat the walk (WAY-406).

## The parts of a decision's sentences

This holds for every fix after a review, the fix of a slice's findings included. Check each part of
each binding sentence of a decision that your fix writes or alters, and each part whose invariant
your fix takes away: the reviewer grades a part with no check as Important (WAY-419). A fix that adds
a sentence without its check therefore draws a new blocking finding.

- Find the test or the invariant that holds the part, and open it to see that it does.
- Where nothing holds the part, write the test, with its line `decision:`. A test written for this is
  no growth of the fix beyond its findings.
- Where the test cannot be written within the scope of the fix, or would be larger than the fix
  itself, name the part as unchecked in the decision's *Verification*. Give the reason in your
  report.
- Never leave as unchecked a part that already had a test or a pair of examples. Keep that check, or
  put another test in its place.

## A finding that the return step took over

A finding in your file that carries the line **For the return step:** is one the return step took
over (WAY-162). Give it the outcome that the line requires. Name a part as unchecked for it only
where the line says `yes`, whatever the section above allows. Where the working code proves wrong at
it, do not change that code: commit what you have and return the status `blocked`, with the error in
your report.

## A finding of a reserved choice

- For a finding that the change takes a reserved choice, the fix removes the choice from the change.
  Where you cannot remove it, return the status `reserved`, as section 5 of `SKILL.md` gives.

## Report

- For a fix, the report holds each finding of the file as fixed — how, with the check that shows
  it — or contested, with the evidence. A Minor finding you hold wrong, or cannot fix within the
  task, is contested the same way; it blocks nothing and goes to the request's list.
- Under **Parts and their checks:** the report gives each part that the section on the parts of a
  decision's sentences has you check, with the test or the invariant that holds it. A part you named
  as unchecked stands there with the reason. Write `none` where the fix has no such part.
