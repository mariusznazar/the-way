# Fix report: Minor findings of the review of the whole change

**Status:** done

## Commit

- `2e254178` — State the root, the POSIX shell and the exit code of the prose search command (range `f4eb26b1..2e254178`)

| File | Added | Removed |
|---|---|---|
| `task-cycle/change/SKILL.md` | 5 | 3 |
| `elements/glossary/skill/decide_entry.md` | 4 | 2 |
| `task-cycle/plan/SKILL.md` | 3 | 2 |

## Findings

1. **Run from the root (Minor 1): fixed.** Each of the three sentences now says "from the repository's root". Checked by runs A to C in the own-work check below.
2. **Exit 123 when a batch has no match (Minor 2): fixed by telling the reader to decide by the printed matches.** Each sentence now says to read the printed matches, not the exit code, since `xargs` returns 123 when one batch has no match. Checked: a no-match search from the root exits 123. I did not add a form without `xargs`; the reviewer named this as one of two options.
3. **PowerShell has no `xargs` (Minor 3): fixed by naming the shell.** Each sentence now says "in a POSIX shell such as Git Bash". This contradicts the task's *Context* claim that the pipe "działa także poza Bashem Claude Code": it holds for `rg` but not for `xargs`. I did not change the task document, which is not mine to change. The fix is a shell requirement in the instruction text; no PowerShell-compatible form was found that works in both shells with one wording. Left for the human: whether the task's *Context* claim should be corrected, and whether a PowerShell form is wanted.

## Own-work check (section 3)

- **Requirement most likely unmet:** the fix must make the search reach the whole repository only from the root, and must say so in all three places. The task's *Context* states that a run from a subdirectory lists only that subdirectory, so a sentence that omits the root could still mislead.
- **Check:** run the exact command from the root and from a subdirectory, with a phrase that exists in files at the root and outside the subdirectory, and one phrase broken across a line break.
- **Runs** (from `the task's worktree`):
  - A, from the root, phrase broken across a line break (`from\s+the\s+repository.s\s+root`): `git ls-files -z -- ':!.the-way' | xargs -0 rg -U 'from\s+the\s+repository.s\s+root'` printed the matches in `task-cycle/change/SKILL.md` (both lines of the phrase), `task-cycle/plan/SKILL.md` and `elements/glossary/skill/decide_entry.md`, exit 0.
  - B, from the root, phrase only in an `elements/` file: `git ls-files -z -- ':!.the-way' | xargs -0 rg -U -i -w 'Read every use;\s+the\s+uses'` printed `elements/glossary/skill/decide_entry.md`, exit 0.
  - C, same command from `task-cycle/`, same phrase as B: no output, `xargs` exit 123 (the phrase is outside the subdirectory, so the search cannot see it).
- **What it showed:** the command reaches the whole repository from the root and only the subdirectory from below it, and the phrase across the line break is found. The fix does not fall short on these points. The shell and exit-code wording already in the three places matches what C shows (exit 123 with no printed match).

## Checks

- `git ls-files -z -- ':!.the-way' | xargs -0 rg -U -i -w 'zzqq\s+nonexistent'` from the root, no match: exit 123 (confirms finding 2, as the wording now says).
- `python -B elements/common/test_elements_pending_marker.py`: exit 0 (OK).
- `python -B task-cycle/test_private_paths_check.py`: exit 0 (OK).
- `python -B agent-instructions/test_skill_entry_points.py`: exit 0 (OK).
- `python -B task-cycle/test_handoff_rows_check.py`: exit 0 (OK).
- Not run: the gate `gate/run_tests.py` (not run, per the handoff); the foundation check (no decision line or quoted sentence changed).

## Other places that state what changed

Search over the whole repository for the command text (`git ls-files -z`, `xargs -0 rg`, `rg -U`), with `rg -U -l` over `git ls-files -z`: the same three files as before (`task-cycle/change/SKILL.md`, `task-cycle/plan/SKILL.md`, `elements/glossary/skill/decide_entry.md`). All three changed here. No other tracked file states the command.

## Defects left uncorrected

- none. The reviewer's findings beside these were not stated in the findings file; the file lists only the three Minor findings above.

## Working copies

- none made in this round.

## Unread material

- `reports/review-whole-probe.sh` (the reviewer's probe script) was not opened; the findings file gives its probes' results, which I used as evidence and re-checked where cheap (finding 2).

## Searches not found or unclear

- none
