# Report of the one author — task cycle `long-check-alarm`

**Status:** done

## Files changed and commits

Base `a1037baf8e346d9c380299f8d77023628953950d`, head `30811e6d`.

- `059eda36` Decide that a request puts each long check before the merge to the human with a way to shorten it (WAY-421)
  - `foundations/decisions.md` +59 -0
- `30811e6d` Have the task cycle read the time of its checks and put each long one in the request with a proposal to speed it up
  - `task-cycle/skill/long_checks.md` +62 -0 (new)
  - `task-cycle/skill/SKILL.md` +27 -5 (new section "Long checks"; the paragraph on reports; step 12 reads each CI check's status, start and end; step 13)
  - `task-cycle/skill/request_template.md` +24 -9 (kinds 18 and 19; item 4; intro of *Fix or let through*; "What an item carries"; *Checks*)
  - `task-cycle/skill/correction.md` +8 -6
  - `task-cycle/record_template.md` +14 -9 (*Verification*)
  - `task-cycle/change/SKILL.md` +7 -1 (section 3 and the report)
  - `task-cycle/review/SKILL.md` +7 -1 (section 2 and the report)

No code or test changed; no script added or altered; `task-cycle/gate_times.py` unchanged.

## What the change does, against the task's *To do*

1. Times known: local gate runs from `gate_times.md` (unchanged); each CI check of each head the cycle waited for, read at step 12 (and in a correction) from the host's status, start and end.
2. Agents of `make-change` and `review-change` give each check command over 15 minutes or stopped at 30, with its time and what they saw of whether it can run in parallel.
3. Each long check gets one item with its longest run, the other gate runs beside it and the proposal (item 18).
4. An open task that speeds the check up: one line (item 19); backlog unreadable: item 18 says it was not checked.
5. A stopped command that no later run finished stands once, in item 4, with "stopped after 30 minutes" and the proposal or the pointer.

## Foundation entry

Row 1 of *Settlements to record* → **WAY-421** "What does a task cycle do about a check before the merge that runs long?", new entry at the end of the section **The request and the human** of the decision log. Mark: **`the cycle's`** (carries row 1; the writer added the second paragraph on the groups, which WAY-287 asks of a decision that adds a kind of item, and a pair of examples, since no test holds a sentence).

- Meaning, English: where a run of the gate, a started CI check or a check command of the cycle lasts over 15 minutes, slowed ones included, or is stopped after 30, the request shows it to the human with a proposal of a speed-up task that says which check is long and whether it can run in parallel, or with one line pointing to an open task that already speeds it up; the product's testing guidelines get no rule of it. The proposal stands under *Fix or let through*, the line under *You accept by merging*, and a check already shown as not run carries either in its own item.
- Znaczenie, po polsku: gdy przebieg bramki, sprawdzenie CI, które wystartowało, albo polecenie sprawdzenia w cyklu trwa dłużej niż 15 minut — także spowolnione przez inne przebiegi — albo zostaje przerwane po 30 minutach, prośba o scalenie pokazuje to człowiekowi z propozycją zadania na przyspieszenie, która mówi, które sprawdzenie jest długie i czy da się je zrównoleglić, albo jedną linią wskazuje otwarte zadanie, które je przyspiesza; wytyczne testowania produktu nie dostają o tym reguły. Propozycja stoi w grupie „Fix or let through”, wskazanie otwartego zadania w „You accept by merging”, a sprawdzenie pokazane już jako niewykonane niesie propozycję albo wskazanie w swojej pozycji.
- The added pair, word for word:
  - complies: a request whose CI run holds a check that ran 22 minutes after it started proposes a task that names the check and says whether it can run in parallel; a run of the gate of 19 minutes beside two other runs of it is shown all the same, with the two runs given; a check that waited 25 minutes in a queue and then ran 5 raises nothing; a measurement an agent stopped after 30 minutes stands once, as a check that did not run, with the proposal; where an open task of the backlog already shortens the check, one line points to it and no task is proposed; where the backlog cannot be read, the request proposes the task and says that the backlog was not checked;
  - violates: a request says nothing of a check of 20 minutes because other runs slowed it; the time a check spent in a queue counts toward its 15 minutes; the request proposes a new task while an open one speeds the check up; a stopped command stands both as a check that did not run and as an item of its own; the template of the testing guidelines gets a field for how long a check may last before a merge.
- *Relations*: derives from WAY-160, WAY-255, WAY-287. *Scope*: task-cycle, product-guidelines. *Based on*: none. *Rejected*: the ways not chosen of questions 1, 3, 4 and 5 (question 2 keeps none).

**Search of the foundation (WAY-33):** binding sentences of the whole decision log searched for `minutes`, `how long`, `duration`, `backlog`, `did not run`, `gate_times`, `times of the gate`, `speed`, `in parallel`, `report holds`, `CI run`; invariants and glossary searched for `minutes`, `backlog`, `did not run`, `gate`, `long`. Read against the new entry: WAY-160, WAY-255, WAY-287, WAY-289, WAY-300, WAY-350, WAY-107, WAY-140, WAY-308, WAY-320, WAY-339. No collision and no other entry changed: WAY-287 allows another decision to add a kind of item in a named group; WAY-160 and WAY-255 keep their rules, to which the item is added.

## Choices (the two carried questions first)

1. **Where the alarm for a long check that was not stopped stands (carried question 1).** Proposal: *Fix or let through*, kind 18, question "Make a task of it?" alone. Open task: *You accept by merging*, kind 19, one line. Check that did not run: inside item 4. Rejected: both forms under *You accept by merging* (a proposal there waits for no answer and reads as accepted by the merge); a sentence under *How to merge* like the review reminder (that part asks nothing, and the human looks for tasks to make in the decision section); offering "do it in this request" (speeding up a check is a change of its own and would widen each task). Cost if wrong: a product whose gate stays over 15 minutes never has the section read `none` until a task stands; moving it means editing two kinds and WAY-421's second paragraph.
2. **How the cycle knows an open task that speeds a check up (carried question 2).** The orchestrator judges it from the open line's name and, where that leaves it open, the linked description: it sets out to shorten that check's time. Where unsure, it proposes and names the possible line. Rejected: a fixed mark in the line's name, as the review reminder uses (a task written before this rule or in the human's own words, like the example the task gives, would be missed and a duplicate proposed at each request). Cost if wrong: a wrong pointer silences a proposal until the human notices the named task; judgments may differ between cycles.
3. **How start and end of a CI check are read.** Step 12 gives, for GitHub, `gh api` on the head's check runs with `filter=all`; the start is read only where the status is `in_progress` or `completed`; a check still running when the wait ends counts from its start to that moment. Rejected: `gh pr checks --json startedAt` (the request's present head and latest runs only); a new script (the call is one command, and a script reading host data would add a trust boundary). Cost if wrong: a time that includes queue or a missed rerun.
4. **Other gate runs beside a run that is not a local gate run:** the item says they were not counted. Rejected: running agents' commands through `gate_times.py` (rows that are no gate run would enter the times the audit compares) or extending it to count for any interval (changes a trust-boundary script and starts a new series of gate times, WAY-339). This is the point of *To do* 3 met only in part: the count stands for local gate runs alone.
5. **A CI check with no result at 30 minutes** is long only where it had run over 15 minutes by then, reading the answer to question 4 ("a check that started and lasts over 15 minutes"). One that started late and ran under 15 minutes is an unrun check with no proposal.
6. **"Once" for a stopped command** is once in *For you to decide*; *Checks* in the lower part still names it as not run, with its evidence, as every unrun check. A stopped command that a later run finished is no unrun check and takes item 18 or 19, the stopped run being its longest.
7. **What counts as one check:** the local gate whatever the tree; a CI check by name whatever the head; an agent's command by its words. The local gate and a CI check of the same command are two checks.
8. **How an agent reports it:** a line of the report only where there is such a command, no mandatory section reading `none`. Rejected: a mandatory section (every report carries it and is repaired for it, for a rare case). Cost if wrong: an omitted long command shows nowhere.
9. **Whether it can run in parallel:** the item says yes, no or not known with what that rests on; agents add what they saw. Rejected: the orchestrator studying the check's code (it reads what stages report).
10. **Placement of the text:** the threshold and the sources stand in `SKILL.md`; how the items are made stands in `long_checks.md`, read only where a run is long (WAY-256). The decision's binding sentences keep the row's meaning plus the groups; the details stand in the skill and template.
11. `plan-task` and `write-spec` unchanged: the planner runs only the size script and the spec stage runs no check. `agent-instructions/README.md` (changes of the-way with no cycle) unchanged: the row speaks of the cycle.

## Checks

On head `30811e6d`:
- `python -B elements/common/foundation_check.py` — exit 0, 0 errors.
- `python -B instruction-files/check_instructions.py <worktree>` — exit 0, 0 errors, 0 warnings (WAY-418).
- `python -B task-cycle/tracked_private_paths_check.py tracked-file-private-paths` — exit 0, 349 files, 0 listed.
- `git diff --check a1037baf HEAD` — exit 0.

Before the commits, on the same changes unless noted:
- `python -B elements/common/foundation_check.py --skip-test-citations` after the entry was written — exit 0.
- `python -B -m unittest task-cycle/test_request_check.py task-cycle/test_tracked_files_private_paths.py` — exit 0, 75 tests.
- `python -B gate/run_tests.py task-cycle` — exit 0, 620 tests, 2 skipped; `project-level` — exit 0, 302; `agent-instructions` — exit 0, 53; `product-guidelines` — exit 0, 14. One sentence of `long_checks.md` was reworded while this batch ran.
- `python -B -m unittest elements/common/test_decision_index.py elements/common/test_element_directory_contents.py` — exit 0, 45.
- `python -B -m unittest installation/test_install.py installation/test_lead_installation.py gate/test_skills_reach_the_way_sessions.py` — exit 0, 54 (224.6 s).
- A call of mine without its argument, `python -B task-cycle/tracked_private_paths_check.py` — exit 2 ("give the identifier of the invariant, once"); with the argument, exit 0.

Not run: the whole gate (the CI run on the request is the final gate); `process-audit` tests and the other tests of `elements`, `installation` and `gate` (the matches I saw for the changed paths in `process-audit` and `elements/common/test_foundation_check.py` are fixtures written in the tests).

No check command of mine ran longer than 15 minutes.

## Own-work check (WAY-164)

Requirement most likely unmet: a CI check's time is counted from its start to its end, and the instruction gives the orchestrator a way to read it that works. Check: a probe took the `gh api` command out of the text of `task-cycle/skill/SKILL.md` as written, filled in the head and ran it on two real heads of this repository, `97e0170c` and `2230b956`, then subtracted the times. Result: exit 0 on both; every row `completed`/`success` with both times; `tests-windows` 12.9 and 12.8 minutes (`2230b956`: 19:01:08Z to 19:13:58Z, the values the task quotes), `tests` 1.6 and 2.0. Not shown by it: a row that is queued or in progress, and what `started_at` holds for a queued run — none was there to read; the text therefore reads the start only by the status.

## Walk through the running product

The change alters no behaviour a user sees in a running product: it changes instructions of the cycle and one decision, no program or command of the-way, and the request description it concerns is written only by a cycle's orchestrator following them. What an orchestrator does with the new text was not tried by an agent (I dispatch none).

## Boundary answers

- Trust boundary: none of the files the part map names was altered, and no script was added. Judgment unchanged: no. For the review's knowledge: step 12 now has the orchestrator copy check names and times from the host into the record and the description.
- Irreversible operation: no.
- Open design choice: none met.
- WAY-365: no addition to code.

## For the return step and the request

- The command in step 12 rests on GitHub's check runs giving `status`, `started_at` and `completed_at`; the foundation holds no environment fact for it. I expect the return step to write it.
- The edit of `task-cycle/review/SKILL.md` and of the report forms starts a new series of the count of remarks (WAY-339).

## Reaches beyond the dispatch

- Decisions read whole: WAY-227, WAY-320, WAY-36, WAY-293, WAY-390 (for the entry's relations, the backlog name in a public request, the place of the rule, the exemplar script), WAY-308, WAY-95, WAY-379, WAY-418 (cleaning of note titles, glossary test, guidelines scope, instruction-file warnings).
- The entry's own reading, as `elements/decisions/skill/SKILL.md` gives: `read.md`, `decide_entry.md`, `elements/decisions/template.md`, `elements/common/way_of_working.md`, `elements/common/rules.md`, and the index of decisions by `decision_index.py` for the sections The course of a task cycle, The work of a cycle's agents, The request and the human, Scripts and the gate, with `--part task-cycle`.
- `task-cycle/skill/return_step.md`, `blocked_finding.md`, `reserved_return.md` (whether the variants inherit step 13); `task-cycle/plan/SKILL.md`, `task-cycle/skill/planning.md`, `task-cycle/spec/SKILL.md` in part and by search (whether those stages run checks); a search of `foundations/environment_facts.md` for check runs.
- GitHub, read only: `gh pr checks --help` and the check runs of three commits of this repository.
- `git fetch origin foundations` and its decision numbers (next free number: 421).

## Working copies

`.runs/author/` of the worktree held scripts of my edits, the probe, the decision index and test logs; removed. No worktree or clone was made. Nothing remains.

## Other places that state what changed

Searched: `30 minutes`, `30-minute`, `each check by name`, `a report missing either`, `request_template` and item numbers in scripts and skills, `Verification` in scripts, and the places that list the kinds of items or the answers by kind.
- Changed: `task-cycle/skill/request_template.md` (intro of *Fix or let through*, item 4, *Checks*, "What an item carries"); `task-cycle/record_template.md` (*Verification*: what a check and the CI result row hold); `task-cycle/skill/correction.md` (what the edit after CI writes); `task-cycle/skill/SKILL.md` (paragraph on reports, step 12, step 13).
- Left, since what they state still holds: `agent-instructions/README.md` (wait for CI in a change with no cycle); `task-cycle/skill/SKILL.md` step 12 on a run with no result within 30 minutes, and WAY-160 on the same; `correction.md` and the variants table of the template on which items "do it in this request" runs (item 18 offers a task only); the list in WAY-287's first paragraph (its base list, which another decision adds to).

**Unread material:** the section "The request and the human" of the decision log, into which the entry goes, was read in part: WAY-227, WAY-287, WAY-288, WAY-289 and WAY-300 whole, WAY-294, WAY-295 and WAY-316 by their index lines. The guideline files were not read: the change writes no code and no test, so the handoff's condition for them is not met. Everything else the handoff names: none unread.

**Searches not found or unclear:**
- What the field `started_at` of a GitHub check run holds while the run is still queued: not found; no queued run was there to read, and the task says it was not checked.
- Which holds for *Rejected* of an entry that carries a row of *Settlements to record* but is marked `the cycle's` only for an added pair and paragraph: `elements/decisions/template.md` gives one rule for the entry of a row (the ways the row's source keeps) and another for an entry marked `the cycle's` (`unknown` unless a statement of the human names the ways). I took the row's kept ways, which the source gives as chosen in the human's name.
