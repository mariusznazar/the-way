PASS 7d69592867acfeb127e009c57d78c03120abc941

Review of the whole change, range `bbcd3b94..7d695928`: one commit, two files, no plan, no spec.

## Findings

### Critical

none

### Important

none

### Minor

none

### Out of scope

none

## Coverage of the task

- *To do* 1 and settlement row 1: met. The paragraph stands once in `task-cycle/skill/SKILL.md:352`, word for word, after the paragraph ending "the directory the shell stands in." and before "The handoff gives the directory as". The first paragraph is unchanged, and `SKILL.md:188` ("copies word for word the first paragraph of "Working copies"") still points to the right text.
- *To do* 2 and settlement row 2: met. The sentence stands once in `task-cycle/record_template.md:107`, word for word, right after the sentence the task names and in the same paragraph. Its claim is true: `unread_material_check.py` reads the section `Slices` (`table_cells`, line 181), accepts a table with no row and refuses a missing section.
- *Out of scope* kept: neither the script `unread_material_check.py`, its tests nor the first paragraph of "Working copies" changed.
- No foundation entry changed and the task asks for none. Both settlement rows go to an instruction file. Step 12 of the skill orders the review of a merge and the run of checks but does not order them at the same time, so the new paragraph contradicts nothing there. A checkout "of its own" falls under WAY-373, which the paragraph before it gives.
- The author's claims: the search for other places was repeated by the distinctive words (build with worktree or checkout, `Slices`, the route without a plan, parallel work). No other place states either rule or contradicts it.
- The author's own-work check names word-for-word text and placement. That fits the weakest point of a change whose text is settled, and I confirmed it with a comparison of my own.
- Structure: `SKILL.md` grew from 1004 to 1009 lines and `record_template.md` from 290 to 291. The change touches only Markdown files, which the rule of size does not cover, so its test was not run.
- Seen and not made a finding: the body of the commit message says "while another agent builds or tests there", while the rule says "anything else", the orchestrator's own commands included. The rule in the file is right and is the text agents follow, so this has no consequence for the change.

## Declined to judge

- One agent that starts two builds at once by itself: the orchestrator alone reads the paragraph. The task names this limit as known and accepted.

## Parts neither checked nor named

none (the range alters no binding sentence of a decision)

## Checks the product gives this review

The change touches no code and no test, so `guidelines/testing.md` was not read and no such check was looked for.

## Checks run

- `python -B .runs/review-whole/probe.py` - exit 0; kept as `reports/review-whole-probe.py`. It compares both blocks of `task.md` with the files, line breaks aside: one occurrence each. It then runs `unread_material_check.py` on a record whose one report names unread material: with the header-only table taken from the template the script exits 0; with no `Slices` section it exits 2 with `Error: cycle.md holds no table under `## Slices``. To repeat it, create `.runs/review-whole/probe/reports/a-report.md` holding a heading and the line `**Unread material:** a file.`, and run from the worktree's root.
- `python -B instruction-files/check_instructions.py` - exit 0, 0 errors, 0 warnings, 7 info lines.
- `python -B task-cycle/change_file_sizes.py bbcd3b94 7d695928` - exit 0, numbers above.
- `git diff --check bbcd3b94 7d695928` - exit 0.
- Search of the added lines for an em dash or an en dash - none found.
- By reading: the new sentences against each rule of `guidelines/prose.md`. No departure found.
- Author's log `.runs/author/task_cycle_tests.log` read at its end: `Ran 682 tests`, `OK (skipped=2)`, as the author reports.

## Checks not run

- Tests of `task-cycle`: not repeated. The author's log shows them passing, no script changed, and the computer is loaded.
- Full gate: not run, by the handoff; CI runs it on the request.

No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `task-cycle/skill/ordered_runs.md` (whole) and steps 9 to 12 of `task-cycle/skill/SKILL.md`: to look for an order of parallel work that the new paragraph would contradict.
- `task-cycle/unread_material_check.py` (whole) and the class `ErrorTest` of its tests: to check the claim of the template's new sentence.
- The author's private rules for scripts, outside the repository: a hook required them before a script ran.

## Working copies

- `.runs/review-whole/` held the index of decisions, the probe and its input. Removed.

## Unread material

- Decisions of the index read whole: 4 (WAY-344, WAY-373, WAY-442, WAY-401). The last lines of the *Rejected* of WAY-344, unread when this report was first written, are now read at the orchestrator's request. They do not change the verdict: they reject other exit codes and exceptions for a missing field, and the change leaves the script and its refusal of a missing section as they were.
- The sections of the log "Review of a change", "The request and the human" and the others outside the change's topics were run through by heading alone.
- Guideline files: `guidelines/prose.md` read whole. `guidelines/coding.md` and `guidelines/testing.md` not read, since no code and no test changed.
- `task-cycle/skill/SKILL.md` and `task-cycle/record_template.md`: read in the sections around the change and where the searches led, not whole.

## Searches not found or unclear

none
