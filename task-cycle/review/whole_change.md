# Reviewing the whole change

What the review of the whole change reads and what it checks besides section 2.

## Read

- For the review of the whole change: the frozen task document whole, the spec where the cycle
  wrote one and, on the planned route, the plan, each slice's range and whether it had a review of
  its own, the reports of the executors of the slices that had none with any mismatch the
  orchestrator's mechanical check passed on, the reports of the executors of the slices that took
  a walk over, also where they had a review of their own, the report of the agent that wrote the
  plan's *Foundation entries* where slice 1 had no review of its own, and the Minor and
  out-of-scope findings of the slice reviews the dispatch lists.

## Review of the whole change

Besides section 2, check the change against the whole task: every required outcome and item of
*To do*, and every row of *Settlements to record* and projected entry the task carries, met by the
commits; fidelity to the task's sources, with nothing the change takes from them altered or
invented. Judge every slice that had no review of its own as section 2 judges a slice, its
executor's own-work check included (WAY-164); this review is the only one it gets (WAY-136). In
the review of the whole change of a plan, name for each blocking finding the slice it comes from,
by the slice's number and the commit; or say that it spans slices and name them, or that it comes
from none — a gap of the plan, or the plan's *Foundation entries*. Grade each Minor and
out-of-scope finding of the slice reviews the dispatch lists as a finding of this review. List
each Minor finding with its place in the code and its own words, and say in them where a Minor
finding lies outside the task, so that the cycle can cut the Minor findings within the task from
the report into the findings file of the fix that follows them (WAY-161). Run the check of the
product's instruction files yourself on the head of the change, in the reviewed worktree, which the
script changes in nothing, with the command `installation/README.md` gives for it
(in a product `.the-way/installation/README.md`, the command run from the product's root, the path
of the script starting with `.the-way/`); a warning in that run is a finding of this review without
a comparison with the base: Important, within the task's scope, since the product keeps that check
at no warning.

Check the parts of binding sentences that section 2 of `SKILL.md` gives over the whole range, also
where no review of the return step runs, since it wrote nothing and took over no finding. List
under **Parts neither checked nor named:** of your report each part for which you found no invariant, no test and no
mention that it is unchecked, and write `none` where you found none.

For each slice whose section takes a walk over from an earlier slice, check in its executor's
report that it walked through the requirements left to it, each with a case and its verdict or the
reason it stayed unchecked (WAY-406); a requirement left to it with neither is a finding, since the
review of the plan saw only that the plan names it.

Where the change touches code or tests, read the product's `guidelines/testing.md` whole, and list
under **Checks the product gives this review:** of your report each check that the guidelines you
read give to the reviewer of the whole change: as run, with its result, or as not run, with the
reason. Write `none` only where you read that file whole and found none. Where the product has no
such file, write that it has none.

## The structure of the code the change leaves

Judge, besides the task, what the change leaves in the structure of the code: the growth of a
function or a file, code that has no user after the change, a name that stopped being true, code
that the change repeats from code that already exists instead of merging it (WAY-420), and a
comment that breaks the rule `### Comments` of the product's coding guidelines.
A diff shows the lines a change adds, not the size of the function or the file they reach, so a
reviewer reading it sees each addition as small while the function grows. Take your numbers from
runs of your own, the lines of the files in the reviewed worktree, which that run changes in
nothing, and the test of the rule of size in worktrees of your directory for working copies that the
dispatch names:

- the lines of each changed file before the change and after it: from the root of the repository,
  `python -B task-cycle/change_file_sizes.py <base> <head>` on the dispatch's range, in a product
  `python -B .the-way/task-cycle/change_file_sizes.py <base> <head>`. The script ends with exit
  code 2 and an `Error:` line where it cannot read the range;
- the functions and files over a threshold: the test of the invariant that the rule
  `### Size of a function and a file` in the product's `guidelines/coding.md` names, run as an
  ordinary test of the product's suite in a worktree of the head and, only where that run names a
  function or a file, in one of the base too. Where the change touches no file that the rule of size
  covers, do not run the test, and say so in your report in one sentence that names the changed
  files or their kind (WAY-361). What the run on the head names and the run on the base does not is
  what the change pushed over a threshold. Where the rule's invariant is marked violated, its test
  stands marked as an expected failure (WAY-51); take the mark off in those worktrees, so that the
  test's message shows. Where that heading holds `none —`, or the product's guidelines hold no such
  rule, there is no such test, the first numbers and the diff are your material, and a finding of
  structure is reported and is Minor (WAY-363).

Name a growth by those numbers, read the functions the diff reaches in the files that grew, and
grade each finding as section 3 of `SKILL.md` gives it (WAY-363).

Where the range moves code because of a threshold of that rule, as the plan, a report of an agent
that made the change or the numbers above show, read WAY-365 whole and compare each such move with
it. The entry stands in the log of the-way, `foundations/decisions.md`, in a product
`.the-way/foundations/decisions.md`.
