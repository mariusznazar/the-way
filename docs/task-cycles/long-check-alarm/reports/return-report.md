# Report of the return step — task cycle `long-check-alarm`

**Status:** done

## Commits and files

Range `704a25f8..4b2325c2`.

- `4b2325c2` Record how a cycle knows an open task that speeds a check up and the GitHub check-run times it rests on, and count the orchestrator's own timed checks
  - `foundations/decisions.md` +20 -7 (WAY-421)
  - `foundations/environment_facts.md` +6 -0 (`github-check-run-times`, new)
  - `task-cycle/skill/SKILL.md` +4 -4 ("Long checks")
  - `task-cycle/skill/long_checks.md` +13 -12
  - `task-cycle/record_template.md` +7 -6 (*Verification*)

## Entries compared with the code

| Entry | Result |
|---|---|
| WAY-421 (written by the change) | One mismatch, corrected in the code: its first sentence takes in a check command "of the cycle", while the skill read only the times that agents' reports give. `SKILL.md` ("Long checks"), `long_checks.md` (grouping) and `record_template.md` now take in a check command the orchestrator runs beside the gate and times. The rest matches: the threshold and the stop, slowed runs, the proposal with parallel or not, the line in *How to merge*, the join with a check that did not run, and no rule in the testing guidelines or their template (not touched by the change). The entry gained a third paragraph, below. |
| WAY-255 (named by the task) | Matches. The two methods keep the wait and the stop at 30 minutes and add that the agent notes when it starts a command and gives its time. |
| WAY-160 (named by the task) | Matches. The gate stays the CI run on the last head, the local run still replaces a run with no result after 30 minutes, and the description says CI did not answer. Step 12 now names "a check that started has not ended" among the ways of no result, which the entry's list does not name; left as it is, since the entry's rule is "gives no result", which covers it, as the finding of the whole-change review that asked for the clause also judged. |
| WAY-350 (named by the task) | Matches. `task-cycle/gate_times.py` is unchanged; the change reads its file, and what the audit compares is as it was. |
| WAY-287 | Matches: item 18 is a kind added to the named group *Fix or let through* and listed in the template; the line for an open task is no item of the section. |
| WAY-289, WAY-408 | Match: item 18 asks only about a task; item 4 keeps its answers; the walk's errors are untouched. |
| WAY-300 | Matches: *How to merge* still ends with the reminder; the long-check line stands before it. |
| WAY-107, WAY-140, WAY-308, WAY-320 | Match: the cycle reads the backlog, takes "open" from the rules of the task place, writes no line, and names a task with no path, note link or note title. |
| WAY-339 | Matches: no script that measures changed; the edit of the reviewer's method starts a new series of the count of remarks, as the entry gives. |
| Invariants `command-runner-passes-exit-code`, `gate-times-refuses-impossible-entry`, `audit-series-script-paths`, `blocked-request-label` | Hold: no script changed, and the label of the record template is as it was (`project-level/test_blocked_request_line.py` passes). |
| Part map `task-cycle`, `decisions` | Match: the new file `task-cycle/skill/long_checks.md` falls in `task-cycle/**`; the dependency on `project-level` is listed; no trust boundary added. No change. |

**Own search by the names and words the change adds** (decisions, invariants, glossary, part map, environment facts): `long check`, `long_checks`, `check-runs`, `check run`, `started_at`, `completed_at`, `15 minutes`, `gate_times`, `in parallel`, `How to merge`, `open task`, `check command`, `runs long`, `longest`, and the binding sentences that speak of the backlog. Beyond the entries above: WAY-390 (`gate_times.py` as exemplar, unchanged), WAY-288 (the block repeats *How to merge*, so the new line too), WAY-154 and WAY-372 (work side by side, another matter), WAY-38, WAY-206 and WAY-309 (the words only, another matter), WAY-101, WAY-24 and WAY-215 (backlog, no rule of finding a line). No collision.

## Entries written or corrected

### WAY-421 — corrected; mark `the cycle's` (carries row 1)

Added: a third paragraph, how the cycle knows an open task that speeds a check up — a choice of the change that binds after the merge (the task's second *Question carried to cycle*), with a real cost, since a fixed mark in the line's name, as the review reminder uses, could reasonably be proposed; WAY-421 already answers its question in part, so it is a part of that entry. *Based on*: `github-check-run-times`. *Relations*: derives from WAY-107 added. One sentence added to the rationale; the pair extended for the new paragraph. *Rejected* unchanged. `long_checks.md` names the decision at that rule.

- Meaning, English: where a gate run, a started CI check or a check command of the cycle lasts over 15 minutes, slowed ones included, or is stopped after 30, the request shows it with a proposal of a speed-up task that says which check is long and whether it can run in parallel, or with one line pointing to an open task that already speeds it up, and the testing guidelines hold no rule of it; the proposal stands under *Fix or let through*, the line in *How to merge*, and a check shown as not run carries either in its own item; an open backlog line counts as such a task where it sets out to shorten that check's time, judged from its name and where needed its linked description, with no fixed mark, and in doubt the request proposes the task and names the line.
- Po polsku: gdy przebieg bramki, sprawdzenie CI, które wystartowało, albo polecenie sprawdzenia w cyklu trwa dłużej niż 15 minut (także spowolnione) albo zostaje przerwane po 30 minutach, prośba o scalenie pokazuje to z propozycją zadania na przyspieszenie, które mówi, które sprawdzenie jest długie i czy da się je zrównoleglić, albo jedną linią wskazuje otwarte zadanie, które je przyspiesza, a wytyczne testowania nie mają o tym reguły; propozycja stoi w grupie „Fix or let through”, wskazanie w „How to merge”, a sprawdzenie pokazane jako niewykonane niesie jedno z nich w swojej pozycji; otwarta linia listy zadań liczy się jako takie zadanie, gdy zamierza skrócić czas tego sprawdzenia — po nazwie, a gdy ona nie rozstrzyga, po opisie, do którego linkuje, bez stałego znacznika — a w razie wątpliwości prośba proponuje zadanie i wskazuje tę linię.
- The pair as the entry now holds it, word for word:
  - complies: a request whose CI run holds a check that ran 22 minutes after it started proposes, under *Fix or let through*, a task that names the check and says whether it can run in parallel; a run of the gate of 19 minutes beside two other runs of it is shown all the same, with the two runs given; a check that waited 25 minutes in a queue and then ran 5 raises nothing; a measurement an agent stopped after 30 minutes stands once, as a check that did not run, with the proposal; where an open task of the backlog already shortens the check, one line in *How to merge* points to it, asks nothing and no task is proposed; where the backlog cannot be read, the request proposes the task and says that the backlog was not checked; a line that sets out to run a measurement on several cores, written in the human's own words, is taken for the open task that speeds that measurement up; where the cycle cannot tell whether a line covers a check, the request proposes the task and names the line;
  - violates: a request says nothing of a check of 20 minutes because other runs slowed it; the time a check spent in a queue counts toward its 15 minutes; the request proposes a new task while an open one speeds the check up; the line that points to an open task stands under *Fix or let through* with a question; a stopped command stands both as a check that did not run and as an item of its own; the template of the testing guidelines gets a field for how long a check may last before a merge; a line counts as the open task only where its name holds a fixed phrase; the request points to a task that makes the check longer in place of proposing one.

### Environment fact `github-check-run-times` — new; mark `the cycle's`

On GitHub, a check run holds its current status, such as `queued`, `in_progress` or `completed`, the time it began in `started_at` and the time it completed in `completed_at`.

- Meaning, English: GitHub gives for each check run its status and the times it began and completed.
- Po polsku: GitHub podaje dla każdego sprawdzenia jego stan (np. w kolejce, w toku, zakończone) oraz czas rozpoczęcia i zakończenia.
- Why written: step 12 of the cycle skill counts a CI check from its start to its end and reads the start only by the status; were this false, WAY-421's counting of a started check without its queue would be in question. WAY-421 names it in *Based on*.
- Source: the GitHub REST page "check runs", the four passages under "Create a check run", with the Internet Archive capture of 2026-12-04; read 2026-12-05.
- The call's parameter `filter=all`, which step 12 also uses, is no fact: were it otherwise, the command would miss a rerun, and no decision would be in question.

## Where each settlement went

- Row 1 of *Settlements to record* → decision **WAY-421**, section **The request and the human** of the decision log.
- Projected entries: none.
- Choice "how the cycle knows an open task" → the third paragraph of WAY-421.
- Choice "where the alarm stands" → the second paragraph of WAY-421 (written with the change and its fix).
- Environment fact → `github-check-run-times`.
- The other choices of the change and the fix stay in the skill or template that holds them, each with its reason there, and as rows of the questions table: the gate as one check across systems; the start of a CI check read only by its status and a running one counted to the moment the wait ends; other gate runs counted for local gate runs alone (the reason added to `long_checks.md` in this step); the report line only where a command is long; parallel yes, no or not known; a stopped command that a later run finished; the file `long_checks.md` beside the skill.
- Invariants: none written; no rule for one is set by the task, a decision or the human.
- Glossary: none. `long check` is used for a run over 15 minutes or stopped at 30; the skill, the template and the methods give the figure or point to "Long checks" where they use it, and WAY-421 states the figure in its own sentence, so no sentence of the files reads wrongly for a reader who takes the word as the field does (WAY-95). No term is used against its entry.
- Part map: no change.

## Checks

- `python -B elements/common/foundation_check.py` — exit 0, 0 errors (before the commit and on `4b2325c2`).
- The passages of the fact, checked mechanically as `elements/environment-facts/skill/write.md` gives: `curl -sSL` of the page and of `https://web.archive.org/web/20261204103343/https://docs.github.com/en/rest/checks/runs`, each HTTP 200, into `.runs/author/download/`; a script under `python -I -B` split each page into its text blocks and found each of the four passages as a whole block under `Parameters for "Create a check run"` on both pages (one match each). The capture was picked from the CDX index: `https://web.archive.org/cdx/search/cdx?url=docs.github.com/en/rest/checks/runs&output=json&filter=statuscode:200&fl=timestamp,original,statuscode&limit=-6`, whose last row is 20261204103343.
- `python -B task-cycle/tracked_private_paths_check.py tracked-file-private-paths` — exit 0, 349 files, 0 listed.
- `python -B instruction-files/check_instructions.py <worktree>` — exit 0, 0 errors, 0 warnings.
- `git diff --cached --check` — exit 0.
- `python -B -m unittest project-level/test_blocked_request_line.py elements/common/test_decision_index.py` — exit 0, 35 tests.
- `python -B gate/run_tests.py task-cycle` — exit 0, 620 tests, 2 skipped.

Not run: the whole gate (the CI run on the request is the final gate) and the other test directories. No check command of mine ran longer than 15 minutes. No walk: the return step changes no behaviour a user sees in a running product.

## Reaches beyond the dispatch

- `elements/environment-facts/skill/SKILL.md`, `read.md`, `decide_entry.md`, `draft.md`, `write.md` and `elements/environment-facts/template.md`, as the fact's writing gives; the GitHub facts of `foundations/environment_facts.md` as examples.
- Decisions read for hits of the searches: WAY-154 and WAY-372 whole; WAY-38, WAY-206, WAY-309, WAY-390 and WAY-288 at the matching passages; the sentences of WAY-101, WAY-24 and WAY-215 that speak of the backlog.
- Outside the repository, read only: the GitHub REST page on check runs and the Internet Archive's index and one capture of it.

## Working copies

`.runs/author/` of the worktree held my scripts, the two downloaded pages and the index answer in `.runs/author/download/`, and test logs; removed (made again for one search of the foundation, and removed again). No worktree or clone was made. Nothing remains.

## Other places that state what changed

Searched: the places that say which check commands' times the cycle reads (`agent's report gives`, `command of agents`, `reports give`) and WAY-421's *Based on* and *Relations*.
- Changed: `task-cycle/skill/SKILL.md` ("Long checks"), `task-cycle/skill/long_checks.md` (grouping), `task-cycle/record_template.md` (*Verification*).
- Left: the report bullets of `task-cycle/change/SKILL.md` and `task-cycle/review/SKILL.md`, which tell an agent what its own report gives and stay true.

**Unread material:** none. The frozen task, my reports, `task-cycle/skill/foundation_step.md`, the decisions of my first handoff and the part-map entries of `task-cycle` and `decisions` were read at the first stage and not read again whole.

**Searches not found or unclear:**
- What the field `started_at` of a GitHub check run holds while the run is queued: the REST page says "The time that the check run began" under the parameters that create a run and says nothing of a queued run.
