PASS 2e25417849793c19450b7999ec3a181e9d85694a

# Review of the fix: ai-review-08-12-fixes

The fix is the range `f4eb26b1..2e254178`, one commit, `2e254178` "State the root, the POSIX shell
and the exit code of the prose search command". `git rev-parse HEAD` is
`2e25417849793c19450b7999ec3a181e9d85694a`. The findings file holds 3 Minor findings and no blocking
one, so only a new Critical or Important finding could fail this review (WAY-162). There is none.

Counts: blocking 0, Minor 1 (new, within the fix diff), out of scope 0.

## Findings of the findings file

1. **Minor 1, the run from the root: fixed.** All three sentences now say "from the repository's
   root": `task-cycle/change/SKILL.md:42-43`, `task-cycle/plan/SKILL.md:187` and
   `elements/glossary/skill/decide_entry.md:12`. I ran it myself. From `task-cycle/`, the command
   with `Read\s+every\s+use` printed nothing and exited 123. From the root, the same kind of search
   printed all three files. The text now tells the reader where to run it.
2. **Minor 2, the exit code: fixed.** All three places say to read the printed matches, not the exit
   code, "since `xargs` returns 123 when one batch of files has no match". That is accurate: `xargs`
   returns 123 when any run of `rg` exits 1, and a search with no match at all is one such batch. My
   probe 2 of the whole review showed this. The fix took the first of the two ways I offered, which
   is enough.
3. **Minor 3, PowerShell has no `xargs`: fixed.** All three places now say "in a POSIX shell such as
   Git Bash". An agent in PowerShell is told which shell to use instead of meeting an error. The
   author says the task's *Context* claim, that the pipe works outside Claude Code's Bash, does not
   hold for `xargs`, and leaves that claim to the human. That is right: the frozen task is not the
   fix's to change.

## The fix diff

- Nothing broken. The meaning of each of the three sentences stays as the task gives it:
  - any whitespace, line breaks included;
  - `rg -U` with `\s+`;
  - over the files git lists, leaving out `.the-way`;
  - not `git grep`, with its reason (in `task-cycle/change/SKILL.md`).

  The acceptance criterion is not touched: the command is unchanged.
- Other places (WAY-420): the search `git ls-files -z | xargs -0 rg -U -l 'from\s+the\s+repository.s\s+root,\s+in\s+a\s+POSIX\s+shell'`
  finds exactly the three files. No other tracked file states the command (the whole review searched
  the same terms).

### New Minor finding (within the fix diff)

1. `task-cycle/plan/SKILL.md:191` — within the task. The fix joined two sentences onto one line of
   175 characters: "elsewhere. A slice that changes behaviour names the test it starts from. They
   are the". The file otherwise wraps near 100. This is polish only: no check reads the width and no
   reader misreads it, but the next diff of that bullet will be harder to read. Evidence: `awk 'length
   > 100'` on the file shows line 191 at 175 bytes. The other lines over 100 are 101-108 bytes,
   because the em dash takes three bytes. The same count before the fix had no line near that width.

## Declined to judge

- In `task-cycle/change/SKILL.md:44-46`, the reason now stands after the fragment "Not `git grep`,
  which reads one line at a time, since ...". I set this aside: it reads as a sentence of the
  instruction, the sense is the task's draft, and it is no defect.

## Checks run

- `git log` / `git diff f4eb26b1..2e254178` — one commit, three files.
- `python -B instruction-files/check_instructions.py` — exit 0, "0 error, 0 warn, 5 info".
- `python -B task-cycle/test_handoff_rows_check.py` — exit 0.
- `python -B agent-instructions/test_skill_entry_points.py` — exit 0.
- `python -B elements/common/test_elements_pending_marker.py` — exit 0.
- `python -B task-cycle/test_private_paths_check.py` — exit 0.
- `git ls-files -z | xargs -0 rg -U -l 'from\s+the\s+repository.s\s+root,\s+in\s+a\s+POSIX\s+shell'`
  from the root — the three files, exit 0. This search matches across a line break in
  `task-cycle/change/SKILL.md:42-43`.
- From `task-cycle/`: `git ls-files -z -- ':!.the-way' | xargs -0 rg -U -l 'Read\s+every\s+use'` —
  no output, exit 123. It confirms the subdirectory behaviour that the new words "from the
  repository's root" guard against.
- `awk 'length > 100'` over the three files, and the same count on `f4eb26b1:task-cycle/plan/SKILL.md`
  — for the new Minor.
- Not run: `gate/run_tests.py` (the handoff forbids it). No command ran longer than 15 minutes.

## Reach beyond the dispatch

- none. The foundation and guidelines are those of my review of the whole change: WAY-420, WAY-148,
  WAY-12 and WAY-99, and no guideline file, since the fix holds no code or test.

## Working copies

- none made in this round. `.runs/review-whole/` does not exist.

## Unread material

- none.

## Searches not found or unclear

- none.
