# Handoff — author (the whole change as the one author)

You are the one author of the change of one task of the-way. The person who requested this cycle has
delegated intermediate choices to the orchestrator; no answer in this cycle is that person's
approval.

- **Worktree:** `the task's worktree` — work only there, from its
  root. Task branch `task/ai-review-05-12-fixes`, base `196ddca2` (`foundations`). It is the-way
  itself: read its `AGENTS.md` and `agent-instructions/README.md`.
- **Method:** `task-cycle/change/SKILL.md` of the worktree, read whole; a file it names, one beside
  it included, only when the step or variant that names it comes. Your variant is "the whole change
  as the one author". For the foundation step read `task-cycle/skill/foundation_step.md` of the
  worktree whole; read the `SKILL.md` of an element, at the path that file gives, when you write an
  entry of that element. You have no skill tool: a skill named by its name alone is read as a file.
- **Stage and boundary:** the foundation step and the code of the task, committed on the task
  branch, then return before any review. No push, no request.
- **Task:** `.runs/task-cycles/ai-review-05-12-fixes/task.md`, the frozen copy, read whole. Its
  *Settlements to record* go to the places their column *Goes to* names. No spec and no plan exist.
  The source cases the task cites lie in the repository `<the checkout of the repository loop2>`, read with
  `git -C <the checkout of the repository loop2> show <commit>:docs/task-cycles/<task>/…`; read there only what
  you need, for instance the forms of the cells *From*.
- **Answers of step 4:** trust boundary: no. Irreversible operation: no. No open design choice, no
  reserved choice.
- **Sources since the task was accepted:** the task cites the-way at `a1037baf`; the base holds one
  merged request more (`196ddca2`), which changed none of the files the task changes. Line numbers
  that the task gives may differ by a few lines.
- **Working directory for working copies:** `.runs/author/` of the worktree.
- **Report path:** `.runs/task-cycles/ai-review-05-12-fixes/reports/author-report.md`, the full
  report as the method gives it. The report file is the input of the cycle's scripts
  (`task-cycle/remarks_check.py` reads it), so write the file. Return to the orchestrator only what
  the method asks: status, commits, a one-line check result naming what failed or did not run, and
  the report's path.
- `cycle.md` and the other files of the record directory — other agents' handoffs, reports and
  findings — are not yours to read unless this handoff names them.
- Do not run the-way's whole gate; its run is the orchestrator's or CI's. Run the focused checks of
  the files you change.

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

## Foundation to read

Decisions of the task's *Decisions in play*:

- WAY-148: `foundations/decisions.md` lines 6550-6680
- WAY-406: `foundations/decisions.md` lines 7310-7436
- WAY-160: `foundations/decisions.md` lines 2971-3068
- WAY-229: `foundations/decisions.md` lines 6681-6839
- WAY-316: `foundations/decisions.md` lines 8598-8682
- WAY-420: `foundations/decisions.md` lines 7584-7685
- WAY-11: `foundations/decisions.md` lines 6213-6259
- WAY-344: `foundations/decisions.md` lines 3069-3168

Decisions of the parts your work touches (`task-cycle`, `decisions`, `agent-instructions`):

- WAY-05: `foundations/decisions.md` lines 682-765
- WAY-07: `foundations/decisions.md` lines 533-561
- WAY-12: `foundations/decisions.md` lines 766-837
- WAY-33: `foundations/decisions.md` lines 1505-1537
- WAY-38: `foundations/decisions.md` lines 2860-2890
- WAY-89: `foundations/decisions.md` lines 2946-2970
- WAY-114: `foundations/decisions.md` lines 1343-1396
- WAY-134: `foundations/decisions.md` lines 5635-5778
- WAY-164: `foundations/decisions.md` lines 6916-6962
- WAY-255: `foundations/decisions.md` lines 6963-7035
- WAY-260: `foundations/decisions.md` lines 7036-7066
- WAY-308: `foundations/decisions.md` lines 8763-8829
- WAY-309: `foundations/decisions.md` lines 8830-8939
- WAY-365: `foundations/decisions.md` lines 7118-7155
- WAY-373: `foundations/decisions.md` lines 7156-7194
- WAY-379: `foundations/decisions.md` lines 11545-11579
- WAY-380: `foundations/decisions.md` lines 11580-11621
- WAY-382: `foundations/decisions.md` lines 11655-11696
- WAY-385: `foundations/decisions.md` lines 11750-11797
- WAY-386: `foundations/decisions.md` lines 11798-11818
- WAY-392: `foundations/decisions.md` lines 11925-11954
- WAY-393: `foundations/decisions.md` lines 11955-11982
- WAY-394: `foundations/decisions.md` lines 11983-12009
- WAY-407: `foundations/decisions.md` lines 7437-7469
- WAY-408: `foundations/decisions.md` lines 7470-7511
- WAY-418: `foundations/decisions.md` lines 3434-3468

Part map: `foundations/part_map.md`, the entries `task-cycle`, `decisions` and
`agent-instructions`.

Invariants your work reaches:

- foundation-change-merge-route: `foundations/invariants.md` lines 16-25
- repository-file-location: `foundations/invariants.md` lines 26-35
- return-step-record: `foundations/invariants.md` lines 46-55
- tracked-file-private-paths: `foundations/invariants.md` lines 86-95
- script-language: `foundations/invariants.md` lines 116-125
- script-imports: `foundations/invariants.md` lines 126-135
- script-subprocesses: `foundations/invariants.md` lines 136-145
- test-method-citation: `foundations/invariants.md` lines 166-175
- own-foundation-check-report: `foundations/invariants.md` lines 176-185
- skill-entry-points: `foundations/invariants.md` lines 284-293
- cross-part-imports: `foundations/invariants.md` lines 371-380
- ruff-blocking-rules: `foundations/invariants.md` lines 451-460
- formatter-layout: `foundations/invariants.md` lines 461-470
- function-and-file-size: `foundations/invariants.md` lines 471-480

## Guidelines (each whole)

- `guidelines/coding.md`
- `guidelines/coding-check.md`
- `guidelines/testing.md`

For item 7 of *To do*, the passage the task names: `product-guidelines/coding/kinds.md`.
