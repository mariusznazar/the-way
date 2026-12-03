PASS 50d3c4bd054793ff3188e9a24859bd1fa5cf0a22

# Review of correction 1 for the human's remarks — task cycle `ai-review-01-12-fixes`

Range `bdef356f..50d3c4bd`, one commit (`50d3c4bd`). `git rev-parse HEAD` in the worktree gave
`50d3c4bd054793ff3188e9a24859bd1fa5cf0a22`, the head of the dispatch. `git diff 8d733437 bdef356f`
is empty, so `bdef356f` has the tree my earlier reviews passed. The remarks
(`reports/correction-1-remarks.md`) take the place of a findings file, as `task-cycle/review/fix.md`
gives for a correction.

## Each remark

- **Fix or let through 1, finding 1** (a fault that a fix or a correction meets and only names in
  its report gets a stated way to the human, through the request's *Findings outside the task's
  scope*) — **made.**
  - WAY-420, second paragraph: a fix and a correction "leave uncorrected any other defect they meet,
    which they name in their reports and the orchestrator carries into the request's findings
    outside the task's scope".
  - `task-cycle/change/SKILL.md:216-219`: the report item **Defects left uncorrected**.
  - `task-cycle/skill/SKILL.md:296-297`: the orchestrator reads that item in every report of a fix or
    a correction.
  - `task-cycle/skill/SKILL.md:682-685`: "The end of a code review" puts each defect into the list.
  - `task-cycle/skill/request_template.md:255` (item 8 judges it) and `:541-542` (the section of the
    lower part holds it).

  After a correction, the request is rewritten by the template (`task-cycle/skill/correction.md:62-66`),
  so the defects a correction names reach it too.
- **Fix or let through 1, finding 2** (the review of the whole change checks that a slice which took
  a walk over walked the requirements left to it) — **made.**
  - WAY-406, a third sentence in its paragraph on leaving the walk (`decisions.md:7315-7316`), held
    by a complying and a violating example in its pair.
  - `task-cycle/review/whole_change.md:10-11` (the reports read, also of slices with a review of their
    own) and `:36-39` (the check, and a requirement with neither a case and verdict nor a reason as a
    finding).
  - `task-cycle/skill/SKILL.md:567-568` (the dispatch gives those reports).
- **Fix or let through 1, finding 3** (the review of a fix treats a stale copy of what the fix
  altered, left outside its diff, as a finding against WAY-420 that can block) — **made.**
  - WAY-420, last sentence of its second paragraph.
  - `task-cycle/review/fix.md:25-28`: such a place "is no such issue, also outside the diff … a
    finding in the fix, graded as any other, and a new Critical or Important one counts as one that
    remains".

  This agrees with WAY-162 and with the rule that a fix of Minor findings fails only on a new
  Critical or Important finding.
- **Fix or let through 1, finding 5** (the agent of a plan's *Foundation entries* and the agent of a
  planned return step fall under a role of WAY-420) — **made.** The remark names no role. The
  correction gives the entries agent the executor's role, with the files of its entries taking the
  place of a *Change*, and gives the return step the one author's role.
  - WAY-420, first and third paragraphs.
  - `change/SKILL.md:48-51`.
  - `planning.md:57-60`, with the settling before the next slice.
  - `skill/SKILL.md:487-489` (before slice 1) and `:514-516` (no mismatch for a file changed after a
    send-back).

  Each role fits where the agent stands in the cycle: the first works before the slices, the second
  after them all. The WAY-420 rationale gives that reason.
- **Findings outside the task's scope, 4** (in a product the search leaves out the pinned
  `.the-way`) — **made.** One sentence in WAY-420 (`decisions.md:7580-7581`) and one in
  `change/SKILL.md:42-43`, each held by an example in the pair.
- **Minor findings, 1** (the violating example for the pair of WAY-406) — **made**, word for word:
  "a slice that adds data leaves its walk to a slice after the one whose screen first shows that
  data" (`decisions.md:7350-7351`).
- **You accept by merging, 2–7** — accepted; no change was asked and none was made for them.

## Findings

### Critical

none

### Important

none

### Minor

- **m1 — `task-cycle/skill/SKILL.md:684` and `task-cycle/skill/request_template.md:542`**, within
  the remarks. The text reads: "goes into the list of findings outside the task's scope …, with the
  report's words and its place, once where the list holds it already". The phrase is meant to keep a
  defect from standing twice. It can also be read as "goes into the list only where the list already
  holds it", which would keep every new defect out of the request: the opposite of remark 1. The
  rest of the paragraph and the remark make the intended reading likely, so this is Minor. A wording
  such as "and only once, where the list already holds it" removes the second reading.
- **m2 — `task-cycle/skill/SKILL.md:487-489` and `:497-507`**, within remark 5. The orchestrator now
  settles the places the report of the *Foundation entries* agent names before slice 1. The
  mechanical check, which returns a report that lacks **Other places that state what changed**,
  still covers only the slices' executors. A report of the entries agent that omits the item
  therefore passes, and its unnamed places reach no slice. The correction names this under its
  *Concerns*. The item is required by the list of `change/SKILL.md` section 6, which the agent
  follows, so the gap is in the orchestrator's check only. Minor.

The roles now named in WAY-420 match `change/SKILL.md` section 1 and `planning.md`. The binding
sentences of WAY-406 and WAY-420 stay within three sentences a paragraph, and the foundation check
passes. Each new part of a binding sentence has an example in its pair: the review that checks a
walk taken over, the request carrying a named defect, the review of a fix finding a stale copy, the
two added roles and the pinned the-way. The rationales name no file. My searches found no other
place still stating the old reading list of the review of the whole change, the old rule on an issue
outside a fix's diff or the old roles.

### Judged against what was first left unread

I later read whole WAY-161, WAY-162, WAY-263, WAY-419, WAY-135, WAY-260, WAY-11, WAY-33 and
WAY-287, and the glossary terms `binding sentence`, `foundation step`, `return step` and `files
test`, and judged the range against them. This reading adds no finding:

- **WAY-162**: `task-cycle/review/fix.md:25-28` and WAY-420's second paragraph count a stale place
  that a fix left as a finding in the fix, and a new Critical or Important one as one that remains.
  That is WAY-162's own rule for a finding of the fix; within a fix made for Minor findings alone,
  only such a finding fails the review, as before.
- **WAY-161, WAY-287 and WAY-289**: the request's item of findings outside the task's scope (WAY-161)
  now also holds the defects a fix or a correction names. WAY-161 does not limit that item to the
  reviewers' findings, and it moves no finding between its kinds. Item 8 judges these defects as
  findings outside the scope, so WAY-289's list of what it judges reaches them through that item.
  No kind of item is added to the section for the human's decisions, so WAY-287's rule for a new
  kind does not come into play.
- **WAY-419**: the earlier wordings of the changed binding sentences of WAY-406 and WAY-420 are
  each still held by an example: "its search met" became "it met" in both examples of the fix, and
  no example was dropped. Every new part has a complying and a violating example.
- **WAY-263**: the skills now say what WAY-406 and WAY-420 say for each new part: the review of a
  walk taken over, the way of a named defect, the review of a fix, the two roles and the pinned
  the-way. Nothing is broader and no qualification is dropped.
- **WAY-11**: the return step "corrects in the same change whatever no longer matches". The planned
  return step changing every place it finds agrees with that.
- **WAY-135**: the remark on finding 5 left the role open, and the correction chose one. I judge it
  no open design choice in substance. Of the two roles only one fits each agent: the agent of the
  entries works before the slices, whose files it must not take over, and the return step works
  after them all, with nothing left to hand a place to. The entry is marked `the cycle's`, so the
  human accepts it at the merge (WAY-114).
- **WAY-260**: the new report item **Defects left uncorrected** stands apart from **Searches not
  found or unclear**, so the process remarks do not take it in.
- **WAY-33**: the correction's report gives a search of the foundation through the index of four
  sections and two parts, and the links it added are WAY-406 → WAY-136 and WAY-420 → WAY-161,
  WAY-162. I found no entry that names WAY-406 or WAY-420, or that states the rules this correction
  changed, still standing against them.
- **Glossary**: "binding sentence" in the rationales means what the glossary gives. "A plan's
  *Foundation entries*" names the plan's foundation step by the plan's field, as the skills already
  do. "Return step" is used in the glossary's meaning. No `files test` is written or changed.

## Declined to judge

- A defect that a fix or a correction meets and leaves may lie within the task, yet it goes into the
  request's list of findings outside the task's scope. WAY-161's rationale gives the sorting of
  findings into that list to the reviewer, so here the agent of the fix sorts it instead. Remark 1
  places it in that list in so many words, and the remarks bind this correction, so the place is
  the human's choice and outside what this review judges.

## Checks run

| Command | Where | Exit | What it showed |
|---|---|---|---|
| `git rev-parse HEAD`; `git log --oneline bdef356f..50d3c4bd`; `git diff bdef356f..50d3c4bd`; `git diff 8d733437 bdef356f --stat` | reviewed worktree | 0 | head as dispatched; one commit, 7 files; the base's tree equals `8d733437` |
| `python -B elements/common/foundation_check.py` | reviewed worktree, head | 0 | 0 errors |
| `python -B instruction-files/check_instructions.py` | reviewed worktree, head | 0 | 0 error, 0 warn, 5 info |
| `python -B task-cycle/private_paths_check.py foundations` | reviewed worktree, head | 0 | 5 files, 0 listed |
| `python -B gate/run_tests.py product-guidelines` | reviewed worktree, head | 0 | OK |
| `python -B gate/run_tests.py task-cycle` | reviewed worktree, head | 0 | 620 tests OK, 2 skipped (Windows) |
| `git status --short` after the runs | reviewed worktree | 0 | clean |

Manual checks: I searched with Grep, outside `docs/` and `.runs/`, for `every (such )?place`,
`Defects left uncorrected`, `leaves out the pinned`, `took/takes a walk over`, `outside the fix` and
the reading lists of the review of the whole change. I also read
`task-cycle/skill/correction.md:55-104` (how the request is rewritten after a correction),
`task-cycle/skill/request_template.md:250-268` (item 8) and `task-cycle/skill/SKILL.md:622-688` (the
return step and "The end of a code review"). The tests of `elements/common` and `agent-instructions`
were not run again: the correction changes no script or test, and its report gives exit 0 for them
on `50d3c4bd`. The full gate is CI's run on the request.

## Reach beyond the dispatch

- `task-cycle/skill/correction.md:55-104`: whether a correction's named defects reach the rewritten
  description.
- `task-cycle/skill/request_template.md:250-268` and `task-cycle/skill/SKILL.md:622-688`: the context
  of the changed lines.

## Working copies

none made; the checks ran in the reviewed worktree and read only, which `git status` confirms.

## Unread material

none. Every decision the handoff names is read whole.

- In my earlier reviews of this cycle, or around the lines this correction changes: WAY-406,
  WAY-420, WAY-407, WAY-408, WAY-289, WAY-136, WAY-229, WAY-25 and WAY-294.
- When the orchestrator asked, after the first version of this report: WAY-161, WAY-162, WAY-263,
  WAY-419, WAY-135, WAY-260, WAY-11, WAY-33 and WAY-287.

The whole glossary is read, the five terms the handoff names among them. The part map, the
invariants and the guidelines the handoff names were read whole in the first review.

## Searches not found or unclear

none
