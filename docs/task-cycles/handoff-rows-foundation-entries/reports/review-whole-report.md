PASS 25eca06ec2a8a1c1152e9d9fcbe4c9d012db59ce

# Review of the whole change, `52807c1d..25eca06e`

One-author change, no plan, so no finding carries a slice.

## Findings

### Critical

none

### Important

none

### Minor

**m-1. The head of the script promises a warning for dashes that the code does not give.**
`task-cycle/handoff_rows_check.py:53-54` says that a line which "has nothing after its words but spaces and dashes" is warned of. The test at line 381, `after.strip(" —")`, removes only spaces and the em dash. A line that ends in ` -`, ` –` or ` ---` after its words gets no warning. Why it matters: the description is the contract the tests take their expected values from (WAY-394), and an orchestrator who types a hyphen and stops gets silence. The task asks for the warning only where nothing follows the words, so the requirement itself is met. Evidence: `reports/review-whole-probe.py`, cases `trailing -`, `trailing –`, `trailing ---`: exit 0 and no output; `trailing —` warns. Repair: strip the hyphen and the en dash too, or say "em dashes" in the head. Within the task.

**m-2. A second block that stands after a line of text is not found, and `--fix` writes a duplicate.**
`task-cycle/handoff_rows_check.py:293-302` (`blocks_under`) looks for the second marker only right where the first block ends. Where the orchestrator puts a line such as `Current ranges: a.py:1-9.` between the two blocks, a complete second block counts as absent: the run exits 1 and prints its lines as missing, and `--fix` writes a second copy, with no identifier, above the text, leaving the filled one below. Why it matters: the handoff then carries the row twice, once without its identifier. `planning.md` asks for current ranges "beside the copied section", and the tests allow such text under the first block. It is Minor because the script writes the blocks together, the case needs a hand edit between them, and it is loud: exit 1, then a warning on the new line. The head says neither that the blocks must stand together nor what happens otherwise. Evidence: the two cases `text between blocks` of `reports/review-whole-probe.py`. Within the task.

**m-3. Three behaviours of the script can break with every test green.**
`task-cycle/test_handoff_rows_check.py`. Each of these changes to the script left all 57 tests passing: a line under one marker that names the other table counts for its row (`found["table"] != table` removed, script line 310); the guard after a leading identifier is dropped, so `D-416-x` gives `D-416` (`(?![\w-])`, line 110); a first block standing under the second is no longer read, though the author's report says "either order is read" (line 299). The first bears on the point of the change, that the two numberings stay apart, but needs a line with the right words under the wrong marker. Evidence: `reports/review-whole-mutations.py`, results `table not compared -> OK`, `id tail guard gone -> OK`, `second-only order -> OK`; the other seven mutations fail. Within the task; broader coverage.

**m-4. The command of the script is broken over two lines inside its code span.**
`task-cycle/skill/planning.md:55-56` now splits `python -B` from `task-cycle/handoff_rows_check.py HANDOFF TASK PLAN`; the base kept the command on one line. A copy from the file takes a line break into the command, and a search for `python -B task-cycle/handoff_rows_check.py` misses the place. The same happens to `no entry` at lines 62-63. Rendered text is unaffected. Within the task.

### Out of scope

none

## The change against the task

| Item | Met by |
|---|---|
| To do 1 | second block, required and written by `--fix`, also for a row whose *From* names no settlement; tests and probe |
| To do 2 | identifier appended for `D-416 …`, `1. D-213 …`, `(1) D-130, whole`; none for other openings; test over eight cells. A cell that opens with Markdown marks, `**D-5**` or a backtick, gets none and is warned of, which the item leaves to the orchestrator |
| To do 3 | new line form; opening line of the first block unchanged |
| To do 4 | warning for both blocks, also after `--fix`, naming handoff line, table and row and what to write; exit code unchanged; see m-1 for the wording of the head |
| To do 5 | head and tests changed together |
| To do 6, 9 | `task-cycle/skill/planning.md` |
| To do 7 | `task-cycle/skill/foundation_step.md`; the earlier mark stays |
| To do 8 | `task-cycle/change/SKILL.md`, in the words of the task's draft |
| Row the plan lacks: warning only | existing tests, unchanged in outcome |
| Second run after `--fix`: exit 0, nothing written | five tests compare the bytes |
| Settlements 1, 2 | WAY-429 |
| Settlements 3, 4 | the three skill files |

- **WAY-429 as a new decision.** The task's *Questions carried to cycle* and the third paragraph of WAY-05 send the part there when it does not fit WAY-148. I compared the removed text with the head sentence by sentence: every binding sentence, reason and rejected way moved word for word, except the sentences the task changes. The ways not chosen of questions 1 and 3 stand in its *Rejected*. Its sentences say what the script does. No part of a sentence lost its test or its pair of examples (WAY-419).
- **Changed tests.** The expected values changed for the causes the task gives. The second-run assertion moved from "empty output" to exit code and unchanged bytes, because a line without an identifier is now warned of; the acceptance criterion asks for exactly that. No invariant test was changed.
- **Missing field (WAY-344).** The plan without the column `Entry` ends with exit 2 and names file and column, with a test; the other fields of the plan keep theirs.
- **Code made for a test, reserved choice, trust boundary, operation that cannot be undone:** none found. The part map names no trust boundary in the changed files.
- **Structure.** The script grew from 348 to 441 lines, below 1200; no function is over 110 lines in the base or in the head. No code is left without a user.
- **Own-work check of the author.** It names the second-run criterion, which fits the riskiest part, and comparing bytes would catch it unmet. I did not repeat it on the product's records; the tests and my probe cover the same property.
- **Walk of the author.** It rightly judges that the command's output changes; the cases follow from the task, and each unchecked one has a reason.
- **Other places that state what changed.** I repeated the search by `handoff_rows_check`, `row <n>`, `fits by ranges`, `Every file you change`, `slice's handoff` and by reading `plan/SKILL.md`, `change/slice.md` and `request_template.md` at the hits. No place still says the old thing.

## Declined to judge

- A row range as large as `rows 1-999999999` after `Foundation entries` is walked number by number: the base does the same, and the handoff is the cycle's own file.
- A line whose text continues the row's last word counts for the row, since only the beginning is compared: behaviour of the base that the task does not touch.

## Checks

| Command | Exit | Result |
|---|---|---|
| `python -B -m unittest discover -s task-cycle -p test_handoff_rows_check.py` | 0 | 57 tests |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `python -B instruction-files/check_instructions.py` | 0 | 0 error, 0 warn |
| `ruff.exe check task-cycle`; `ruff.exe format --check task-cycle` (pinned) | 0; 0 | clean |
| `python -B task-cycle/change_file_sizes.py 52807c1d 25eca06e` | not read apart | sizes above |
| `python -B -m unittest discover -s agent-instructions -p test_size_invariant.py`, in worktrees of base and head | not read apart | `OK`, 4 tests in each; no expected-failure mark |
| `python -B gate/run_tests.py agent-instructions` | not read apart | `OK`, 53 tests |
| `python -B -m unittest discover -s elements/common -p test_foundation_check.py` | not read apart | `OK`, 236 tests, 281 s |
| `python -B -m unittest discover -s task-cycle -p "test_tracked*"` | not read apart | `OK`, 22 tests |
| `python -B reports/review-whole-probe.py <directory> task-cycle/handoff_rows_check.py` | 0 | m-1, m-2 |
| `python -B reports/review-whole-mutations.py <worktree of the head>` | not read apart | 7 of 10 mutations caught; m-3. A first run stopped on a decoding error of my own script, which I corrected |

"Not read apart" means the command ran in a chain or a pipe, so I read its printed result and not its exit code.

Not run: the whole gate, which the handoff leaves to CI, and the whole `task-cycle` directory, for which the author reports a pass before its last rewording of WAY-429. No check ran longer than 15 minutes.

## Reaches beyond the dispatch

The dispatch leaves the selection to me. Beyond it: the base version of the script, to tell old behaviour from new; passages of `task-cycle/plan/SKILL.md`, `task-cycle/change/slice.md` and `task-cycle/skill/foundation_step.md`, for what they say of the rows and ranges.

## Working copies

In `.runs/review-whole/`: worktrees `head` and `base`, the decision index, the probe and the mutation script. All removed, `git worktree prune` run. The two scripts are kept as `reports/review-whole-probe.py` and `reports/review-whole-mutations.py`.

## Unread material

10 decisions read whole, of 137 in the index (43 listed in full, 94 by heading): WAY-05, WAY-12, WAY-148, WAY-150, WAY-344, WAY-385, WAY-394, WAY-419, WAY-424, WAY-429. Bearing on the change and known only from the index or from the methods that cite them: WAY-19, WAY-22, WAY-420, WAY-428 (binding sentences), WAY-33, WAY-134, WAY-263, WAY-363, WAY-364, WAY-392 (heading). Guideline files `coding.md`, `coding-check.md` and `testing.md` read whole. Of the invariants, those naming `task-cycle` or `every` were read except `root-claude-md-import`, of which I read the heading only. Of the part map I read the entry `task-cycle`, and of the glossary the entry `slice`. `elements/decisions/template.md` was not read.

## Searches not found or unclear

none
