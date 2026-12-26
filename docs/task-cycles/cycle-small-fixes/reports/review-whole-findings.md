# Findings of the review of the whole change, 41f4444b..1bdc014d

One blocking finding, then the Minor findings within the task, in the reviewer's words.

## Important

1. **`task-cycle/handoff_rows_check.py:109-116` and `:281` - a row that the base script read is now dropped with no warning, where a smaller number follows it after `to`, `through` or a spaced dash.** The new `RANGE_SIGN` takes `row 5 to 2` and `row 5 - 2` for a range. `range(5, 3)` is empty, so row 5 itself is lost.
   - Evidence (`reports/review-whole-probe-rows.py`): `carry row 5 to 2 files`, `row 5 - 2 tests hold it` and `Foundation entries, row 4 to 2 files` give row 5, row 5 and entry row 4 at the base. At the head each gives no row, no warning and exit code 0.
   - The sign also reaches over the end of a line, so a Markdown list item is read as the rest of a range. `row 5`, then a new line `- 2 tests hold it`, loses row 5 the same way. A copied section is a list of fields, so this form can occur there.
   - Why it matters: the task exists so that no row is lost without a signal (item 2, *Need*). The head of the script says that the first number after the word counts, and WAY-429 says that the script warns of what it does not read. The new step of the slice's agent (item 3) does not repair the loss, since it runs the same script and gets exit code 0.
   - Reach: I found no such passage in the 1380 plan and handoff blobs of the git history, so the loss is possible and not yet seen. I grade it Important because it is a silent wrong result that the base did not give, in a check whose purpose is to prevent exactly that.
   - A way to fix it: count the first number, and warn of the passage, where the second number is smaller than the first; do not let a hyphen or dash that opens a line join two numbers; add a test of each. `rows 8-3` with no spaces gave no row at the base too, and the same fix covers it.

## Minor

2. **`task-cycle/handoff_rows_check.py:112-116` - the two patterns differ in the case of letters.** `ROW_NAMES` reads `to` and `through` in any case, since the group `(?i:...)` holds them; `NUMBER` does not. `rows 3 To 8` and `Rows 3 TO 8` therefore give rows 3 and 8, lose 4 to 7 and draw no warning (same probe). The base gave row 3 alone, so this is a gap of the new reading and no regression.
3. **`task-cycle/skill/planning.md:64-67` - the inserted sentence takes the antecedent of the next one.** "That holds for both blocks: a line of a row of *Foundation entries* ... gets its identifier" pointed to "you add only the identifier to each line". It now follows the sentence on the warning, so "That" points to writing a missed line by hand. Moving the new sentence behind the one on both blocks repairs it.
4. **`foundations/decisions.md`, WAY-213, second binding sentence - the list of verbs does not parse.** "selects from them the files of the task's parts, and of a part the spec or plan adds when it adds it, opens a file whole only where ..." can be read as if the opening whole concerned the added part. `product-guidelines/reading.md` says the same clearly in two sentences. The content agrees, so this is form alone (WAY-364).
5. **`task-cycle/test_handoff_rows_check.py:826-829` - no test holds the comma before `or`.** The head of the script names it ("a comma before `and` or `or` included"). With `or` taken out of that joiner, all 67 tests pass.
6. **`task-cycle/test_handoff_rows_check.py:830-884` - no test holds the warning for a passage right after `Foundation entries`.** With `ENTRIES_TABLE` taken out of the condition in `passed_over`, all 67 tests pass. The code itself is right.

