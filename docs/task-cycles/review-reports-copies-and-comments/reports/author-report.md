# Author report

**Status:** done with concerns (the concerns are in "Choices" and "Searches not found or unclear").

## Commits (branch `task/review-reports-copies-and-comments`, base `f9f03314`)

- `e793c8ff` Keep the parser and the report text of the scripts in one module (code, tests, part map)
- `8af1fa28` Have the reviewer report copied code and comments, and complete the move-question correction steps (WAY-363, review skill, whole_change.md, correction.md, request_template.md)
- `d9e7c521` Reflow WAY-363 and point the blocked-request item to its variant's stages
- `0fb25a46` Put the shared module on the path of the two checks that import it (found by my probe, see below)

No move ahead of a size threshold was needed: every changed script lost lines (net -48 in code files).

## What was done, by task item

1. `task-cycle/review/SKILL.md:156`: "Report a finding ... and grade it Minor" (weight unchanged).
2. `task-cycle/review/whole_change.md:43`: the list gains code repeated from existing code instead of merged (WAY-420) and a comment breaking `### Comments`.
3. New `elements/common/command_line.py`: `Parser(failure, **options)` (raises `failure(message)`) and `display`. All ten `class Parser` and all five `def display` removed; `process-audit` modules' `display = remarks_check.display` replaced by an import of it; `record_form_check.py` and `tracked_private_paths_check.py` no longer reach `display` / `Parser` through `remarks_check` / `private_paths_check`. Callers: image_files_check, private_paths_check, remarks_check, request_check, review_reminder, gate_times, remove_merged_worktrees, record_form_check, tracked_private_paths_check, audit_count (+4 audit modules for display), compare_log_entries, decision_index, plan_state. `cell` in `cycle_stages.py` left apart, with the comment of settlement 2.
4. `task-cycle/markdown_cell.py`: the line naming its importers removed. `gate_times.py` description now says `command_line.py` of `elements/common/` stands beside it.
5. `task-cycle/test_gate_times.py` `TextTest`: renamed `test_script_and_the_modules_it_calls_start_no_program_but_the_gate`; it reads `gate_times.py`, `markdown_cell.py` and `command_line.py`, asserts the non-stdlib imports are exactly those two modules, and that the only program started anywhere is `gate_times.py: subprocess.Popen`. Seen failing: I appended `subprocess.run` to `markdown_cell.py` for a moment (failure: `markdown_cell.py: subprocess.run` extra), restored it.
6. `task-cycle/skill/correction.md:63-73` and `request_template.md` (kind 1 and the move-question row): the review of the fix or of the correction that asked comes before the slices not made; an answer "spec first" opens a design choice, the code the stop left is discarded as "Design and execution choice" gives, step 6, step 7, then every later step of that route; the row lists the full stages and says the spec way discards the code made so far.

Foundation entries (foundation step): row 1 written into WAY-363 (first sentence, one complies and one violates example, Rationale sentence, two ways in *Rejected* that the row's source keeps); marked `row 1`. Row 2 written as a comment at `cell` in `task-cycle/cycle_stages.py`; no entry. Part map: `process-audit` *Depends on* gains `elements-common`; `elements-common` sentence names the new module.
WAY-363 meaning in English: a reviewer reports each structure finding below the threshold (or in a product with no rule of size) and grades it Minor. In Polish: recenzent zgłasza każde ustalenie o budowie kodu poniżej progu (albo w produkcie bez reguły rozmiaru) i ocenia je jako Minor.

## Checks (command, exit code)

- `python -B -m unittest discover -s elements/common -p test_command_line.py`: first run before the code, exit 1 (6 failures, 1 error, assertions on `display` and `Parser` stubs); after: passes in `gate/run_tests.py elements/common`.
- `python -B gate/run_tests.py elements/common` 0; `elements/part-map` 0; `project-level` 0; `process-audit` 0; `product-guidelines` 0; `task-cycle` 0 (642 tests, 107 s) and `agent-instructions` 0 (both on the final head).
- A first `task-cycle` run, on the tree before `0fb25a46`, exit 1: 21 failures (`test_tracked_private_paths_check`, `test_tracked_files_private_paths`): `tracked_private_paths_check.py` imported `command_line` before the path was set. Fixed in `0fb25a46`; same command then exit 0.
- `python -B elements/common/foundation_check.py` 0 errors. ruff `check` and `format --check` with the pinned ruff of the main checkout: clean.
- Not run: the full gate (the handoff forbids it); no other directory touched.

## Own-work check

Requirement most likely unmet: "a merged function that prints text from input the script does not control keeps its behaviour on crafted input", and every script still starts. Check: `reports/author-probe.py` runs each of 13 scripts on the base and on the head with no argument, an unknown option with a newline and an escape character, and extra arguments, from another working directory, and compares exit code and output. First run: 3 differences (`tracked_private_paths_check.py` traceback). After `0fb25a46`: 0 differences in 39 cases. (Cases with no argument for `audit_count.py` and `remove_merged_worktrees.py` are skipped: they count real repositories and fetch. My first probe ran `audit_count.py` with no argument by mistake, about two minutes, and I stopped it; I checked the audit results directory of the locations file afterwards: no file written in the last 30 minutes.) `command_line.display` is tested directly on newline, CR+tab, ESC, U+2028, a lone surrogate, and Polish letters.
Walk: the change alters no behaviour a user sees in a running product (the scripts' output is identical, probe above; the rest is instruction text).

## Choices

- Home of the merge: `elements/common/command_line.py`, not `task-cycle/`. Reason: `elements-common` may not import `task-cycle` (part map), while `task-cycle`, `project-level` already depend on `elements-common`; `process-audit` needed one added dependency. Rejected: `task-cycle/markdown_cell.py` (a trust-boundary file about table cells; would pull `elements-common` into `task-cycle`) and a copy per part. Cost if wrong: a part-map line to revert and the imports to repoint.
- `Parser` takes the error class as its first argument (`Parser(GateError, prog=...)`). Rejected: a class factory per script (still 10 small definitions). Cost: `add_subparsers` would not work with it (none is used).
- The ten Parser classes and five display functions were identical in behaviour (only the error class differs); no drift found. The `gate_times.py` one had a docstring, others none. `plan_state.display` lacked type hints only.
- Not added to `audit-series-script-paths` (WAY-339): `command_line.py` writes nothing into the gate times. Consequence to see: changing `gate_times.py` and `cycle_stages.py` (the comment at `cell`) starts a new series of gate times and of the cost/remarks, and the audit gives this cycle's cost and gate-time measures as unknown. Settlement 2 requires the comment; item 3 requires the `gate_times.py` change.
- Test setup changes with their cause (the merge): `test_remove_merged_worktrees.py` copies `command_line.py` beside the copied script; `test_audit_count.py` copies it into its checkout. No expected value changed.
- Item 6, "what becomes of the code": I took the discard per the existing recovery "Design and execution choice" (also named in correction.md for a new open design choice). If the human prefers to keep the code and design the division on top of it, that sentence changes; cost low.
- Comments: kept to the rule `### Comments`; `# noqa: E402` kept bare. Functions that gained only a `Parser(` argument have no comments that break the rule (main of each reads clean).
- Settlement 1 `Rejected` additions are the two ways the row's source keeps; the third (graded as any other) was already there.

## Other places that state what changed

Searched (whitespace-agnostic, tracked files, records of cycles and Rationale left alone): `class Parser`, `def display`, `display = remarks_check.display`, `remarks_check.display/Parser`, `private_paths_check.display`, "markdown_cell", importer lists in descriptions, the structure-finding list ("no user after", "stopped being true", "growth of a function"), WAY-363 wording, "the slices not made", "a spec designs".
Changed: `gate_times.py` description (beside-files); `request_template.md` kind 1 line (stages "its variant names"); `record_form_check.py`, `tracked_private_paths_check.py`, five `process-audit` modules (display import); the comment at `import remarks_check` in `record_form_check.py` still says "the way of a wrong call", true because it takes `RemarksCheckError` from there.
Named, left: `task-cycle/test_cycle_measures.py:1915` comment (still true, `cycle_measures.py` does not import `command_line`); `product-guidelines/coding/settle.md:97` and `template.md:80` ("always Minor"): still true, grade unchanged; `task-cycle/change/SKILL.md:120`, `plan/SKILL.md:230`, WAY-365 list the ways of the move question without their costs: unchanged, the cost is in the request row only. `cycle_measures.py:78` "Standard library only, with markdown_cell.py beside it" still true.
Repeats: `sys.path.insert(0, ... / "elements" / "common")` is now a line in each importing script, the same idiom as the existing `task-cycle` inserts (needed for the part-map check to read it); not merged.

## Defects / Unread material / Searches not found or unclear

- Unread material: none beyond the allowed list; of `foundations/invariants.md` and `part_map.md` I read the entries named plus `tracked-file-private-paths` and the blocked-request ones; of decisions also WAY-339, WAY-365, WAY-405 (reach beyond the dispatch: WAY-339 for the audit-series question, WAY-365/405 for item 6), `elements/decisions/template.md` and the skill for the entry form, `change/walkthrough.md` top.
- Searches not found or unclear: the task says item 5's test is at "ok. linii 1042–1052"; it was found there. Item 6's PR #172 text I read with `gh pr view 172` (findings 2–5), since the task cites it as the source.

## Working copies

`.runs/author/base` (worktree of `f9f03314`) removed with `git worktree remove --force` and pruned. `.runs/author/` still holds scripts and test outputs (ignored, no worktree); kept probe at `reports/author-probe.py`.
