# Findings of the review of the whole change, in the reviewer's words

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
