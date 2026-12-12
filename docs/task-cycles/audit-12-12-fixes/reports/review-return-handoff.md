# Handoff — review of the return step

## Delegation

Mariusz asked for this task cycle of the-way and delegated its intermediate choices to the
orchestrator. You made none of the change.

## Where you work

Worktree the task's worktree, branch `task/audit-12-12-fixes`. Read no
other checkout of the-way. The review is read-only: change no tracked file.

## Your stage

Method: `task-cycle/review/SKILL.md`, the review of the return step's commits (its section 2). Read
it whole, and a file it names only when the step or variant that names it comes. Do not run the whole
gate.

## What you review

- Range: `a1f46f4c3fd055ca489bdf6ab90ef09c50018d18..3aba9a88a7ab4587de08f3665cc6218be7b88f4f` (one
  commit of the return step). The review of the whole change and of its fix already passed up to
  `a1f46f4c`; the whole change started at `c81d2fa3`.
- The author's report: `.runs/task-cycles/audit-12-12-fixes/reports/author-return-report.md`. The
  return step writes and corrects no foundation entry.
- The task, frozen: `.runs/task-cycles/audit-12-12-fixes/task.md`. The passage the commit bears on,
  its item 6 of *To do*, word for word:

> 6. Miary mechanizmu (`mechanism_measures.md`) stoją osobno dla każdego repozytorium tak jak koszt: w obrazie serii, w porównaniu przed i po poprawce, w wierszach wersji, a spadek liczony jest względem tego samego repozytorium. Jak przy koszcie: tabele zaczynają się kolumną *Repository*, para wierszy porównania stoi dla repozytorium, które ma cykle po obu stronach poprawki, a wiersz wersji bez wartości stoi osobno dla każdego repozytorium. Pliki: `process-audit/audit_count.py` z modułami, które składają serie i raport (m.in. `series_summary.py`, `version_analysis.py`, `audit_report.py`), oraz `process-audit/SKILL.md`, krok 3, punkt 4 — akapit „*The image* of a series…” (ok. linii 237–244) i akapit „The series of *Measure versions* follow in the same matter…” (ok. linii 298–318).

- Trust boundary: yes for the change as a whole (the count reads records of cycles from git history
  of product repositories); irreversible operation: no.

## Selection

- Decisions: WAY-339, WAY-420 (in `foundations/decisions.md`), each whole.
- Guidelines, each whole: `guidelines/coding.md`, `guidelines/coding-measuring-report.md`,
  `guidelines/coding-shared-module.md`, `guidelines/testing.md`.

## Working copies

Your directory: `.runs/review-return/` under the worktree. The rule, word for word:

> An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
> clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own
> directly under the ignored `.runs/` of the task's worktree, the directory its handoff names; never
> in the system's temporary directory, in the scratch directory of a session or in the main checkout
> of the repository. In a product, a worktree or checkout made to run checks gets its `.the-way`
> populated, and the dependencies those checks need installed as the product's own rules give,
> before they run; otherwise they fail for that reason. The screenshot that a screenshot tool, such as the Playwright server, saves by
> itself under its session's directory is moved into the agent's directory and the original removed,
> except a screenshot that is shown to the human: that one goes where `task-cycle/change/ui_check.md`
> says, to the place the product's foundation settles for screenshots, and into the agent's directory
> only where no such place is settled. The files that a product's own tools and tests make by
> themselves are no working copy of the agent and stay outside this rule. Before the agent returns,
> each time it returns, it removes its copy — a worktree with `git worktree remove --force`, then
> `git worktree prune` — keeps in `reports/` beside its report what the report needs, the input and
> command of a probe that shows a finding among them, and states in
> the report where each copy stood and that it was removed. Where a removal fails, the agent finishes
> all the same and names in the report the remainder, with its full path and the reason it stayed. It
> removes a copy, as any directory, by its path written out in full in the command, never through a
> shell variable: an empty variable turns the removal on the directory the shell stands in.

The pinned Ruff, where a check needs it, lies in `.runs/quality-venv` of the main checkout
the main checkout.

## Report

Write your full report to
`docs/task-cycles/audit-12-12-fixes/reports/review-return-report.md`
and return its first line, a one-line check result and that path. The report file is the input of the
cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file. The other files of
the record directory are not yours to read unless this handoff names them.
