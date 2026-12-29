PASS b04e00879db1a134f701db991ebd534a6647af28

# Review of the whole change - full-run-in-ci

Range `9614d4fdd5249fff1970fb3b9b08330b78cdff22..b04e0087`, one commit, no plan and no slices.

## Critical

none

## Important

none

## Minor

1. `installation/install.py:222-224` (the same words in `installation/test_install.py`, `BLOCK`): two sentences of the block lost their subject or their condition. Within the task's scope; the task gives both sentences word for word.
   - "Where it gives no result within 30 minutes of the push" follows "No full run is required on the machine where the change is made." The nearest nouns for "it" are that full run and the machine, not the CI run. The author reworded "While it has none" in the same paragraph for this reason and left this one. "Where that CI run gives no result" would name it.
   - "No full run is required on the machine where the change is made." states no condition. An agent in a repository that has a CI file, merging locally without a request, reads it as covering its merge, which is the case the answer to question 3 protects. The first sentence of the paragraph ("and by you where it does not") gives the right rule, and so does WAY-16, so the text as a whole is not wrong. That is why this is Minor. "Then no full run is required ..." would tie it to the CI run.
   - Evidence: the printed output of `install.product_guidance()`, last paragraph.
2. `foundations/decisions.md:2972-2975`, WAY-16: "whoever makes the change runs the command", twice, does not say how it stands to WAY-160, whose binding sentence reads "no author, executor or reviewer runs it" and gives the run to the orchestrator. The *Scope* of WAY-16 names `task-cycle`, so in a product whose CI does not run on the request an author of a cycle can take the sentence for its own duty. Within the task's scope; the words follow rows 1 and 2 of *Settlements to record*. It is Minor because the outcome is the same (the cycle makes one full run where CI does not), WAY-160 is the special rule for the cycle, and the methods and handoffs of the cycle keep the run from an author. Adding that in a task cycle the orchestrator makes this run (WAY-160) would settle it. The author's report, choice 4, considers only the case of the blocked request.
   - Evidence: the two entries read side by side.

## Task coverage

- To do 1: texts 1 and 2 stand word for word. Text 3 also names the host that does not answer, as the orchestrator chose after the answer to question 1 and WAY-160. The rest of the paragraph is unchanged but for "While this repository has no CI file", which replaces "While it has none"; it is needed, since "it" would now mean the CI run.
- To do 2: the row `AGENTS.md` of `installation/README.md` states the CI run as the full run, no local run required, and both cases in which the agent runs the tests.
- To do 3: `BLOCK`, `SENTENCE` and the fragments follow the new text. The changed expected values have their cause in the requirement, and no assertion is weakened.
- To do 4 and rows 1 and 2 of *Settlements to record*: WAY-16 has the separate paragraph. *Rejected* takes the ways kept under questions 1 and 3 and invents none.
- Changed invariant tests: none. The changed test that holds sentences of WAY-16 is `InstallTest.test_guidance_names_no_commit_and_covers_the_product_rules`.
- Search for other places repeated ("before a merge", "every merge request", "nothing but you", "full run", "full suite", "run the gate", "all tests", `WAY-16`): no place contradicts the change. `task-cycle/skill/SKILL.md` step 10, `task-cycle/skill/correction.md`, `agent-instructions/README.md` and the README section "Run the one command in CI" agree with it.
- Trust boundary `installation/install.py`: the diff changes only string literals in `product_guidance`, which takes no argument and reads no input. No path, link or marker handling changed. The tests of crafted links and of existing blocks passed in the `installation` run. No crafted input of my own was made, since nothing new reads input.
- Reserved choice: none taken. Irreversible operation: none.
- Structure: `installation/install.py` 857 to 864 lines, no function or file over a threshold; no repeated or unused code left by the change.
- Author's own-work check: it fits the weakest point, the wording of the block, and reports truthfully that text 3 differs.

## Declined to judge

- `installation/test_styleguide_installation.py:176`: the "earlier" block that the test builds is a mixture of old and new text and no block an earlier pin wrote. It was so before the change, and the test needs only a block that differs.

## Parts neither checked nor named:

none. The three sentences of the new paragraph of WAY-16 are held by the lines `decision:` on the test named above; the probe below shows that the test fails when each part probed leaves the block.

## Checks the product gives this review:

From `guidelines/testing.md`, `guidelines/coding.md`, `guidelines/coding-repository-changer.md` and `guidelines/prose.md`:

- Level of the test, source of each expected value, test inputs written out, change of an existing test, behaviour and not implementation: run by reading. Expected texts are written out and come from the task document and WAY-160. The exact wording is what the task requires.
- Trust boundaries: run, as above.
- Linter, formatter and size: run, exit 0.
- Comments: run by reading; the change adds only lines `decision:`.
- A changed script's description, and a field missing from a file a script reads: run by reading; the change reaches neither.
- Prose rules on new and altered sentences: run by reading; finding 1 is the result. Dash search over the added lines of the range: no hit.

## Checks

- `git rev-parse HEAD`: `b04e00879db1a134f701db991ebd534a6647af28`, the head given.
- `python -B gate/run_tests.py installation` in a worktree of the head: exit 0, 74 tests, 471 s.
- `python -B review-whole-probe.py` (kept as `reports/review-whole-probe.py`, run from the root of a worktree of the head): the guidance test passes on the unchanged code and fails on each of five mutations: CI half of the first sentence dropped, no local run required dropped, the report of no result dropped, 30 minutes changed to 60, the host dropped.
- `python -B -m unittest discover -s agent-instructions -p "test_size_invariant.py"` on the head: OK, 4 tests. The base was not run, since the head names nothing.
- `python -B -m unittest discover -s agent-instructions -p "test_[lf]*_invariant.py"` on the head: OK, 5 tests.
- `python -B instruction-files/check_instructions.py` in the reviewed worktree: exit 0, 0 errors, 0 warnings.
- `python -B elements/common/foundation_check.py`: exit 0, 0 errors.
- `python -B task-cycle/change_file_sizes.py` on the range: 5 files changed, +38 lines.
- Not run: the full run of the tests, which the handoff leaves to CI.
- No command ran longer than 15 minutes.

## Reaches beyond the dispatch

none beyond my own selection.

## Working copies

`.runs/review-whole/head` and `.runs/review-whole/mut` (worktrees of the head), with the decision index, a log and the probe beside them in `.runs/review-whole/`. All removed, the directory too.

## Unread material:

Of the 113 decisions of the index of my selection (24 in full, 89 by heading) I read 8 whole: WAY-12, WAY-16, WAY-25, WAY-160, WAY-385, WAY-418, WAY-419, WAY-428. Decisions that bear on the change and stayed unread as whole entries: WAY-05, WAY-34 and WAY-430 to WAY-434 (binding sentences read in the index), WAY-33, WAY-114, WAY-134 and WAY-392 (by heading or by mention only). Guideline files not read whole: none.

## Searches not found or unclear:

none
