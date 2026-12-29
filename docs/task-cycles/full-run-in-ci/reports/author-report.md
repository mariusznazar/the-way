# Author report - full-run-in-ci

**Status:** done

## Files and commits

Commit `b04e0087` "Say in a product's guidance that the CI run is the full run before a merge".

| File | Added | Removed |
|---|---|---|
| `installation/install.py` | 14 | 7 |
| `installation/README.md` | 1 | 1 |
| `installation/test_install.py` | 24 | 8 |
| `installation/test_styleguide_installation.py` | 2 | 2 |
| `foundations/decisions.md` | 17 | 2 |

## Foundation entries

**WAY-16**, new binding paragraph, with *Rationale* and *Rejected* extended. No pair of examples, *Verification* unchanged: the three `decision:` lines on `test_guidance_names_no_commit_and_covers_the_product_rules` hold the three sentences.

- `row 1` - en: Where CI runs on a merge request, its run is the full run before the merge and no local full run is required; where it does not run, the one who makes the change runs the command.
  pl: Gdzie CI uruchamia się na prośbie o scalenie, jego przebieg jest pełnym przebiegiem przed scaleniem i lokalnego nikt nie wymaga; gdzie się nie uruchamia, testy puszcza ten, kto robi zmianę.
- `row 2` - en: Where CI gives no result within 30 minutes of the push, the one who makes the change runs the command and says that CI gave no result.
  pl: Gdzie CI nie daje wyniku w 30 minut od wypchnięcia, pełny przebieg robi ten, kto robi zmianę, i mówi, że CI nie dało wyniku.

## Checks

- Test written first: `python -B gate/run_tests.py installation` with the new expected texts and the old code: exit 1, 74 tests, 8 failures (6 in `test_install.py`, 2 in `test_styleguide_installation.py`), all on the guidance block or its sentence.
- `python -B gate/run_tests.py installation`: exit 0, 74 tests, 379 s.
- `python -B gate/run_tests.py elements/common`: exit 0, 329 tests, 137 s.
- `python -B gate/run_tests.py agent-instructions` (linter, formatter, size): exit 0, 53 tests.
- `python -B gate/run_tests.py instruction-files`: exit 0, 122 tests, 5 skipped.
- `python -B gate/run_tests.py product-guidelines`: exit 0, 14 tests.
- `python -B elements/common/foundation_check.py` after `git add`: exit 0, 0 errors.
- Dash search of `guidelines/prose.md` on the staged diff: three new dashes in `decisions.md`, replaced with hyphens before the commit.
- After the `installation` run, only the quotation in one `decision:` comment of `test_install.py` and `decisions.md` changed. `elements/common` and the foundation check ran after that change.
- Not run: the full run (the handoff leaves it to CI), and the other test directories, which the change neither touches nor feeds (the `task-cycle` tests that name `foundations/decisions.md` use their own fixtures).
- Mismatch with the handoff: the runner takes one directory per call and `--jobs` changes nothing with a directory, so the directories ran one after another in one background command, without `--jobs 2`.

## Own-work check

Requirement: the three texts of To do 1 stand in the block word for word. Check: each fenced text of the task document searched as a substring of `install.product_guidance()`. Texts 1 and 2: found. Text 3: not found, as expected, because of the added clause on the host (choice 1).

## Walk

the-way has no walk; the change alters no script that reads records.

## Choices

1. Third text of the block reads "because it did not start, waits in a queue, has not ended or the host does not answer" (the orchestrator's choice in the handoff).
2. Changed beyond the three texts: "While it has none, nothing but you runs the tests..." is now "While this repository has no CI file, ...". After the inserted sentences, "it" read as the CI run of the sentence before. Way rejected: leave the sentence. Cost if wrong: one sentence of the block and of the two expected texts differs from "the rest stays".
3. WAY-16 says "Where CI does not run for a merge", not "on a merge request", so a local merge with no request is covered (answer to question 3). It does not say "on the last commit pushed", which the block says and row 1 does not. Cost if wrong: an agent reading only WAY-16 might count a run on an older head.
4. WAY-16 says "no full run before the merge is required on the machine". I read WAY-160's own run for a request left blocked for unfinished code as no collision, since that request is not about to be merged, so no precedence is recorded.
5. `decision:` lines rather than naming the new paragraph in *Verification* as unchecked. Way rejected: the unchecked part, because the test fails when the block stops saying the rule. Cost if wrong: the test holds what agents are told, not what they do.
6. *Rejected* takes the ways the task keeps under questions 1 and 3. "Tylko blok" (question 2) is left out as a way of where a rule is recorded. The added *Rationale* sentences are my wording from the task's *Need* and answers.

## Observation

In the block, "No full run is required on the machine where the change is made." (task text, word for word) has no condition of its own. It takes its condition from the sentences before it. A repository with a CI file and a local merge without a request is covered by the first sentence of the paragraph ("by you where it does not").

## Reaches beyond the dispatch

- `elements/decisions/skill/SKILL.md`, `read.md`, `decide_entry.md`, `elements/decisions/template.md`: the foundation step leads there.
- WAY-385: whether `installation/install.py` (864 lines, `product_guidance` 56) stands over a threshold; it does not.
- Search for decisions and invariants that derive from WAY-16, since its binding sentences changed: none needs an edit (WAY-160 read, consistent; the others concern the one command itself, seen by their *Relations* lines and not read whole).

## Working copies

`.runs/author/` held edit scripts and logs of test runs, no copy of the repository. All removed, the directory too.

## Other places that state what changed

Searched with `rg -U` over tracked files: "before a merge", "before merging", "every merge request", "nothing but you", "full run|gate|suite", "run every test", "przed scaleniem", "tests before a merge", "run the tests", "CI runs the command"; and `WAY-16`.

- Changed: `installation/install.py` (`product_guidance`), `installation/README.md` row `AGENTS.md`, the expected texts in `installation/test_install.py` and `installation/test_styleguide_installation.py`, WAY-16.
- Read and left, consistent with the change: `agent-instructions/README.md` section "Check the change", `task-cycle/skill/SKILL.md` step 10, `installation/README.md` section "Run the one command in CI", WAY-160.
- Left as records of the old state or of rejected ways: *Rejected* of WAY-16 ("saying only to run the tests before a merge"); the earlier-pin sentence in `test_styleguide_installation.py`.

## Unread material

None of the entries or guideline files the handoff names. Not read whole, against section 1 of the method: the changed files `installation/install.py`, `installation/README.md`, `installation/test_install.py`, `installation/test_styleguide_installation.py` and `foundations/decisions.md` were read in the passages around the change and found by search. `elements/common/way_of_working.md` was read only in matched lines and `elements/common/rules.md` not at all.

## Searches not found or unclear

- The handoff says the docstring of `gate/run_tests.py` tells how to name directories for one batched run with `--jobs 2`; it takes one `DIRECTORY` only.
