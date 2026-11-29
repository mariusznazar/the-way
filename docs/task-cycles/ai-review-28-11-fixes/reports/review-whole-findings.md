# Findings of the review of the whole change: the Minor findings within the task (the reviewer's words)

Review: `reports/review-whole-report.md`, first line `PASS 26756f33f7c30b71418169fd71e83989bb8e925b`, range `6ed3cb36..26756f33`. The review lists no blocking finding; each Minor finding below lies within the task, and the cycle fixes them all before the request opens (WAY-161).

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
