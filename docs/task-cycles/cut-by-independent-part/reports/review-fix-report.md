PASS 0c962f2851e5d8296cae20bdf3331b309c5a0acb

# Review of the fix: cut-by-independent-part

Range `0eb75c95b2282d74253fa0c13057ee858a2aebb4..0c962f2851e5d8296cae20bdf3331b309c5a0acb`, one
commit (`0c962f28`, "Fix the findings of the review of the cut rule"). `git rev-parse HEAD` in the
reviewed worktree is `0c962f2851e5d8296cae20bdf3331b309c5a0acb`, the head given. Bound by the
findings file `reports/review-whole-findings.md`; the fix report `reports/fix-report.md` read as a
set of claims.

## Findings of the findings file

### Important 1 — the blocked request of a move question took the variant of a foundation-step question — fixed

`task-cycle/skill/request_template.md:601` is back to "A question from the foundation step", and the
move question has a row of its own, `request_template.md:603`. Its *For you to decide* puts under
*Needed from you* the agent's question in plain words, the three ways, each with its cost and that of
undoing it, the recommendation with its weak point, and "the stages not run — the review of the
whole change, the return step, the reconciliation, the slices not made", which meets the sentence of
WAY-287 the finding cited. Its lower part gives **Route** with "the agent's report and its commits,
which no review has judged", *Technical changes* "the code made so far, `none` where none was made,
as where the planner returned the question", *Checks* with the gate's run and each stage not run, and
*How to merge* "do not merge, answer the question" — the shape of the row for a question about a
test. `task-cycle/skill/SKILL.md:352-353` sends the orchestrator to "the variant of the template for
the question of a move", which now exists, so the two texts no longer disagree. Its first line keeps
`**State: blocked**`, as the skeleton asks; `request_check.py` takes the state words alone
(`STATES = ("ready", "draft", "blocked")`), so a new cause after the dash breaks no check.

### Minor findings

1. `guidelines/coding.md:90`, "passes on" against "re-exports" — **fixed**: the *Bad* line reads
   "re-exports the functions of the other".
2. `guidelines/coding.md:94-102` and `:87`, the fourth copy of the cut conditions — **remains in
   part; the author's contest is accepted.** The repetition is what item 4 of the task's *To do* asks
   for, as the finding said itself, so it is not kept as something the fix had to remove. The weaker
   pointer is fixed: *Decision* reads `WAY-385 · WAY-365`, and the foundation check, which reports a
   decision number the log does not hold, passes.
3. `task-cycle/change/SKILL.md:103-119`, moves ahead of the threshold by agents other than the one
   author — **fixed**: line 114-116 now reads "No move is made ahead of the threshold without a
   written estimate of the addition: as the one author you write it, as the paragraph above gives,
   and a slice, a fix or a correction that another agent makes moves ahead only where the plan wrote
   that estimate beside the move." That matches WAY-365's "Without an estimate so written", whose
   places of an estimate are the plan and the author's report; a fix or a correction that the one
   author makes is covered by its own clause.
4. `task-cycle/skill/SKILL.md:350-351`, the reason for no retry — **fixed** as to what the finding
   asked to correct: the borrowed reason "a stronger class does not make a part separable" is gone,
   and the sentence now rests on WAY-365's stop. The rule of no retry stands, as the finding left it
   (Minor; the author's recorded choice).
5. `product-guidelines/coding/settle.md:78-79` — **fixed**: "a change that adds to one already past
   it, or that the addition would take past it, begins by moving a part out".
6. `task-cycle/skill/planning.md:11-13` — **fixed**: "and where it returns `blocked` with the
   question of a move, do as `implement-task` gives for `blocked`".

## The fix diff

Read whole. Nothing in it breaks what it reaches: the new row keeps the skeleton (WAY-287 violates "a
blocked request is written in a shape of its own" only for a request outside the skeleton, and a
variant row of the template is within it); the decision number added to *Decision* is one the log
holds; no script and no test changed, so no code can pass a test without meeting a requirement. A
search of the repository for the old wording ("foundation step, or of a move", "passes on the
functions", "stronger class does not") finds it nowhere the fix should have changed; the remaining
hit, `task-cycle/skill/SKILL.md:539`, is the reason of WAY-410's own no-retry and is right there.

No new Critical or Important finding.

## New Minor note, outside the fix diff

1. `task-cycle/skill/correction.md:60-63` — "For a request a question about a test blocked
   (WAY-410), or the question of a move where no part can be split off (WAY-365), the human's answer
   is the input: resume the author with it". A move question may come from a planner, which leaves no
   author and no plan, or from a slice's executor; the sentence does not say whom the correction
   dispatches then — for a planner's question, the planner again with the answer. The fix's author
   named it under *Defects left uncorrected*; the change under review wrote the clause on the move.
   Within the task; Minor, since the orchestrator can still dispatch by the route the record gives.
   It does not reopen this review.

## Reading of WAY-287, WAY-229, WAY-227 and WAY-114

Each read whole (`foundations/decisions.md:8344-8474`, `:6756-6914`, `:8321-8343`, `:1399-1452`).
None changes a finding of the first report.

- WAY-287: its *Verification* confirms the ground of Important 1 — a blocked request "names the return
  step and the reconciliation it did not run under *Needed from you*", and "a blocked request is
  written in a shape of its own" violates it; the fix meets both.
- WAY-229: the retry is given only to an executor that returns `blocked` "for a fact or permission no
  source supplies", reports a failing check or fails the mechanical check; a move question is none of
  them, so the skill's no-retry contradicts no sentence of it. Its rationale counts on the review of the
  whole change to find what a cheaper model got wrong, which no review does for a move stop judged by
  a cheaper executor; that is the ground Minor 4 already gave, and it stays Minor, since the human sees
  the question and may answer with a cut.
- WAY-227: decisions reserved to the human by the foundation stay reserved and go to a blocked draft
  request; WAY-365 reserves the move question so, and the cycle's route does that. Nothing new.
- WAY-114: an entry marked `the cycle's` for an added pair of examples has that pair shown word for
  word in the request; the author's report keeps WAY-365's added pair word for word for that. Its
  price — an entry whose wording drifts from its row is caught by the review of the whole change —
  was met by the first review's reading of WAY-365 against rows 1-4. Nothing new.

## Declined to judge

- The width of the line the fix leaves at `task-cycle/skill/SKILL.md:351` (past 100 characters) — no
  rule or check of the-way sets a width for Markdown, and the file holds such lines already.
- The out-of-scope finding of the first report (a reviewer in a product is told nothing of the cut
  conditions) — not in the findings file, so not for this review; it stands as the first report gave
  it.

## Checks

| Command | Where | Exit | Result |
|---|---|---|---|
| `python -B instruction-files/check_instructions.py` | reviewed worktree, head | 0 | 0 error, 0 warn, 5 info |
| `python -B elements/common/foundation_check.py` | reviewed worktree, head | 0 | 0 errors |
| `python -B task-cycle/change_file_sizes.py 0eb75c95… 0c962f28…` | reviewed worktree | 0 | 6 Markdown files modified, +6 lines |
| `python -B gate/run_tests.py task-cycle` | worktree of the head | 0 | 642 tests OK, 2 skipped |
| `python -B gate/run_tests.py agent-instructions` | worktree of the head | 0 | 53 tests OK |
| `python -B gate/run_tests.py product-guidelines` | worktree of the head | 0 | 14 tests OK |
| `python -B gate/run_tests.py installation` | worktree of the head | 0 | 74 tests OK (the fix changed `product-guidelines/coding/settle.md`, which the installation tests read) |
| search of the repository for the old wording, `git ls-files -z \| xargs -0 rg -n -U …` | reviewed worktree | 0 | hits as given under "The fix diff" |

Manual checks: the new row of `request_template.md:603` read cell by cell against the sentence and
*Verification* of WAY-287 and against the row of a question about a test, `:602`; the sentence of
`change/SKILL.md:114-116` read against WAY-365's first paragraph.

The four narrowed gate runs ran one after another from 23:33 to 23:43, about ten minutes, the
installation run about eight of them (473.7 s); none ran longer than 15 minutes. The full suite was
not run: it is the cycle's own run.

## Reaches beyond the dispatch

- `task-cycle/request_check.py:92`, the list of states — whether the new first line of the variant
  breaks the form check.
- The four decisions above, read whole as the dispatch asked.

## Working copies

- `.runs/review-whole/` — the outputs of the
  checks and a detached worktree of the head, `wt-head`. The worktree removed with
  `git worktree remove --force` and `git worktree prune`, then the directory removed; `.runs/` holds
  only `task-cycles/`. Nothing kept in `reports/`, since no probe shows a finding.
- One file of the four decisions, written by mistake to the session's scratch directory
  (`a file in the session's scratch directory`) before I read them
  from the log in place; removed at once, before it was read.

## Unread material

none

## Searches not found or unclear

none
