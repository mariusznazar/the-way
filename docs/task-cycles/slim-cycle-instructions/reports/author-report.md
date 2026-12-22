# Author report: slim-cycle-instructions

- **Status:** done
- **Commits:** `faa7bb9b` (the change) and `1c8a770d` (one sentence of step 13, below) on `task/slim-cycle-instructions`, base `49639a42`. Not pushed.

## Files changed (added / removed)

| File | + | - |
|---|---|---|
| `foundation-review/SKILL.md` | 2 | 2 |
| `foundations/decisions.md` | 90 | 109 |
| `foundations/invariants.md` | 1 | 1 |
| `foundations/part_map.md` | 1 | 2 |
| `guidelines/coding-check.md` | 0 | 1 |
| `project-level/plan_state.py` (a comment) | 1 | 1 |
| `project-level/test_blocked_request_line.py` | 6 | 8 |
| `task-cycle/record_form_check.py` | 0 | 110 |
| `task-cycle/test_record_form_check.py` | 0 | 208 |
| `task-cycle/record_template.md` | 21 | 49 |
| `task-cycle/remarks_check.py` | 135 | 20 |
| `task-cycle/test_remarks_check.py` | 182 | 1 |
| `task-cycle/skill/SKILL.md` | 80 | 181 |
| `task-cycle/skill/blocked_finding.md` | 0 | 27 |
| `task-cycle/skill/blocked_stop.md` | 47 | 0 |
| `task-cycle/skill/correction.md` | 12 | 19 |
| `task-cycle/skill/request_template.md` | 33 | 42 |
| `task-cycle/skill/reserved_return.md` | 14 | 34 |

## Size of the instructions

Bytes of the `.md` files, summed from `git ls-tree -r -l <commit> task-cycle`:

| | `49639a42` | `1c8a770d` | difference |
|---|---|---|---|
| all `.md` files of `task-cycle/` | 289 969 | 276 289 | -13 680 (4.7 %) |
| `skill/SKILL.md` | 84 641 | 75 960 | -8 681 |
| `record_template.md` | 23 254 | 20 596 | -2 658 |
| `skill/request_template.md` | 47 619 | 46 153 | -1 466 |
| `skill/reserved_return.md` | 5 693 | 4 401 | -1 292 |
| `skill/correction.md` | 10 720 | 10 222 | -498 |
| `skill/blocked_finding.md`, then `skill/blocked_stop.md` | 2 190 | 3 105 | +915 |

## Behaviour changes of the cycle (for the request's description)

1. The cycle draws up no list of the checks that fail before the change, neither from a run of the
   gate on the base nor from an earlier cycle. It still records the base commit.
2. After a red gate, on its own system or in CI, the cycle runs only the checks that failed on
   `git merge-base HEAD origin/<target branch>`. A check that fails there too is not fixed and stands
   in *Checks*. The run after a move of the pin is told apart the same way.
3. A script adds the missing remarks to the record. Nobody copies them by hand, and a remark carries
   `reports/<file>.md` with no stage name.
4. The cycle has no way to report a listing of the remarks script it holds wrong (WAY-295 is
   withdrawn). Everything the script takes for a remark goes into the record.
5. The form of *Review rounds* is no longer checked by a script. The form itself is unchanged.
6. A request says nothing of a review of the foundation while an open line of it stands in the
   backlog.
7. **The sentence of a blocked request.** `blocked draft, opened on this commit` is now written at
   every stop where the request arises after the record, a slice that failed twice included. Before,
   that stop did not ask for it, so `plan_state.py` could not read such a block from the record.
8. Three smaller changes come from having one stop procedure. A slice that failed twice and a remaining
   finding now set the record's status to `blocked`, keep the worktree and take step 14 in so many
   words. A remaining finding in a correction returns the open request to a draft; before, its file
   said only "open the request". See the comparison below.

## Comparison of the merged descriptions, sentence by sentence

Each description at `49639a42` was laid beside the text that now holds the rule.

### 1. CI gives no result in 30 minutes: now in `SKILL.md`, step 12

| Difference found | Where it stands now |
|---|---|
| Step 10 alone said that the local run made in place of CI stands in the original record alone and that its time reaches no copy; `record_template.md` repeated the half on the time | step 12, one sentence |
| Step 12 alone named the four cases (no check starts, a queue, a check not ended, no answer of the host), the tree the gate runs on and that the cycle never stops for the host | step 12, unchanged |
| `correction.md` alone said that the wait begins once the record's pair of commits is pushed | `correction.md` |
| `correction.md` alone named the causes for which a request is not waited for (reserved choice, finding, test question, move), and left out a slice that failed twice | `correction.md` says "a request the correction leaves blocked"; the rule is step 7 of `blocked_stop.md` and holds for every cause |
| `record_template.md` alone asks for the failures the local run names | stays there, as what to write |
| `request_template.md`, item 4, asked for "never that CI did not answer" where a check had started; *Checks* put it the other way round | both keep the distinction in positive form: no answer, or for a started check "no result in 30 minutes" and how long it had run |

Contradictions: none in the rule. The omission in `correction.md` was settled by WAY-160, which leaves
every request blocked for unfinished code out of the wait.

### 2. A stop in a blocked request: now in `blocked_stop.md`

| Difference found | Where it stands now |
|---|---|
| Slice failed twice: last commit recorded, branch reset to the slice's base | its cause |
| Slice failed twice: no word on *Request URL and status* | step 4, for every cause (behaviour change 7) |
| Test question: branch not reset, no attempt discarded, stages not run are named | step 1, for all causes, since only the slice's stop and the reserved choice differ |
| Test question: no retry on a higher class | its cause; `SKILL.md` step 9 keeps its own sentence for the slice |
| Test question in a correction: the open request returns to a draft and is rewritten | the paragraph on a correction, for every cause (WAY-410 gives it for this one; the others were silent) |
| Move question: "at once", like the test question | its cause; `SKILL.md` says "at once" |
| Finding: no third round, no ruling on it, no further slice, return step or reconciliation, with the reason (work is done again) | the first two in its cause, the rest and the reason in step 1 |
| Finding: what the correction runs after the human's decision | its cause |
| Finding: a gate run costs little and shows where the code stands; the local run stands for the final gate | step 2 |
| Reserved choice: status `blocked`, step 14, worktree kept, final status | steps 3 and 8, for every cause; the other texts did not say it |
| Reserved choice: no gate | `reserved_return.md` |
| Reserved choice: the request opens before the removal of the record, with the two reasons | `reserved_return.md` |
| Reserved choice after a correction: only that correction's commits go | `reserved_return.md`, untouched |
| Reserved choice: "the base, whose failing checks step 4 recorded" | gone with the list |
| All: *Checks* says the CI result stands on the request's page and was not waited for | step 7 |

Contradictions:

- The finding's text ran the measuring scripts and then wrote the record; the reserved choice set the
  status first. No decision gives an order. The procedure sets the status first, since the measuring
  scripts read nothing from it.
- The slice's stop was silent on the wording where the other three asked for it. The task settles it
  (row 7).

The stops for a missing fact, a missing permission or a question of the foundation step had no
procedure before, only "as step 13 gives". The task does not list them, so they stay so.

### 3. Discarded attempt: now in `record_template.md`

| Difference found | Where it stands now |
|---|---|
| The four other places said that the first attempt is rewritten as a sub-item when a second comes; the template said only one sub-item for each | the template says it |
| `SKILL.md` explained "last commit" as "a historical name, not a link to follow" | dropped; it asked for nothing |
| Each place gives its own reason (`open design choice`, `size`, `reserved choice`) and what comes next | stays in each place |

Contradictions: none.

### 4. Cause of a correction: now in `correction.md`

| Difference found | Where it stands now |
|---|---|
| Template alone: the source is read, the kind is judged; the pair keeps apart who raised it and what was wrong; the two numbers this gives | `correction.md` |
| Template alone: the commit title holds no cause, because the nightly review reads the record | `correction.md` |
| Template alone: the file in `reports/` holds the remarks word for word, also from conversation or for a refresh only | already in `correction.md`, where the remarks are written down |
| Template alone: the item stands before the process remarks | stays in the template |
| `correction.md` alone: a correction with several sources gives each pair once | `correction.md`; the template's line form says "once" too |
| `correction.md` gives the test of `defect` by the "approved task document", the template by the "approved task" | `correction.md`'s words |

Contradictions: none.

### 5. A check that fails and then passes: now in `SKILL.md`, step 10

| Difference found | Where it stands now |
|---|---|
| Both: rerunning only diagnoses; the rule holds without a *Flaky tests* section | step 10 |
| Step 10 alone: the red first run stays the result; the cycle does not stop; the request names or proposes the task that fixes it | step 10 |
| Template alone: the request lists the check as failed, with the rerun and the counts | the record's half stays in the template, the request's half stands in `request_template.md`, *Checks*, as before |
| Template and step 13: recover the task's parts through the part map, keep it as evidence | step 13 only |
| Template alone: a check whose file belongs to another part is listed beside the findings outside the task's scope | step 13. My first edit lost it, since no other instruction said it; this comparison found it and `1c8a770d` puts it back |

Contradictions: none.

## Checks

Tests:

| Command | Exit | Result |
|---|---|---|
| `python -B .runs/author/base/task-cycle/test_remarks_check.py` (the new tests beside the script of `49639a42`) | 1 | FAILED, failures=16: the script has no `--apply`. I wrote these tests after the code, not first, and saw them fail this way |
| `python -B task-cycle/test_remarks_check.py`, first run | 1 | failures=7: my inputs used the item "one", which stands inside "none"; inputs changed, not the script |
| the same, last run | 0 | OK |
| eleven one-line faults put into `remarks_check.py`, one at a time, against its tests | - | 9 caught, 2 survived (both about a `none` beside other text). I added `test_none_stays_in_an_item_that_holds_more`; then 11 caught |
| `python -B project-level/test_blocked_request_line.py` with the wording in `blocked_stop.md` altered | 1 | the invariant test of `blocked-request-wording` fails, as it must |
| the same with the wording restored | 0 | OK |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `ruff format --check .` and `ruff check .` (0.17.1) | 0 | pass |
| `python -B gate/run_tests.py task-cycle` | 0 | 648 tests, 2 skipped, on `1c8a770d` |
| `python -B gate/run_tests.py project-level` | 0 | 331 tests in 173.423s |
| `python -B gate/run_tests.py process-audit` | 0 | 386 tests in 820.736s |
| `python -B gate/run_tests.py elements/common` | 0 | 329 tests in 335.605s |
| `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests in 23.573s |
| `python -B gate/run_tests.py elements/part-map` | 0 | 40 tests in 43.063s |
| `python -B gate/run_tests.py product-guidelines` | 0 | 14 tests in 1.369s |
| `python -B gate/run_tests.py instruction-files` | 0 | 122 tests in 8.209s |

These seven started on the state just before `faa7bb9b`; later edits changed only texts of
`task-cycle/`, `foundations/decisions.md` and `test_remarks_check.py`, and two commits landed while they ran.
No command ran longer than 15 minutes.
The audit reads earlier records as before:

- I ran `read_repository` of `process-audit/audit_count.py` over this repository's whole history,
  once with the audit and `task-cycle/` of `49639a42` and once with those of this change. Both read
  150 cycles, and the two printed results are the same byte for byte (with `PYTHONHASHSEED=0`;
  without it only the print order of sets differs).
- I ran both versions of `remarks_check.py` without `--apply` over each of the 149 committed records
  it can read: the same listing for all 149. With `--apply` the new one added remarks to 7 of them, a
  second run changed nothing and no line was lost. One further record, which does not hold the item
  of the remarks exactly once, ended with exit 2 and stayed unchanged.
- The functions that the audit imports from `remarks_check.py` are untouched, and so is the form of
  *Review rounds*. The new form of a remark is still a sub-item, which is what the audit counts.
- Only this repository's records were read, not those of a product.

**Not run:** the product's whole gate, which is the orchestrator's.

**Own-work check.** The requirement most likely to be unmet was that merging loses no sentence. I laid
the texts of `49639a42` beside the new ones, sentence by sentence. It showed one loss, the flaky check
of another part, which `1c8a770d` repairs.

**The running product:** no behaviour a user sees in a running product changes, since the-way is
instructions and scripts for agents; no walk was made.

## Foundation entries

| Entry | Mark | Meaning in English | Meaning in Polish |
|---|---|---|---|
| WAY-160 | row 1 | After a red gate the cycle runs only the failed checks on the last target-branch commit its branch holds, to tell its own fault from an older one, and it keeps no list of checks failing before the change. | Po czerwonej bramce cykl uruchamia same padające sprawdzenia na ostatnim commicie gałęzi docelowej, który już zawiera, żeby odróżnić swój błąd od zastanego, i nie prowadzi listy sprawdzeń padających przed zmianą. |
| WAY-294 | rows 2 and 4 | A script adds to the record every remark it finds in the reports and the record lacks, changes no other line, and the cycle reports no mistake of the script. | Skrypt dopisuje do zapisu cyklu każdą brakującą uwagę z raportów, nie rusza innych linii, a pomyłek skryptu cykl nie zgłasza. |
| WAY-260 | row 3 | Each remark stands in the record word for word with the path of its report, without the name of a stage. | Każda uwaga stoi w zapisie słowo w słowo ze ścieżką raportu, bez nazwy etapu. |
| WAY-295 | row 4 | Withdrawn; its row in the list of withdrawn identifiers points to WAY-294. | Wycofana; wiersz na liście wycofanych numerów wskazuje WAY-294. |
| WAY-287 | row 5 | The request no longer lists what the remarks script or the script of the rounds listed wrongly. | Prośba nie wymienia już zastrzeżeń skryptu uwag ani skryptu formy rund. |
| WAY-300 | row 6 | The request says nothing of a foundation review while an open task for it stands in the backlog. | Prośba nie mówi o przeglądzie fundamentu, gdy otwarte zadanie przeglądu stoi w backlogu. |
| invariant `blocked-request-wording` | the cycle's | The wording that marks a blocked request now stands in one file, `blocked_stop.md`. | Zdanie oznaczające zablokowaną prośbę stoi teraz w jednym pliku, `blocked_stop.md`. |
| part map, `task-cycle` | the cycle's | The task cycle no longer depends on the process audit. | Cykl zadania nie zależy już od audytu procesu. |
| withdrawn rows of WAY-163 and WAY-358 | the cycle's | They name the files where the two rules stand now. | Wskazują pliki, w których te dwie reguły teraz stoją. |

Row 7 goes to the skill files: `task-cycle/skill/blocked_stop.md`, step 4. No pair of compliance and
violation was added; those of WAY-260 and WAY-294 were reduced to what no test holds.

**Changed invariant test, for the human:** `project-level/test_blocked_request_line.py`, of
`blocked-request-wording`. It read two files and now reads the one that holds the wording.

## Choices

| Choice | Way rejected, and the cost if I am wrong |
|---|---|
| The flag is `--apply` | `--fix`, as in `handoff_rows_check.py`; a rename |
| A new file `blocked_stop.md` replaces `blocked_finding.md` | the procedure inside `SKILL.md`, which every cycle reads whole although few stop; one more file to open at a stop |
| The stops share status, step 14, the kept worktree and the return to a draft | keeping the silence of the old texts; the differences table names each |
| Stops for a missing fact, a permission or a foundation question stay on steps 12 and 13 | taking them into the procedure; the task does not name them, and the texts are easy to join later |
| Words inside a longer item count for that item, and a remark that names its report counts for that report first | plain counting, which misses an item that is part of another; a wrong match would add a remark twice or not at all |
| The record is written to a file beside it and then moved into place | writing in place, which could leave half a record |
| `--apply` ends with exit 2 when the remarks item is missing or stands twice | creating the item; the cycle then mends the record by hand |
| The part map drops `process-audit` from what `task-cycle` depends on | leaving it; the deleted script was its only import there |
| Item 10 leaves a gap, with one sentence that the number names no kind today | no sentence; a reader could take the gap for an error |

## Reaches beyond the dispatch

Read to write entries and texts in their form: the templates and skill files of decisions, invariants
and the part map in `elements/`; `elements/common/way_of_working.md`; `task-cycle/skill/long_checks.md`,
`planning.md` and `return_step.md`; the sources of `process-audit/`; `foundation-review/SKILL.md`;
`project-level/plan_state.py` with its tests; WAY-34, WAY-385 and the list of withdrawn identifiers.
ruff was installed with pip into a virtual environment inside the worktree.

**Working copies:** `.runs/author/` of the worktree held everything: two extracts of `49639a42`, copies
of the committed records, the virtual environment and my editing scripts. It is removed.

## Other places that state what changed

Searched in the whole repository outside `docs/`: `blocked_finding`, `record_form`, `WAY-295`, "form of
the rounds", "four checks", "failing on the base", "held wrong", "reminder", "earlier cycle", "next
cycle", "step 4", "on the base", "stage name".

- Changed beside the places the task names: `foundation-review/SKILL.md` (what an open review line
  does to later requests); the comment in `project-level/plan_state.py`; the invariant and its test;
  the withdrawn rows of WAY-163 and WAY-358; the part map.
- Named only: `agent-instructions/README.md` describes CI with no result for work without a cycle, and
  the task leaves it. `task-cycle/change/slice.md`, `skill/planning.md`, `plan/SKILL.md` and step 9
  speak of a test failing on the base of a slice, which is another measure (WAY-136).
  `review/whole_change.md` compares a run on the head and on the base for the structure of code.
- `WAY-295` is left only in the list of withdrawn identifiers.
- Repeats merged: the five rules above. The wording of a blocked request stood in two files and stands
  in one.

## Unread material

none

## Searches not found or unclear

none

## Problems

none
