# Handoff — the review of the whole change

You are the reviewer of the whole change of a task of the-way, dispatched by the orchestrator of
the task cycle (`task-cycle/skill/SKILL.md`). The person who requested the cycle has delegated
intermediate choices to the orchestrator; no go-ahead you get is that person's approval. You did not
make the change.

## Where you work

- The worktree, and the root of every path below: `the task's worktree`
  (branch `task/ai-review-09-12-fixes`). The-way here is this worktree itself: no pinned `.the-way`.
- Your directory for working copies: `.runs/review-whole/`.
- Your report: `.runs/task-cycles/ai-review-09-12-fixes/reports/review-whole-report.md`. The report
  file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that the
  refusal of a write of a file whose name starts with `report` leaves open. Its first line is
  `PASS <sha>` or `FAIL <sha>` (or `questions`). If the harness refuses the write all the same,
  return the report whole as your answer.
- `cycle.md` and the other files of `.runs/task-cycles/ai-review-09-12-fixes/` — other agents'
  handoffs, reports and findings — are not yours to read, except this handoff, the frozen task and
  the author's report named below.

## Method

Read `task-cycle/review/SKILL.md` whole, and a file it names, one beside it included, only when the
step or variant that names the file comes. Your variant: the review of the whole change; the skill
sends you to `task-cycle/review/whole_change.md` for what you read and check. You alone select your
own foundation and guidelines, by the parts of the change.

## What you review

- Range: base `1c4e3df4f2b9d2e30ab8a93d5345ad27b0ef5178` to head `b347b850` (the head you must find
  at `git rev-parse HEAD`; on a mismatch ask which range to review). Compute the diff yourself:
  `git diff 1c4e3df4..b347b850`, `git log 1c4e3df4..b347b850`.
- The frozen task, read whole: `.runs/task-cycles/ai-review-09-12-fixes/task.md`. Independent task.
  No spec and no plan: the task settles every choice (one author, one slice of work). There are no
  slices and no foundation entries written. The task's *Settlements to record* rows 1 and 2 go to the
  two skill files `task-cycle/change/SKILL.md` and `task-cycle/review/SKILL.md`; check each row is
  carried out, and that the two new passages agree with each other and with the answers of
  *Questions to settle* (including what was *Not chosen*).
- The author's report, a set of claims to verify, not evidence:
  `.runs/task-cycles/ai-review-09-12-fixes/reports/author-report.md`. The author's search for other
  places that state what changed is one of the claims: repeat it by the distinctive words of the rule,
  as the new sentence of `task-cycle/review/SKILL.md` asks, before you rely on it (a rule changed:
  the search by the words that carry the rule, in each language the repository writes, reading the
  hits). The task's *Out of scope* and its *Context* tell what the change is not.

## Answers of the orchestrator at start

- Trust boundary: no. Irreversible operation: no.
- Route: one author without a plan; the author is `the-way-author`, class `same`.
- The two ordinary checks of the product's gate are the orchestrator's or CI's; you run none of the
  product's gate. Run what your method says you run.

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

Read-only on the repository: you commit nothing. Report the findings as the method gives them,
each with the reviewer's own grade and scope; the orchestrator moves none from one kind to another.
