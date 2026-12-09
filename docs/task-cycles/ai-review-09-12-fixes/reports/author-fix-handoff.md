# Handoff — the fix of a review's findings (the one author, resumed)

You are the one author of this change, resumed for one fix. The person who requested the cycle has
delegated intermediate choices to the orchestrator; no answer you get is that person's approval.

## Where you work

- The worktree and the root of every path below: `the task's worktree`,
  branch `task/ai-review-09-12-fixes`; head you start from: `b347b850`. Your directory for working
  copies: `.runs/author/` (the same as before).
- Your report: `.runs/task-cycles/ai-review-09-12-fixes/reports/author-fix-report.md`. The report
  file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that the
  refusal of a write of a file whose name starts with `report` leaves open. If the harness still
  refuses the write, return the report whole as your answer.
- `cycle.md` and the other files of `.runs/task-cycles/ai-review-09-12-fixes/` are not yours to read,
  except this handoff, the frozen task, the findings file and your own reports.

## Method and variant

`task-cycle/change/SKILL.md`, variant "the fix of a review's findings" (you have read the skill; read
the section of the fix again, and `task-cycle/change/fix.md` if the skill names it for the fix).

## The findings

The findings file, `reports/review-whole-findings.md` (full path
`.runs/task-cycles/ai-review-09-12-fixes/reports/review-whole-findings.md`), holds the reviewer's words
of two Minor findings, M1 and M2, both within the task. The review of the whole change passed
(`PASS b347b850`); there is no blocking finding. These two are fixed once, alone (WAY-161). Fix
exactly these two, as far as what you make allows:

- M1: wording of the two new passages (`task-cycle/change/SKILL.md`, `task-cycle/review/SKILL.md`).
  The reviewer offers wordings that would close it; you may use them or settle better words, within
  the task's answers (*Questions to settle* 1–4 and *Settlements to record* rows 1 and 2). Answer with
  evidence any part you hold wrong. Keep the lines of the files near the width of their neighbours.
- M2: the fix report states, in one sentence with its reason, whether the change alters behaviour a
  user sees in the running product (the sentence the one author's report owes by
  `task-cycle/change/SKILL.md`). Put it in `author-fix-report.md`; the commits hold nothing for it.

Not fixed: the out-of-scope finding O1 (WAY-33), which this handoff does not give you. Do not touch
`foundations/`.

Run the checks the fix affects again (the check of instruction files that your own-work check named),
give each with its command and exit code, repeat your search for other places that state what the
passages say, and name in the report any **Defects left uncorrected**, **Unread material**, **Searches
not found or unclear** and **Other places that state what changed** as the method gives its report.
Commit by path; the fix's range is `b347b850..<your head>`.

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

Do not run the product's gate and do not open a request. Return your status, commits, one-line check
result and report path.
