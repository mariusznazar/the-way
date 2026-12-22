FAIL 1c8a770d7c7751c0d66c48950911bc4e9587a967

# Review of the whole change: slim-cycle-instructions

Range `49639a42..1c8a770d`. One author, no plan, so no finding comes from a slice.

## Critical

none

## Important

### 1. `remarks_check.py --apply` misses an item whose words stand in the opening line of the remarks, and a second run then changes the record

- **Place:** `task-cycle/remarks_check.py:445-452` (`check` takes the whole block, its opening line and its `none` included, as the remarks) with `:374-376` (`missing_items` asks `item not in remarks`).
- **What is wrong:** the text searched for the items includes `Process remarks on the-way: none`. An item that is a part of that line counts as held, although no remark holds it. Two results:
  - A report gives `no` (or `one`) and another item, and the record reads `none`. The first `--apply` exits 0, adds the other item, removes `none` and leaves `no` out. The second run on the same record adds `no` and changes the file.
  - A report gives `the-way`. No run ever adds it, and the script exits 0 with "0 added".
- **Why it matters:** WAY-294, which this change writes, says that "a second run on the same record adds nothing" and that the script "adds everything it takes for an item". The task's acceptance criterion says the same of the second run. The skill now tells the orchestrator to run `--apply` once and no longer to repeat until nothing is listed, so an item missed in the first run is not noticed there. The check on the cleaned copy then lists it, and step 6 of "The record before it is committed" explains such an item as different wording in the copy and forbids adding it. The reach is narrow, since only very short items are hit; the grade follows from the departure from the entry (WAY-263).
- **The tests do not show it.** The author's report says that the first run of the new tests failed 7 times because "my inputs used the item "one", which stands inside "none"; inputs changed, not the script". That was this fault. `test_a_second_run_changes_nothing` starts from `none` but holds no such item.
- **Evidence:** `reports/review-whole-probe.py`, run from the worktree's root as `python -B .runs/task-cycles/slim-cycle-instructions/reports/review-whole-probe.py`. It prints, for `["no", "the route is unclear"]`, "1 added" in the first run and "1 added" again in the second. A random trial of 4000 records found 24 whose second run changed the file; 2000 records with the item `one` taken out of the inputs found none.
- **A way to fix it:** leave the opening words of the item and a lone `none` out of the text that is searched, and add a test with such an item.

Contradiction: yes — WAY-294 (also row 2 and row 4 of *Settlements to record*)

## Minor

### 2. Two texts still say that every request over the threshold asks for the review of the foundation

- **Place:** `README.md:142-143`, "A request's description reminds the human of it once the merges since the last review reach the threshold of the task cycle's reminder script"; `foundation-review/SKILL.md:25-27`, "A request's description asks for this review once the main branch holds as many merges since the last review tag as the threshold ... gives (WAY-300)".
- **What is wrong:** since this change a request says nothing while an open line of the review stands in the backlog. Both sentences give the count as the only condition. The author's search used "reminder" and changed another sentence of `foundation-review/SKILL.md`, but not these two.
- **Why it matters:** a reader who sees no reminder takes it that the threshold is not reached. Within the task (*To do* 4, WAY-420).

## Requirements checked and met

- *To do* 1: the list and the base run are gone from step 2, step 4, step 10, the record template, the request template, `reserved_return.md` and WAY-160. The run of the failing checks on `git merge-base HEAD origin/<target branch>` stands in step 10 and is used by steps 2 and 12.
- *To do* 2: `record_form_check.py`, its tests and every mention are gone. The form of *Review rounds* is unchanged.
- *To do* 3: met save finding 1. Existing lines, line ends and the byte order mark stay; an unreadable report leaves `cycle.md` as it was; without `--apply` nothing is written.
- *To do* 4: met in the skill, the template and WAY-300, save finding 2.
- *To do* 5: I compared the five merged rules with the base texts. Each difference listed in the task's *Context* survives. I found no lost rule. The author's list of differences agrees with what I found.
- Number 10 of the kinds of items stays a gap, and the text says so.
- Settlement rows 1, 3, 5, 6 and 7 are met. Rows 2 and 4 are met save finding 1. WAY-295 stands in the list of withdrawn identifiers.
- The part map drops `process-audit` from `task-cycle` rightly: commit `8ee14923` added it only for the deleted script.
- **Changed invariant test:** `project-level/test_blocked_request_line.py`, of `blocked-request-wording`, now reads one file in place of two. The invariant's sentence changed with it, as the task allows.
- Own-work check: "merging loses no sentence" fits a weak point of the change, and it did catch one loss. It could not catch finding 1.
- No walk was made, and the author's judgment that no user of a running product sees a change is right.
- No reserved choice is taken. No code exists only to make a test pass.
- Structure: `remarks_check.py` grew from 403 to 518 lines. The test of the size rule passes on the head, so no function or file stands over a threshold there.

## Declined to judge

none

## Checks

| Command or method | Result |
|---|---|
| `python -B task-cycle/change_file_sizes.py 49639a42 1c8a770d` | exit 0, 18 files, -190 lines |
| sum of the `.md` sizes of `task-cycle/` from `git ls-tree -r -l` | 289 969 before, 276 289 after, as the author reports |
| `python -B -m unittest discover -s task-cycle -p test_remarks_check.py` | 76 tests, OK |
| `python -B project-level/test_blocked_request_line.py` | 3 tests, OK |
| `python -B elements/common/foundation_check.py` | 0 errors |
| `python -B instruction-files/check_instructions.py` | 0 error, 0 warn, 6 info |
| `python -B agent-instructions/test_size_invariant.py` on the head | 4 tests, OK; not run on the base, since the head names nothing |
| `test_tracked_files_private_paths.py`, `test_private_paths_check.py`, `test_record_items.py`, `test_record_reading.py`, `test_plan_state_invariant.py`, each run by its path | OK each |
| `python -B gate/run_tests.py elements/part-map` | 40 tests in 52.142s, OK |
| the probe and the random trial of finding 1 | the fault shows |
| the dash search of `guidelines/prose.md` on the added lines | dashes only in *Rationale*, *Rejected* and table rows whose form or old text holds them |

Most of these commands ran through a pipe, so I read their result from the printed summary and not from an exit code.

Not run: the whole gate, as the handoff orders; `ruff`, which I did not install, so the author's two runs stand alone; the author's comparison of the audit over the whole history, which I did not repeat. For the last I read that the functions the audit imports are unchanged in the diff, and the audit's reader tests above pass.

No check command ran longer than 15 minutes.

## Reaches beyond the dispatch

- The appendix with the full quotes: the summary table of the task cycle and the passage on CI with no result, for *To do* 5.
- `project-level/plan_state.py`: how it reads *Request URL and status*, for row 7.
- Commit `8ee14923`: why the part map named `process-audit`.
- `git grep` over the repository outside `docs/` for the old names and for the words of the changed rules, to repeat the author's search.

## Working copies

`.runs/review-whole/` of the worktree held the index of decisions and the script of the random trial. It is removed. The random trial also made its records in the system's temporary directory, against the handoff's rule; Python removed each one as it went. The probe stays in `reports/` as evidence.

## Unread material

8 decisions read whole: WAY-34, WAY-160, WAY-260, WAY-261, WAY-287, WAY-294, WAY-300 and WAY-405. The index of the selection lists 46 decisions in full and 132 by heading, and I read it whole.

- Read without their *Rejected*: WAY-05, WAY-162, WAY-269, WAY-309, WAY-337, WAY-344, WAY-365, WAY-404, WAY-410, WAY-419. Read without *Rationale* and *Rejected*: WAY-339, WAY-350, WAY-435.
- Of the other invariants of `task-cycle` and of every part, I read the sentences and not the whole entries.
- Of the kind files of the coding guidelines I read `coding-check.md`; the coding, testing and prose guidelines whole.
- Of the glossary I read the entries `gate`, `dependency of a part` and `reserved choice`.
- No decision that bears on the change is known to me only by its heading.

## Searches not found or unclear

- The task names the five repeated rules in the appendix as Z4, Z20, Z21, Z22 and Z23. The appendix has no Z20 to Z23, and its entries named Z4 concern other matters. I found the same material there under D1 to D5 of its table of the task cycle.
