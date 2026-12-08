# Findings: Minor findings of the review of the whole change

Cut from `reports/review-whole-report.md` in the reviewer's words. No blocking finding.

## Minor

1. `task-cycle/change/SKILL.md:42-45`, `task-cycle/plan/SKILL.md:185-190`,
   `elements/glossary/skill/decide_entry.md:10-13` — within the task. The command
   `git ls-files -z -- ':!.the-way' | xargs -0 rg -U` searches the whole repository only when it is
   run from the repository's root: `git ls-files` run in a subdirectory lists only that subdirectory,
   and `rg` then reports nothing found elsewhere, exit 0. None of the three sentences says to run it
   from the root, though the task's *Context* states it ("Szukanie z punktów 1–3 *To do* biegnie od
   korzenia repozytorium: uruchomione w podkatalogu `git ls-files` wypisuje tylko ten podkatalog.").
   That is the same false "no other places" that the task removes, by a different path. It is Minor
   because the cycle's handoffs tell each agent to work from the worktree's root. Evidence: probe 1
   in `reports/review-whole-probe.sh`. From `docs/` of a product, the command found only
   `docs/d.md` and missed `note.md` at the root, which holds the wrapped phrase. A fix: add "from the
   repository's root" to each of the three sentences.

2. Same three places — within the task. A search that finds nothing ends with exit code 123, not 1,
   because `xargs` maps the exit 1 of `rg` to 123. When the file list is longer than one command line
   can hold, `xargs` runs `rg` in several batches. Then a phrase that is present also ends with 123,
   whenever any one batch has no match. A plan's *Check* that "proves a sentence of prose ... present"
   by its exit code would then report a failure while it prints the match. In this Git Bash, one
   command line holds 19058 bytes, which the-way's 354 tracked files fit (13164 bytes) and a larger
   product's list may not. The printed matches stay complete, so the WAY-420 search, which reads the
   output, is not affected. Evidence: probe 2 in `reports/review-whole-probe.sh`. With no match, the
   exit was 123. With a match and `-n 50` to force batches, the two files printed and the exit was 123.
   A fix: tell the reader that the printed matches decide and the exit code does not, or give a form
   without `xargs`.

3. Same three places — within the task. The prescribed pipe needs a POSIX shell with `xargs`. In
   Windows PowerShell 5.1 on the author's machine, `Get-Command xargs` finds nothing, while `rg` is
   on the PATH (`WinGet\Links\rg.exe`). The task's *Context* says the pipe "działa także poza Bashem
   Claude Code"; that holds for `rg` but not for `xargs` in PowerShell. An agent in a PowerShell
   session (Codex on Windows, or the PowerShell tool) gets a loud error rather than a silent miss, so
   the effect is a wasted turn. Before this change the base sentence named no pipe ("`rg -U` ...
   over the files `git ls-files` lists"). Evidence: probe 3 in `reports/review-whole-probe.sh`.
