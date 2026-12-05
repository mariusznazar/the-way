# Handoff — correction 1 for the human's remarks (the one author, resumed)

The request of the cycle is open (https://github.com/mariusznazar/the-way/pull/165) and the human
gave remarks on it. You make the correction. The person who requested this cycle has delegated
intermediate choices to the orchestrator; no answer in this cycle is that person's approval.

- **Worktree:** `the task's worktree`, branch
  `task/ai-review-05-12-fixes`.
- **Method:** `task-cycle/change/SKILL.md` of the worktree; your variant is "a correction for the
  human's remarks"; read what its row names.
- **Remarks:** `reports/correction-1-remarks.md`, that is
  `.runs/task-cycles/ai-review-05-12-fixes/reports/correction-1-remarks.md`. Each remark binds. The remarks name the items of the
  request's section *For you to decide*; your two reports and
  `.runs/task-cycles/ai-review-05-12-fixes/request.md`, which holds those items, are yours to read. Item 2 asks for a change; item 1 is
  let through and items 3-7 are accepted, so they ask for none.
- **Range:** the correction's range runs from the branch's head `5ed1cbc6`. Its tree equals that of
  the reviewed `72341ef9`; the two commits above it add and remove the record's copy.
- **Task:** `.runs/task-cycles/ai-review-05-12-fixes/task.md`, the frozen copy.
- **Foundation:**
- WAY-148: `foundations/decisions.md` lines 6550-6697
- WAY-344: `foundations/decisions.md` lines 3069-3168
- WAY-420: `foundations/decisions.md` lines 7601-7702
- WAY-406: `foundations/decisions.md` lines 7327-7453
- WAY-289: `foundations/decisions.md` lines 8363-8435
- WAY-38: `foundations/decisions.md` lines 2860-2890
- WAY-89: `foundations/decisions.md` lines 2946-2970
- WAY-365: `foundations/decisions.md` lines 7135-7172
- WAY-385: `foundations/decisions.md` lines 11767-11814
- WAY-164: `foundations/decisions.md` lines 6933-6979
- **Guidelines (each whole, as you read them for the change):** `guidelines/coding.md`,
  `guidelines/coding-check.md`, `guidelines/testing.md`.
- **Stage and boundary:** the correction, committed on the task branch, then return before its
  review. No push, no request. Do not run the-way's whole gate; run the focused checks of what you
  change.
- **Working directory for working copies:** `.runs/author/`.
- **Report path:** `.runs/task-cycles/ai-review-05-12-fixes/reports/correction-1-report.md`, the full report as the method gives it,
  holding each remark as made and how. The report file is the input of the cycle's scripts
  (`task-cycle/remarks_check.py` reads it), so write the file. Return to the orchestrator only what
  the method asks.
- `cycle.md` and the other files of the record directory are not yours to read unless this handoff
  names them.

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
