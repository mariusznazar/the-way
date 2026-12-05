# Report of correction 1, for the human's remarks — task cycle `long-check-alarm`

**Status:** done

## Commits and files

Range `9ab95ff97fa5e0d93a5aeddfd156a28bf0209c1c..f502cffcd0619c207629e92eec295a52e91b1f59`.

- `f502cffc` Say that CI gave no result of a started check, give the orchestrator's own timed checks a row in the record and quote the field names of the check-run fact
  - `foundations/decisions.md` +18 -8 (WAY-160)
  - `foundations/environment_facts.md` +1 -1 (`github-check-run-times`)
  - `task-cycle/skill/SKILL.md` +6 -2
  - `task-cycle/skill/request_template.md` +11 -6
  - `task-cycle/skill/long_checks.md` +6 -4
  - `task-cycle/record_template.md` +8 -3
  - `agent-instructions/README.md` +4 -3

## The remarks, each as made and how

### 1, first gap — a started CI check with no result after 30 minutes is no longer called unanswered; one account of the run — made

- **WAY-160 had to change.** Its binding sentence had the description say that CI did not answer of every run with no result, a started check among them, so the remark could not hold beside it. The change reaches only the case the remark speaks of: where a check that started has not ended, the description says, wherever it speaks of that run, that CI gave no result in those 30 minutes and how long each such check had run. A run that does not start, stands in a queue or whose host does not answer keeps "CI did not answer", and the wait, the local run and the blocked request are as before. I judge that the change goes no further than the remark and the task settle, so no question arises.
- `task-cycle/skill/SKILL.md`, step 12: what *Checks* says of such a run, and that the same words stand wherever the description speaks of it, its item of *For you to decide* among them.
- `task-cycle/skill/request_template.md`: item 4 says it in the words of *Checks*, whether or not the check is long, and never that CI did not answer; *Checks* gives the other sentence for such a run.
- `task-cycle/skill/long_checks.md`: the example of how long a still running check lasted, and what item 4 says of a check of CI.
- `task-cycle/record_template.md`: the row of the original record for a run with no result, which now also holds how long each such check had run, so a later session has it.
- `agent-instructions/README.md`: the same wording for a change of the-way with no cycle, and "where CI gives no result" in "Check the change".
- A choice within the remark: where one check of a run started and has not ended while another never started, "CI did not answer" is not said of that run, since CI answered for the first; the check that never started is still named as one that did not run. Rejected: both sentences for one run, which gives the two accounts the remark ends. Cost if wrong: one sentence in WAY-160 and step 12.

### 1, second gap — where the leading agent writes the time of a check command it runs and times itself — made

- `task-cycle/record_template.md`, *Verification*: a check command the orchestrator runs and times itself that takes longer than 15 minutes stands with that time, which the orchestrator writes into the row of that command once it ends, so that a later session writing the description finds it.
- `task-cycle/skill/SKILL.md`, "Long checks": "noting its start and end" now goes on to say that a time over 15 minutes is written into its row of *Verification* once it ends.

### 2 — the GitHub fact names fields its passages did not hold — made, by quoting passages that hold them

- `foundations/environment_facts.md`: the four passages are replaced by three, each the whole table cell under "Create a check run" that holds a field's name with its description (`status string …` with its default and values, `started_at string …`, `completed_at string …`); the template takes a table cell as one run of text. Read 2026-12-05, same page and same archived copy. The sentence of the fact is unchanged, so nothing resting on it changes. The review's probe split a cell at its inner paragraphs, which is why the names showed as blocks of their own.

### Items 2–8 under *You accept by merging*

Accepted; nothing they describe changed. WAY-421 is unchanged, and so is the sentence of `github-check-run-times`.

## Foundation entries, for the request

- **WAY-160**, an approved decision edited for the remark; mark `the cycle's` (the wording and the added examples are mine).
  - Meaning, English: where the CI run gives no result within 30 minutes, the orchestrator runs the gate itself and the description says so; of a check that had started and not ended it says that CI gave no result in those 30 minutes and how long the check had run, the same wherever it speaks of that run, and not that CI did not answer.
  - Po polsku: gdy przebieg CI nie daje wyniku w 30 minut, agent prowadzący sam uruchamia testy i opis prośby to mówi; o sprawdzeniu, które wystartowało i się nie skończyło, opis mówi, że CI nie dał wyniku w 30 minut i jak długo to sprawdzenie trwało — tak samo wszędzie, gdzie o tym przebiegu mówi — a nie, że CI nie odpowiedział.
  - The binding sentence, as it now reads: "Where the run gives no result within 30 minutes of the push — it does not start, it stands in a queue, a check that started has not ended or the host does not answer — the orchestrator runs the gate itself on the tree of that head, and the description says that the gate ran on the cycle's own system and, wherever it speaks of that run, that CI did not answer or, where a check that started has not ended, that CI gave no result in those 30 minutes and how long each such check had run; a request the cycle leaves blocked for unfinished code is out of that wait, its description saying that the result of the CI run stands on the request's page and was not waited for."
  - The pair, what changed in it, word for word. In *complies*, "the run gives no result 30 minutes after the push" became: "no check of the run has started 30 minutes after the push, the orchestrator runs the gate on the tree of that head and the description says that CI did not answer and that the gate ran on the cycle's own system; a check that started 12 minutes after the push still runs at the 30th, and every place of the description that speaks of the run says that CI gave no result in 30 minutes and that the check had run 18 minutes". In *violates*, the end became: "the cycle waits beyond 30 minutes for a run that gives no result, or stops for it, or the description keeps silent that CI gave no result; the description says that CI did not answer of a check that started and still ran, or gives that run as unanswered in one place and as running in another."
  - One sentence added to the rationale, why the started case is told apart. *Rejected*, *Relations* and *Based on* unchanged.
- **`github-check-run-times`**: passages replaced, sentence unchanged; mark as before.

**Search of the foundation (WAY-33)** for the reworded WAY-160: every decision that names WAY-160 or holds `did not answer`, `does not answer`, `no result`, `CI answer`, `CI did`, `unanswered CI` or `the host does`; the invariants, glossary, part map and environment facts searched for `WAY-160`, `did not answer`, `no result`. WAY-16, WAY-162, WAY-261, WAY-269 and WAY-421 name WAY-160 and none states what a description says of a run with no result; the other hits concern other matters. No test holds a sentence of WAY-160 by a line `decision:`. No other entry changed.

## Checks

On the staged tree of `f502cffc` (the foundation check again on the commit):
- `python -B elements/common/foundation_check.py` — exit 0, 0 errors.
- `python -B instruction-files/check_instructions.py <worktree>` — exit 0, 0 errors, 0 warnings.
- `python -B task-cycle/tracked_private_paths_check.py tracked-file-private-paths` — exit 0, 349 files, 0 listed.
- `git diff --cached --check` — exit 0.
- `python -B -m unittest task-cycle/test_request_check.py` — exit 0, 74 tests.

Before the last rewording of one sentence of `request_template.md`:
- `python -B gate/run_tests.py task-cycle` — exit 0, 620 tests, 2 skipped.
- `python -B gate/run_tests.py agent-instructions` — exit 0, 53 tests.
- `python -B -m unittest project-level/test_blocked_request_line.py elements/common/test_decision_index.py` — exit 0, 35 tests.

The fact's passages, checked mechanically: `curl -sSL` of https://docs.github.com/en/rest/checks/runs and of https://web.archive.org/web/20261204103343/https://docs.github.com/en/rest/checks/runs into `.runs/author/download/`, each HTTP 200; a script under `python -I -B` took the passages from the fact's entry and the text of every table cell under `Parameters for "Create a check run"` of each page: 3 passages, each equal to exactly one cell on both pages, and `status`, `started_at` and `completed_at` each opening one of them.

Not run: the whole gate (the CI run on the request is the final gate) and the other test directories. No check command of mine ran longer than 15 minutes.

## Own-work check (WAY-164)

Requirement most likely unmet: one account of the same run — some place still has the description call a started check unanswered. Check: `git grep -n -i "CI did not answer\|CI does not answer\|called unanswered\|no result when the cycle" -- . ':!docs/task-cycles'` after the edits. Result: what remains is WAY-160's sentence and its complying example for a run none of whose checks started, step 12 and the record template, each beside the words for a started check, item 4 of the template forbidding it, and the template's *Checks* sentence with its replacement for a started check. The search reads line by line, so the places where the words break across two lines, WAY-160's violating example and the README, I read in the diff: the first forbids it, the second gives the words for a started check beside it. Read by hand; no agent was run on the text.

## Reaches beyond the dispatch

- A search of the decision log for the entries that name WAY-160, with the sentences of the hits.
- The review's probe and its output, which the handoff names, read in part (the head of the output).
- Outside the repository, read only: the GitHub REST page on check runs and its archived copy.

## Working copies

`.runs/author/` of the worktree held my scripts, the two downloaded pages in `.runs/author/download/` and test logs; removed. No worktree or clone was made. Nothing remains.

## Other places that state what changed

Searched: `did not answer`, `does not answer`, `not answer`, `unanswered`, `no result when the cycle`, `decision: WAY-160`, and the places that say where the orchestrator's timed checks stand.
- Changed: WAY-160 (binding sentence, pair, rationale); `task-cycle/skill/SKILL.md` (step 12, "Long checks"); `task-cycle/skill/request_template.md` (item 4, *Checks*); `task-cycle/skill/long_checks.md`; `task-cycle/record_template.md` (*Verification*, both gaps); `agent-instructions/README.md` ("Check the change", "Integrate into `foundations`").
- Left: `task-cycle/skill/correction.md` on the wait after a correction, which has the description say it "as that step gives"; the hits of `unanswered` and `does not answer` elsewhere, which concern questions, readings or the audit and no CI run; WAY-160's *Rejected* and the records of earlier cycles.

**Defects left uncorrected:** none.

**Unread material:** `reports/review-return-probe-fact-context.txt`, the output of the review's probe, read in its first 3,000 characters. The invariants and the part-map entries `task-cycle` and `decisions` the handoff names, the frozen task and the decisions WAY-421, WAY-255, WAY-287, WAY-420, WAY-33, WAY-12 and WAY-419 were read at the earlier stages of this session and not read again whole; WAY-160, WAY-30, WAY-114, WAY-82, WAY-364 and the part-map entries `environment-facts` and `agent-instructions` were read or read again for the correction.

**Searches not found or unclear:** none.
