PASS 26756f33f7c30b71418169fd71e83989bb8e925b

# Review of the whole change — ai-review-28-11-fixes

Range `6ed3cb36..26756f33` (12 commits: the foundation entries `c6066e61` and slices 1 to 8);
`git rev-parse HEAD` in the worktree `the worktree's root` is
`26756f33f7c30b71418169fd71e83989bb8e925b`, the head given. Reviewed against the frozen task
(`.runs/task-cycles/ai-review-28-11-fixes/task.md`, read whole), the plan (`plan.md`, read whole),
the reports the handoff names, and a foundation selection of my own (below).

## Findings

### Critical

none

### Important

none

### Minor

Each Minor finding below lies within the task unless it says otherwise.

1. **`task-cycle/skill/SKILL.md:717` and `task-cycle/skill/request_template.md:48` still say "the
   three checks on the copy"** (slice 6, `b2434c4c`). Slice 6 made step 6 of "The record before it
   is committed" run the remarks check and the check of the form of the rounds on the copy, and step
   7 record "the last run of each of the four checks on the copy" (`task-cycle/skill/SKILL.md:953-963`).
   The two sentences that tell the orchestrator what to fill in under *Checks* when the record's link
   is added still count three. Why it matters: an orchestrator that follows line 717 or line 48 fills
   in three runs, and the run of `task-cycle/record_form_check.py` on the copy can be left out of the
   request's *Checks*, which `request_template.md:511-513` requires. Evidence:
   `grep -n "three checks" task-cycle/skill/*.md` gives the two lines. The orchestrator passed this
   on as information; I grade it a finding. Fix: "the four checks", or name them.

2. **`process-audit/record_items.py:143`, `process-audit/record_items.py:159-161` and
   `process-audit/SKILL.md:275` still count two forms of a sub-item of *Review rounds*** (slice 4,
   `f87397d4`; this is Minor 2 of `reviewer-4-report.md`, which I grade as a finding of this
   review). `round_of`: "in one of the two forms"; `read_rounds`: "each in one of its two forms … a
   sub-item is in neither form"; the skill: "(doubled, with a sub-item in neither form, …)", in the
   paragraph whose line 284 the slice changed to "in none of its forms". The slice's *Goal* had the
   docstrings and step 3 of the skill say there is a third form. Why it matters: a reader of the
   function's docstring is told of two forms while the function reads three; no behaviour changes.
   Evidence: `grep -rn "neither form\|two forms" process-audit/`.

3. **The test that holds WAY-404's sentence on Q1 quotes the other sentence**
   (`process-audit/test_record_items.py:741`, slice 4; Minor 3 of `reviewer-4-report.md`).
   `test_a_record_whose_only_unmarked_round_is_a_spec_round_answers_no` holds "Among the rounds, the
   audit of the process reads for its answer …" (`foundations/decisions.md:9150-9153`) but its line
   `decision:` quotes "The round of the review of a spec — the fix of a spec whose review failed";
   `test_a_round_of_a_code_review_marked_yes_beside_a_spec_round_answers_yes`
   (`process-audit/test_record_items.py:746`) holds the same sentence and carries no line `decision:`
   and no comment of where its values come from. Why it matters: WAY-12 has the line give "the start
   of that sentence", the one the test holds, so a reader who follows the Q1 sentence to its tests
   finds none by its words. WAY-404 stays held and the foundation check passes.

4. **The end-of-text variant of the spec form has no test** (`process-audit/record_items.py:57`,
   slice 4; Minor 4 of `reviewer-4-report.md`). Every spec sub-item in form in the tests ends in a
   colon (`spec_round`, `process-audit/test_record_items.py:725-726`), so changing `(?=:|$)` to
   `(?=:)` in `SPEC_ENTRY` passes every test, while the plan's *Choices* give "followed by the end of
   the text or a colon". Broader coverage that would be nice; the code reads the variant rightly today
   (`reviewer-4-probe.py`, case "end of text").

5. **The clause of WAY-404's *Verification* that the fix of slice 4 added is a plain statement in a
   clause written as "tests: that …"** (`foundations/decisions.md:9170-9172`, fix `6fa2d56c`; the
   Minor of `reviewer-4-fix-report.md`). "A sub-item that opens with the word `spec` … is a fix round
   whose file is counted and stays out of the answer" stands after "and from no text of a record.",
   while WAY-12 has the clause give in words the parts of the sentences the tests hold. In context it
   reads as something the tests hold; "and that a sub-item …", joined to the clause, would keep its
   form. A departure of the entry's form whose content agrees with the code (WAY-364).

6. **WAY-339's *Verification* `tests:` clause names no test of its new sentence**
   (`foundations/decisions.md:8976-8997`; the foundation entries, `c6066e61`, with slices 7 and 8;
   the Minor of `reviewer-7-report.md`, there marked outside the slice's scope, which I grade within
   the task's scope, since the task writes the sentence). "Only the cost and the total time of a run
   of the gate stand apart for each repository wherever the audit shows them, so that no median joins
   two products' cycles." (`:8959-8960`) is held by 13 tests by lines `decision: WAY-339 "Only the
   cost and the total time …"` (`process-audit/test_series_summary.py`,
   `process-audit/test_process_versions.py`), while the clause still ends with the comparisons before
   and after a fix and hands "the rest" to the pair of examples, which say nothing of repositories.
   WAY-12 has the clause give "the parts of the sentences they hold in words". The sentence is held
   and the foundation check passes; the return step is to word it, as the orchestrator says.

7. **The rationale of WAY-337 still reads "the one form of a fix round stays exact" and "The price:
   the item holds two forms"** (`foundations/decisions.md:8913-8916`; comes from no slice: the task
   names WAY-337 "bez zmiany", and slices 4 to 6 add the third form). The rationale is no binding
   sentence, and the foundation step named it in its *Searches not found or unclear*; it is for the
   return step to reword, as the orchestrator says. Listed so that it is not lost.

8. **WAY-148's new paragraph is held by no test and no pair, and the tests of the script it
   describes carry no line `decision:`** (`foundations/decisions.md:6546-6552`, the foundation entries
   `c6066e61`; `task-cycle/test_handoff_rows_check.py`, slice 3, `8173cdea`). The paragraph says that
   the script "ends with an error where a number has no line with the words of its row, prints the
   lines missing and, with its switch `--fix`, writes them into the block itself; the script does not
   check the identifier". The 19 tests of `task-cycle/handoff_rows_check.py` break when the script
   goes against that sentence, so they hold it, and WAY-12 (`foundations/decisions.md:770-772`) and
   `task-cycle/change/SKILL.md:79-81` give such a test a line `decision:`; WAY-148's *Verification*
   (`:6569-6586`) is a pair of examples that does not mention the block or the script. The same holds,
   with no test to tie, for the new sentences of WAY-120 (`:1722-1724`), WAY-136 (`:6417-6418`) and
   WAY-295 (`:8327-8331`): each decision stays held by its old pair, but no example and no test
   reaches the new sentence. Why it matters: once the change merges, these sentences are the base of
   later changes, and WAY-419 protects only a part that the base gave a test or a pair, so a later
   change can break them, or drop the script's tests, with no finding at that grade. The foundation
   step chose no temporary pairs (its report, choice 1); that is sound where a later slice's test
   holds the sentence, which is the case of WAY-404 and WAY-339 alone. Fix: a line `decision: WAY-148
   "Where the section of the plan that a slice's handoff carries"` at the tests that hold it and a
   clause `tests:` in WAY-148's *Verification*; for the other three, a clause each in their pairs.

9. **`--fix` of the check of a handoff writes a missing line after whatever text follows the block,
   and a handoff that carries the sections of several slices is checked on its first section alone**
   (`task-cycle/handoff_rows_check.py:125-142` and `:177-188`, slice 3, `8173cdea`). The block ends
   only at the next heading of level 1 to 3 (`block_end`), so where the orchestrator writes text under
   the block — "Give the current ranges beside the copied section" (`task-cycle/skill/planning.md:37`)
   — `--fix` appends the row's line after that text, not at the end of the block's list, which the
   docstring promises ("the missing lines at the end of the block"). And the copied section is the
   one from the first line `### Slice `, so in the handoff of a reviewer of a group of slices
   (WAY-136, "as for a slice with a review of its own") the rows that the second and later sections
   name are not read and the run ends with 0 for them. Why it matters: the first leaves a row's words
   away from the block, where an executor reading the block does not find them; the second is a pass
   of the check where rows lack their words. Evidence: the probe
   `.runs/task-cycles/ai-review-28-11-fixes/reports/review-whole-probe/` (`handoff.md` before the run,
   `handoff-after-fix.md` after `--fix`, `group.md`; commands in `commands.txt`): `--fix` on
   `handoff.md` wrote `- row 3 — Third row words.` under the line "Current ranges: …", and the run on
   `group.md` listed row 1 of the first section and nothing of rows 2 and 3 of the second. Fix: end
   the block at its last list line (or at the first line that is neither a list item nor blank), and
   read every `### Slice ` section, or end with exit 2 where a handoff holds more than one.

10. **The template of *Review rounds* says that each sub-item names "one findings file", the form of
    a review that passed included** (`task-cycle/record_template.md:63-72`, slice 5, `392f02f0`).
    "one sub-item for each round of the cycle, each in one of the three forms below, and each naming
    one findings file" — the second form names the report of a review that passed, which WAY-337
    (`foundations/decisions.md:8881-8885`) says holds "no findings file". The words follow the task's
    "jeden podpunkt nazywa jeden plik uwag", whose aim is one file per sub-item. Why it matters: an
    orchestrator that reads it literally may look for a findings file for a review that passed; the
    form of the second sub-item below corrects it. Fix: "each naming one file of `reports/`" or "one
    findings file, the second form its report".

11. **`task-cycle/skill/planning.md:43` gives the command `python -B task-cycle/handoff_rows_check.py
    HANDOFF TASK` with no word that in a product the path starts with `.the-way/`, nor that TASK is
    the frozen task** (slice 3, `8173cdea`). The skill of the orchestrator says so beside each of its
    other commands (`task-cycle/skill/SKILL.md:823`, `:890`); `request_template.md:20` is an earlier
    case without it. Why it matters: in a product the command as written finds no script; the
    orchestrator recovers, at the cost of a step.

12. **The four inserted passages are not wrapped to the width of their paragraphs**
    (`process-audit/SKILL.md:169`, one line of 698 characters; `task-cycle/plan/SKILL.md:183-184`;
    `task-cycle/skill/spec_review.md:14`; `task-cycle/skill/request_template.md:511-513`; slices 2, 5
    and 6). Polish; nothing checks the width of Markdown lines, and the words are the task's.

13. **An image of the gate times has no row where the series holds no run**
    (`process-audit/series_summary.py:110-119`, `:233-247`, slice 8, `26756f33`; Minor 1 of
    `reviewer-8-report.md`). Before the change such a series had the row `Total time of the run | 0 |
    unknown | 0 | unknown`; now `audit_report.series_lines` writes the table's header with no body.
    The plan's words ("once for each repository whose runs the group holds") give no row, and the rows
    per version keep their `—` row and the reason in *Unknown values*, so nothing reads wrongly; a
    reader who quotes the image as step 3 point 4 of `process-audit/SKILL.md` gives a bare header.

14. **No test pins the order of the totals by key in the comparison of the gate times**
    (`process-audit/series_summary.py:369-372`, slice 8; Minor 2 of `reviewer-8-report.md`).
    `gate_comparison` sorts the keys itself; the test that tells keys from labels runs through
    `gate_image` and `gate_values` alone, so a change of the sort in `gate_comparison` alone passes
    every test. Broader coverage; the code is right today.

15. **WAY-339's new sentence ends "so that no median joins two products' cycles"**
    (`foundations/decisions.md:8959-8960`, the foundation entries `c6066e61`). Read alone, the purpose
    clause says no median of the audit joins two products, while the medians of the mechanism measures
    and the count of remarks do, as the sentence's own "Only" settles and row 5 asks. A reader takes it
    rightly in context; "so that no median of either joins …" would close it.

### Out of scope

none

### Declined to judge

- `task-cycle/skill/correction.md:44-46`, which gives a correction's reviewer the remarks file: no
  item of the task names it, and the template's new form for a correction rests on it as the task's
  context gives; the share of the cost of a correction round stays as it is.
- A directory that the gates of two repositories both print keeps one row and one median over the
  runs of both (`process-audit/series_summary.py` `gate_groups`): the plan's *Choices* and row 5 keep
  the directories common, and WAY-339's rationale holds that a directory belongs to one repository by
  its name; a name shared by two products would join them.
- The rationale of WAY-136 now says that a slice which changes a quoted test or sentence "runs the
  check of the foundation" (`foundations/decisions.md:6490-6494`), a rule whose binding place is the
  two skills; it is given as the reason of the new sentence and agrees with the skills, so I found no
  sentence a reader would read wrongly.

## Contradiction marks

No finding blocks, so no finding carries a mark.

## The task, item by item

- *To do* 1: both passages stand word for word — `task-cycle/change/SKILL.md:82-86` and
  `task-cycle/plan/SKILL.md:183-184`, at the places the task names (slice 2).
- *To do* 2: `task-cycle/handoff_rows_check.py` with `--fix` and its 19 tests, and the run in
  `task-cycle/skill/planning.md:39-45`, its sentence changed as the task's third bullet asks (words
  always, the identifier beside them where the entry stands) (slice 3); the script checks no
  identifier. Minor 9 and 11.
- *To do* 3: the passage at `task-cycle/review/SKILL.md:161-163`, with `(WAY-419)` after it as the
  plan's *Choices* settle; the new decision WAY-419 narrows WAY-364 (*Relations*), with its pair.
- *To do* 4: `elements/common/decision_index.py:361` makes the parents of the output, inside the `try`
  that gives exit 2 for a directory that cannot be made; the new test fails on the base (exit 2) and
  passes (slice 1).
- *To do* 5: the template's four points (`task-cycle/record_template.md:63-94`), the findings file of
  the spec's review in `task-cycle/skill/spec_review.md:8-14` and `task-cycle/spec/SKILL.md:20-23`,
  the count (`process-audit/record_items.py`: the spec round among the fix rounds, out of Q1), the
  new script `task-cycle/record_form_check.py` reading with `read_rounds`, with its test, and its run
  beside `remarks_check.py` on the original and the copy with the way out of WAY-295
  (`task-cycle/skill/SKILL.md:845-875`). Minor 1, 2, 3, 4, 10.
- *To do* 6: the cost by repository in the image, the comparison and the rows per version (slice 7),
  the total time of the gate by repository (slice 8), the other series common, step 3 point 4 of
  `process-audit/SKILL.md` and the sentence of WAY-339. Minor 6, 13, 14, 15.
- *To do* 7: the passage at `process-audit/SKILL.md:169`, word for word without the task's `>` of
  quotation, and WAY-120's sentence with `process-audit` in its *Scope*.
- *Settlements to record*: row 1 — WAY-148 `:6546-6552`; row 2 — WAY-419; row 3 — WAY-404
  `:9148-9153`; row 4 — WAY-295 `:8327-8331` (and WAY-287 `:8023-8024`, which the foundation step's
  search corrected); row 5 — WAY-339 `:8959-8960`; row 6 — WAY-120 `:1722-1727`; row 7 — WAY-136
  `:6417-6418`. Each says what the row says; row 5 compresses "the image, the comparison and the rows
  per version" into "wherever the audit shows them", which agrees with the code: the audit shows no
  other median of the cost (the share and the cost of a cycle stand per cycle in *Cost*), and
  `reviewer-7-report.md` searched for one.
- *Questions carried to cycle*: the form of the check of a handoff and the first word `spec` are
  settled in the plan's *Choices* and carried out as settled.
- Source fidelity: the passages of *To do* 1, 3 and 7 stand word for word; WAY-120's sentence drops
  "weekly" (the foundation step's choice 9), which fixes no frequency the foundation does not settle.

### The cuts in WAY-339 (the handoff asks)

The foundation step cut two pieces of WAY-339's approved text to keep its binding sentences within
600 words (now 597). I find that neither loses meaning:

- "(the file of that tool is not read for that cycle, so no field of it is missing and no line
  `Error:` is given for it)": WAY-416 states it in its own binding sentence
  (`foundations/decisions.md:9270-9272`) and its *Verification* names the test ("that the file of a
  tool the cycle's own change changed is not read"), so the part stays held (no WAY-419 finding). One
  nuance: WAY-416 still cites "(WAY-339)" for "is not read for that cycle", while WAY-339 now says
  only that the measures are unknown; WAY-416 carries the rule itself, so no reader is misled.
- ", whose output gives the time of each directory": it describes the test runner and holds no rule;
  the *Rationale* keeps it (`:9028-9031`), and `process-audit/SKILL.md:71` still says it, truly.

No line `decision:` quotes either cut text: the foundation check passes with every quotation.

## Slices without a review of their own (judged here)

- **Foundation entries (`c6066e61`).** Seven entries and WAY-287; each against its row above. The
  pair of WAY-419 is the only thing that holds that decision and states both ends of the rule. Its
  marks (`row 1`, `the cycle's`, …) are the orchestrator's material for the request. Minor 6, 7, 8, 15.
- **Slice 1 (`0bc5863f`).** As the plan gives; the executor's own-work check (a file standing where the
  directory would be, exit 2) fits where the change is weakest. No finding.
- **Slice 2 (`f2aa9461`).** The four passages are the task's words at the named places; I compared
  them with what the executor left unread: `elements/common/critique/SKILL.md:15-19` ("One critic
  reads the whole set") agrees with "as `critique` gives it for a set";
  `elements/decisions/template.md:270-295` and WAY-12 agree with "such a line, or a sentence of a
  decision that a test quotes"; WAY-321 agrees with the plan passage standing beside the sentence
  on `--skip-test-citations`; WAY-136's new sentence agrees with "an error it shows on your slice's
  base too is not your slice's"; WAY-263, WAY-364 and WAY-419 agree with the review passage. The
  own-work check (placement and nothing else changed) fits. Minor 12.
- **Slice 3 (`8173cdea`).** The script and tests as the plan's goal; the executor's two unclear
  choices — the planning sentence read as the task's third bullet asks, and the marker written only
  where a line is missing — agree with the task and the plan. What it did not open
  (`task-cycle/plan/SKILL.md:114-160`, `foundations/part_map.md:105-117`, WAY-419) bears on nothing
  it changed. Its own-work check (the words at the start of a line, the bytes of `--fix`) is sound,
  but the weakest point was the extent of the block and of the copied section, which no test covers.
  Minor 8, 9, 11.
- **Slice 5 (`392f02f0`).** The template, `spec_review.md` and the spec skill as the plan gives; the
  executor's probe of the reader on the four sub-item forms fits the weakest point. Minor 10, 12.
- **Slice 6 (`8ee14923`, `c837d161`, `b2434c4c`).** The script reads with `read_rounds`, judges an
  unmarked `findings` sub-item by `read_contradiction` on a record of that sub-item alone, and checks
  no other item; its tests cover each reason, a crafted line of 100 000 characters and a fenced item.
  `foundations/part_map.md` names `process-audit` in the *Depends on* of `task-cycle`, its source in
  the commit message, as `elements/part-map/template.md:113-116` gives; the two parts now depend on
  each other, which no rule of the map forbids, and the import stays one way at the level of modules.
  What it did not read (WAY-44, WAY-294, WAY-287, the glossary range) I read: no departure. Minor 1.

## Trust boundary (step 4: yes)

`process-audit/record_items.py` (slice 4) and `process-audit/audit_count.py` (slices 4, 7, 8,
docstring only) are on the boundary. `SPEC_ENTRY` is matched at the start of the sub-item, its one
repetition is bounded at 200 and excludes the backtick, the path must pass `is_report_file`, and a
file named twice in either form leaves the item unread (`test_a_spec_findings_file_named_again_leaves_the_item_unread`);
the probe of `reviewer-4` timed lines of 10^6 characters. In slices 7 and 8 the only new text that
reaches the result is the repository key, from the user's locations file and never from a record
(`audit_count.py:800-801`), written through `table`/`cell`, which escapes a bar and folds line breaks;
the reviewers of slices 7 and 8 probed it. `task-cycle/record_form_check.py` reads the cycle's own
record through the same reader and has its own crafted-line test. I found nothing a crafted line of a
record reaches beyond those.

## The structure of the code the change leaves

- `python -B task-cycle/change_file_sizes.py 6ed3cb36 26756f33` (reviewed worktree): exit 0; the
  largest growths of code are `process-audit/series_summary.py` 329 → 394, `version_analysis.py`
  1067 → 1095 (of the 1200 the rule allows), `audit_report.py` 662 → 686, `audit_count.py` 887 → 904;
  two new scripts of 224 and 108 lines.
- `python -B -m unittest discover -s agent-instructions -p "test_size_invariant.py"` (the invariant
  `function-and-file-size`, not marked violated) in a worktree of the base and one of the head: exit 0
  on both, 4 tests OK, so the change pushed no function or file over a threshold.
- The diff leaves no code without a user: `cost_image` is still read by `cost_comparison`
  (`[0][1:]` of each side), `TOTAL_MEASURE` by `total_measure`; `gate_values` keeps its name and its
  callers. No finding of structure.

## The check of the instruction files

`python -B instruction-files/check_instructions.py` in the reviewed worktree, at the head: exit 0,
`0 error, 0 warn, 5 info`. No warning.

## Checks run

| Check | Command | Exit | Result |
|---|---|---|---|
| head | `git rev-parse HEAD` | 0 | `26756f33…` |
| instruction files | `python -B instruction-files/check_instructions.py` | 0 | 0 error, 0 warn |
| foundation check | `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| sizes of the changed files | `python -B task-cycle/change_file_sizes.py 6ed3cb36 26756f33` | 0 | table above |
| size invariant, base | `python -B -m unittest discover -s agent-instructions -p "test_size_invariant.py"` in a worktree of `6ed3cb36` | 0 | 4 OK |
| size invariant, head | the same in a worktree of `26756f33` | 0 | 4 OK |
| gate, process-audit | `python -B gate/run_tests.py process-audit` in the worktree of the head | 0 | 373 tests OK |
| gate, task-cycle | `python -B gate/run_tests.py task-cycle` (same) | 0 | 612 tests OK, 2 skipped |
| gate, elements/common | `python -B gate/run_tests.py elements/common` (same) | 0 | 317 tests OK |
| gate, elements/part-map | `python -B gate/run_tests.py elements/part-map` (same; `cross-part-imports`) | 0 | 40 tests OK |
| gate, agent-instructions | `python -B gate/run_tests.py agent-instructions` (same; linter, formatter, size, entry points) | 0 | 53 tests OK |
| gate, product-guidelines | `python -B gate/run_tests.py product-guidelines` (same) | 0 | 14 tests OK |
| probe of the check of a handoff | `python -B task-cycle/handoff_rows_check.py <probe>/handoff.md <probe>/task.md --fix` | 0 | wrote 1 line, under the text that follows the block (Minor 9) |
| probe of a handoff of two slices | `python -B task-cycle/handoff_rows_check.py <probe>/group.md <probe>/task.md` | 1 | lists row 1 only (Minor 9) |
| index of the selection | `python -B elements/common/decision_index.py --output .runs/review-whole/index.md --section … --part … --decision …` | 0 | 85 in full, 88 by heading |

The full suite is the cycle's own run and was not repeated.

## My selection of the foundation

- Parts touched (WAY-44): `task-cycle`, `process-audit`, `elements-common`, `decisions` (the entries
  of `foundations/decisions.md` that the change writes or changes concern `task-cycle`,
  `process-audit` and `elements-common`), `part-map` (`foundations/part_map.md`).
- `python -B elements/common/decision_index.py --output .runs/review-whole/sections.md --sections`
  (exit 0), then the index of the whole selection:
  `python -B elements/common/decision_index.py --output .runs/review-whole/index.md --section "Decision entries and the decision log" --section "How skills write and read the foundation" --section "The course of a task cycle" --section "The work of a cycle's agents" --section "Review of a change" --section "The request and the human" --section "Process audit" --section "The-way's own coding and testing guidelines" --part task-cycle --part process-audit --part elements-common --part decisions --part part-map --decision 12 --decision 321 --decision 136 --decision 148 --decision 150 --decision 263 --decision 364 --decision 294 --decision 295 --decision 337 --decision 404 --decision 339 --decision 350 --decision 417 --decision 120 --decision 419`
  (exit 0): 85 decisions listed in full, which I read in the index; 88 by heading, which I ran
  through, opening WAY-44 and WAY-48 whole and WAY-344 in part (below).
- Part map: `task-cycle`, `process-audit`, `elements-common` entries read whole; the invariants
  `function-and-file-size` and the cross-part rule of `elements/part-map/template.md:88-125`.
- Guidelines: `guidelines/coding.md` (its rule of size) and `guidelines/testing.md` — see *Unread
  material*.

## Reaches beyond the dispatch

- `elements/common/critique/SKILL.md:1-35`, `elements/decisions/template.md:268-296`: to compare the
  passages of slice 2 with what its executor left unread.
- `task-cycle/skill/correction.md:25-60`: whether the template's form of a correction can tie its turns.
- `process-audit/audit_report.py` (a search for `median` and `share`): whether the audit shows another
  median of the cost joined over repositories.
- `task-cycle/test_record_form_check.py:1-80`, `task-cycle/test_handoff_rows_check.py` whole.

## Working copies

- `.runs/review-whole/base` (worktree of `6ed3cb36`)
  and `.runs/review-whole/head` (worktree of
  `26756f33`), for the size invariant and the gate runs: removed with `git worktree remove --force`,
  then `git worktree prune`.
- `.runs/review-whole/` (the index, the list of
  sections, the run logs and the probe): the probe's input and commands kept in
  `.runs/task-cycles/ai-review-28-11-fixes/reports/review-whole-probe/`; the directory then removed
  with `rm -rf` on its full path. `git worktree list` shows neither worktree; no remainder. (The
  directories `.runs/executor-7/`, `.runs/executor-8/` and `.runs/reviewer-7/` in the worktree are
  other agents' and were not touched.)

## Unread material

- Decisions of my index read whole: 23 of its 173 (85 listed in full, 88 by heading). Of those in
  full: WAY-12, WAY-120, WAY-136, WAY-148, WAY-150, WAY-263, WAY-287, WAY-294, WAY-295, WAY-297,
  WAY-321, WAY-337, WAY-339, WAY-350, WAY-363, WAY-364, WAY-404, WAY-405, WAY-416, WAY-417 and WAY-419
  (21); of those by heading: WAY-44 and WAY-48 (2). WAY-344 read in its binding sentences and the
  start of its *Verification* (`foundations/decisions.md:3054-3093`), not whole. The other decisions of the index I read
  as the index gives them; none of them bears on the change beyond its binding sentences.
- `guidelines/coding.md`: read in the rule of size (`:85-91`), not whole; `guidelines/testing.md` not
  read whole. The reviewers of slices 4, 7 and 8 and the executors of slices 1, 3 and 6 read both
  whole; I compared the tests with "Where the expected value comes from" and "Changing an existing
  test" only through those reports and the tests' own comments. `guidelines/coding-check.md`,
  `coding-measuring-report.md` and `coding-shared-module.md` not read.
- `process-audit/test_process_versions.py` and `test_series_summary.py`: read in the diff, not whole
  (slices 7 and 8 had reviews of their own that read them).
- The glossary: only the entry *dependency of a part* (`foundations/glossary.md:37-41`).

## Searches not found or unclear

- none
