# Handoff — the review of correction 1 (the same reviewer, resumed)

You are the reviewer of the whole change, resumed to review the correction made for the human's
remarks, once. You did not make the change or the correction. The person who requested the cycle has
delegated intermediate choices to the orchestrator; no go-ahead you get is that person's approval.

## Where you work

- The worktree: `the task's worktree`. Your directory for working copies:
  `.runs/review-whole/` (make worktrees there if you need them and remove them).
- Your report: `.runs/task-cycles/ai-review-09-12-fixes/reports/review-correction-1-report.md`. Its first
  line is `PASS <sha>` or `FAIL <sha>`. The report file is the input of the cycle's scripts
  (`task-cycle/remarks_check.py` reads it), the case that the refusal of a write of a file whose name
  starts with `report` leaves open; if the harness refuses it, return the report whole.
- Other files of `.runs/task-cycles/ai-review-09-12-fixes/` are not yours, except this handoff, the
  remarks, the frozen task, the correction's report and your own earlier reports.

## Method

`task-cycle/review/SKILL.md`, the review of a correction made for the human's remarks on the request:
read `task-cycle/review/fix.md` and follow it, the remarks in place of a findings file. Because the
correction changes a decision (WAY-33) and two files that state the same rule, you select the
foundation of the change as the method gives for a review of a change to the foundation: read
WAY-33 whole, the decisions the corrected sentence bears on, and the invariants and the part-map entry
of the parts touched (`decisions`, `elements-common`, `agent-instructions`, `task-cycle`), and run
the foundation check.

## What you review

- Range of the correction: `50e254ce..d741a1d6` (`git rev-parse HEAD` must give `d741a1d6`; compute
  the diff yourself). One commit, three files.
- The remarks the correction answers: `reports/correction-1-remarks.md` (full path
  `.runs/task-cycles/ai-review-09-12-fixes/reports/correction-1-remarks.md`), word for word. Item 1
  asks for the fix in this request: reword only the sentence of WAY-33, saying who does not repeat the
  search (the author, before the merge) and that the reviewer's repeat of a search for other places is a
  check of the author's claim and not a second search of the foundation; keep the decision's meaning
  otherwise; search for the other places that state the same rule by its distinctive words and treat
  them the same way. Item 2 is accepted: no change.
- The correction's report, a set of claims to verify, not evidence:
  `.runs/task-cycles/ai-review-09-12-fixes/reports/author-correction-1-report.md`. Its search for the
  other places that state the rule is one of the claims: repeat it by the rule's distinctive words,
  in English and in Polish, as `task-cycle/review/SKILL.md` section 1 now asks, before you rely on it.
- The frozen task: `.runs/task-cycles/ai-review-09-12-fixes/task.md`. Its *Out of scope* kept the
  decisions as they were; the human's remarks lift that bound for this sentence, as far as they say.
- Your earlier review's out-of-scope finding O1 is the one the correction answers.

Judge: does the reworded sentence say what the remarks say and keep WAY-33's meaning (its first
sentence, *Scope*, *Verification*, *Rationale*, *Rejected* untouched); do the other two reworded
places agree with it; is any place that states the old rule left; does the correction break a
decision, an invariant or a settlement of the task; the checks (the foundation check, the check of
instruction files). A Minor finding that remains does not block; a new Critical or Important finding
fails this review.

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

Read-only on the repository; commit nothing. Return the report's first line, your checks and the report path.
