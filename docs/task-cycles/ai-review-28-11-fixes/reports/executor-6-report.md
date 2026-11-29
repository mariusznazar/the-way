# Executor 6 report — slice 6, the check of the form of the record's rounds

**Status:** done

## Commits (range starts at 392f02f0)

- `8ee14923` Name process-audit in the dependencies of task-cycle (`foundations/part_map.md`, +2 -1; the message names its source, the task's *To do* 5 and its answer on the record of the rounds)
- `c837d161` Add the check of the form of the record's rounds (`task-cycle/record_form_check.py` +108, `task-cycle/test_record_form_check.py` +208)
- `b2434c4c` Run the check of the form of the rounds beside the remarks check (`task-cycle/skill/SKILL.md` +41 -13, `task-cycle/skill/request_template.md` +8 -5, `task-cycle/record_template.md` +1 -1)

## Checks (command, exit code)

| Command | Exit |
|---|---|
| `python -B -m unittest discover -s task-cycle -p "test_record_form_check.py"` (23 tests) | 0 |
| `python -B gate/run_tests.py elements/part-map` (40 tests) | 0 |
| `python -B gate/run_tests.py task-cycle` (612 tests, 2 skipped on Windows) | 0 — run before the formatting fix of the test file below; not rerun |
| `python -B gate/run_tests.py process-audit` (349 tests) | 0 |
| `python -B gate/run_tests.py agent-instructions` | first run 1, then 0 (see below) |
| `python -B gate/run_tests.py product-guidelines` (14 tests) | 0 |
| `python -B elements/common/foundation_check.py` | 0 (`0 errors`), run again after the fix |

The first run of `agent-instructions` failed in `test_linter_invariant.Formatter.test_every_python_file_of_the_parts_stands_as_the_formatter_leaves_it`: the formatter wanted `FINDINGS_YES` of `task-cycle/test_record_form_check.py` wrapped in parentheses. I wrapped it, staged, and the rerun gave exit 0; the unit run of the test file (exit 0), `elements/part-map` (exit 0) and the foundation check (exit 0) were run again after it. The `task-cycle` gate ran before this layout-only change and was not rerun.

## The failing tests on the new tests' base

The new tests failed first, for the expected reason. On the slice's base the module `record_form_check` does not exist, so the file stops on the import. To see the assertions fail, I ran the test file against a stub `record_form_check.py` (`main` returns 0 and writes nothing) in `.runs/executor-6/stub/`: 19 failures and 1 error (the error is `test_an_item_in_its_form_gives_exit_zero` indexing the empty output of the stub; the three tests that expect exit 0 for an item in form otherwise pass on the stub, as they should). Then the real script: 23 tests, OK.

The invariant `cross-part-imports` seen failing once: with `foundations/part_map.md` at the base and the new script in the tree, `python -B gate/run_tests.py elements/part-map` exits 1 with `('task-cycle/record_form_check.py', 'process-audit/record_items.py', 'task-cycle', 'process-audit')`; with the map change it exits 0 (above).

No test failed for me that also fails on the base; nothing to measure on the base besides the above.

## What I made

- `task-cycle/record_form_check.py RECORD`: reads `cycle.md` (`remarks_check.read`, `split_lines`, `fenced_flags`), calls `record_items.read_rounds`. Reader gives no sub-items: one line `<cycle.md path>: <reason>`, exit 1 (a missing item is that case). Otherwise each sub-item of the form `findings` with no mark is listed with the reason `read_contradiction` gives, followed by its file in parentheses. Exit 0 otherwise (a spec round needs no mark). Exit 2 with `Error: ...` for a wrong call (`remarks_check.Parser`), a RECORD with no `cycle.md` (message names `cycle.md`, WAY-344) or a `cycle.md` that is not UTF-8. Imports `record_items` through `sys.path` as `audit_count.py` does `remarks_check`. Docstring gives the run and each exit code. The last line is `checked: ...`.
- `task-cycle/test_record_form_check.py` (files test, 23 tests): the cases of the Goal (item in form; `see the sub-items`; `none` with sub-items; text beside the sub-items; sub-item in no form; findings file twice; `findings` with no mark; spec round with no mark gives 0; no item gives 1; no `cycle.md` gives 2), plus a spec round with a mark, a spec file and a findings sub-item naming one file, an unmarked sub-item beside a `yes` round, a code-fenced item, the item twice, a missing directory, a wrong call, a non-UTF-8 file, a 100000-character crafted line, and one run as a process.
- `task-cycle/skill/SKILL.md`: "The process remarks check" gains the paragraph "The check of the form of the rounds" (command, exit codes, fix until 0, record last run) and its "A listing you hold wrong" now covers a reason of this script (WAY-295, row 4); the step that runs the remarks check before the description names the form check; "The record before it is committed" steps 1, 6 and 7 run it and record its last run (four checks on the copy); the intro sentence says the two checks run twice.
- `task-cycle/skill/request_template.md`: item 10, the *Checks* paragraph and the variants row take the form check's listing beside the remarks check's.
- `task-cycle/record_template.md`: the orchestrator's sub-item under *Process remarks on the-way* names `task-cycle/record_form_check.py` beside `task-cycle/remarks_check.py`.
- `foundations/part_map.md`: `process-audit` in the *Depends on* of `task-cycle`.

## Own-work check

Requirement most likely not met: "a `findings` sub-item with no mark gives exit 1 with the reason `read_contradiction` gives for it", since `read_contradiction` also reads the item *Discarded attempt* and returns `yes` when another round says `yes`, while the script must check no other item. Check: tests `test_a_findings_sub_item_with_no_mark_is_listed_beside_a_round_marked_yes` and `test_no_other_item_is_checked` (a record with no *Discarded attempt* and an in-form item gives 0); both pass. Real original records in the main checkout's `.runs/task-cycles/` (3 of an earlier form): exit 1 with the reader's "names no findings file" reason, 1 with no `cycle.md` exit 2. No committed record in this worktree to run on.

## Choices

- The reason for an unmarked `findings` sub-item is obtained by calling `read_contradiction` on a synthetic record that holds only that sub-item and `- Discarded attempt: none` (`unmarked_reason`). Rejected: calling it on the whole record — its answer then depends on the item *Discarded attempt*, which the script must not check, and on a `yes` in another round; copying the reason's words into the script — a second copy that drifts from the reader. Cost if wrong: if `read_contradiction` is reworded to give another reason for that case, the script follows it; if it stops giving a reason there, the script's fallback sentence stands.
- Output on exit 1 is one line per reason, `<cycle.md path>: <reason>`, with the sub-item's file in parentheses after an unmarked-sub-item reason; the plan fixes no output form. Cost if wrong: a change of the line in the script and its tests.
- Tests pin a distinctive part of the reader's reasons, not the whole sentence (testing guidelines: wording of a message not pinned).
- The test checks `cycle.md: ` in the listed line rather than the full path: the script prints the path with `/` and the test's temporary directory has `\` on Windows.
- Step 6 of "The record before it is committed": the form check runs on the copy and a reason there means the copy's item was changed by the cleaning; the text says to make it read as the original's.

## Reaches beyond the dispatch

none beyond the *Read* list, except: the lines of `task-cycle/skill/SKILL.md` 205-225 and 695-715 (the places that mention running the remarks check, found by a search for `remarks_check`/`remarks check`) to put the form check beside it.

## Unread material

- `foundations/decisions.md` WAY-44 (2635-2691), WAY-294 (8258-8318), WAY-287 (8013-8143): not read; `elements/part-map/template.md:88-125` and WAY-295 gave the part-map rule and the way out.
- `foundations/glossary.md:37-41`, `foundations/decisions.md` WAY-385 beyond the thresholds, WAY-386 (read whole), `elements/part-map/template.md` outside lines 80-130: not read beyond what is named.
- `.runs/.../task.md` lines and plan rows: read from the copy in the handoff only (as the handoff gives).
- `process-audit/record_items.py`, `task-cycle/remarks_check.py`, `task-cycle/tracked_private_paths_check.py`, the guideline files, WAY-337, WAY-344, WAY-394, WAY-404: read whole.

## Searches not found or unclear

- The record template's form for a `findings` sub-item says the mark is `yes | no`; the reader gives the unmarked-case reason only through `read_contradiction`, which also reads the item *Discarded attempt* — unclear whether the plan meant the reason to come from there as I did (see Choices); the plan says "the reason `read_contradiction` gives for it".
- `task-cycle/skill/SKILL.md` step 4 of "The record before it is committed" and the intro of the section name "the three checks" elsewhere: I changed steps 6 and 7 to four; I did not search the whole file for another place that counts the checks.

## Working copies

`.runs/executor-6/` of the worktree held the stub directory, the stub test copy and output files; removed by its full path (`rm -rf`); `.runs/` now holds only `task-cycles/`. No remainder.
