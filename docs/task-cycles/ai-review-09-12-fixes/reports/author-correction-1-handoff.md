# Handoff — a correction for the human's remarks (the one author, resumed)

You are the one author of this change, resumed for correction 1 of the open request #168. The human's
remarks bind. The person who requested the cycle has delegated intermediate choices to the
orchestrator; no answer you get is that person's approval.

## Where you work

- The worktree and the root of every path below: `the task's worktree`,
  branch `task/ai-review-09-12-fixes`; head you start from: `50e254ce` (the record's pair of commits is
  behind it: the tree holds only the change). Your directory for working copies: `.runs/author/`.
- Your report: `.runs/task-cycles/ai-review-09-12-fixes/reports/author-correction-1-report.md`. The
  report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case
  that the refusal of a write of a file whose name starts with `report` leaves open; if the harness
  refuses it all the same, return the report whole.
- Other files of `.runs/task-cycles/ai-review-09-12-fixes/` are not yours, except this handoff, the
  remarks, the frozen task and your own reports.

## Method and variant

`task-cycle/change/SKILL.md`, variant "a correction for the human's remarks". Because the correction
changes a decision of the foundation, read `task-cycle/skill/foundation_step.md` whole and follow it,
and the `SKILL.md` of the element of the entry you write, `elements/decisions/skill/SKILL.md`, as the
foundation step gives (edit the decision in place, WAY-07).

## The remarks

The human's remarks, word for word: `reports/correction-1-remarks.md` (full path
`.runs/task-cycles/ai-review-09-12-fixes/reports/correction-1-remarks.md`). Read it whole. In short: item 1
of the request, "fix it in this request": the decision WAY-33 in `foundations/decisions.md`
(the sentence "The search is not repeated before the merge and leaves no record.") is reworded so
that it says who does not repeat the search (the author, before the merge) and that the reviewer's
repeat of a search for other places is a check of the author's claim and not a second search of the
foundation; the rest of the decision keeps its meaning. Item 2 ("You accept by merging") is
accepted: no change.

Bounds:

- Reword only that sentence of WAY-33, inside its paragraph; keep the paragraph at the limits the
  foundation check reports (three sentences, 300 words). Leave WAY-33's *Rationale* and *Rejected*
  as they are: they are a record of the old reasoning and quote the old text.
- Search for the other places that state the same rule — that the author's search of the foundation is
  not repeated before the merge — by their distinctive words, as the new sentence of
  `task-cycle/change/SKILL.md` asks (each word alone, in each language the repository writes, reading
  the hits; the words that carry the rule: for example "repeated", "second search", "once", "leaves no
  record", "no second", "before the merge"; add your own). The orchestrator's own search found, as a
  start and not as the list: `elements/common/way_of_working.md:168` and `agent-instructions/README.md:47`
  (`There is no second search before the merge.`). Treat each place that states the rule as what holds
  today the same way: say who does not repeat it and that a reviewer's repeat is a check of the claim.
  The records of earlier cycles, the *Rationale* and *Rejected* of decisions and quotations of the
  old text stay as they are (WAY-420).
- Do not change the passage you wrote in `task-cycle/review/SKILL.md` or `task-cycle/change/SKILL.md`
  unless one of your searches shows a sentence there that states the old rule.
- Checks: `python -B elements/common/foundation_check.py` on the corrected tree, with its exit code
  and each line it lists (a decision's binding sentences over the limits is listed; a listing the
  change adds is to be avoided), and the search by the words above again after your edit, with its
  hits. Do not run the product's gate.

## Answers of the orchestrator

- Trust boundary: no. Irreversible operation: no. No spec, no plan: the remarks settle the choice.
- The correction touches a decision, so the return step is repeated after it (the orchestrator
  resumes you for it).

## Working copies (word for word from `task-cycle/skill/SKILL.md`)

An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own
directly under the ignored `.runs/` of the task's worktree, the directory its handoff names; never
in the system's temporary directory, in the scratch directory of a session or in the main checkout
of the repository. In a product, a worktree or checkout made to run checks gets its `.the-way`
populated, and the dependencies those checks need installed as the product's own rules give,
before they run; otherwise they fail for that reason. The screenshot that a screenshot tool, such as the Playwright server, saves by
itself under its session's directory is moved into the agent's directory and the original removed,
except a screenshot that is shown to the human: that one goes where `task-cycle/change/ui_check.md`
says, to the place the product's foundation settles for screenshots, and into the agent's directory
only where no such place is settled. The files that a product's own tools and tests make by
themselves are no working copy of the agent and stay outside this rule. Before the agent returns,
each time it returns, it removes its copy — a worktree with `git worktree remove --force`, then
`git worktree prune` — keeps in `reports/` beside its report what the report needs, the input and
command of a probe that shows a finding among them, and states in
the report where each copy stood and that it was removed. Where a removal fails, the agent finishes
all the same and names in the report the remainder, with its full path and the reason it stayed. It
removes a copy, as any directory, by its path written out in full in the command, never through a
shell variable: an empty variable turns the removal on the directory the shell stands in.

## Boundary

Commit by path; the correction's range is `50e254ce..<your head>`. Return your status, commits, a
one-line check result and the report path. Name in the report each place you changed and each place
you read and left, with its reason, your **Defects left uncorrected**, **Unread material**, **Searches
not found or unclear** and **Other places that state what changed**.
