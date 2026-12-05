PASS 30811e6d0455da8b9935ca15000e8bbfa06081ea

# Review of the whole change — task cycle `long-check-alarm`

Range: base `a1037baf8e346d9c380299f8d77023628953950d`, head `30811e6d` (`059eda36`, `30811e6d`).
`git rev-parse HEAD` in the reviewed worktree gave `30811e6d0455da8b9935ca15000e8bbfa06081ea`, the
head of the dispatch. One author, no plan, so no slices; this is the only review the change gets.

## Findings

### Critical

none

### Important

none

### Minor

All five lie within the task. None blocks.

1. **`task-cycle/skill/SKILL.md:770-774` (step 12) — the list of reasons for "no result" leaves out
   the case this change adds.** The sentence still reads "A run that gives no result within the 30
   minutes — no check starts, a check stands in a queue, or the host does not answer — is a check
   that did not run … write into *Checks* that CI did not answer and the gate ran on your own
   system". The same step now counts a check that started and is still running when the wait ends
   ("a check still running when you stop waiting counts from its start to that moment"), and
   `long_checks.md:17-18` has item 4 say "had run 18 minutes with no result when the cycle stopped
   waiting". The task's *Context* names this exact sentence as what treats such a check like a
   queue or a host failure. Left unchanged, the description says both "CI did not answer" in
   *Checks* and "had run 18 minutes" in item 4 about the same check. The human reads two accounts of
   one run, and the first one is false: CI answered, and the check is long. It is Minor because item
   4 gives the human the correct facts and the 30-minute wait stays unconditional, so the cycle
   behaves correctly. The fix is one clause in the list: "or a check that started has not ended".
   The author's report lists this sentence under "Left, since what they state still holds". WAY-160's
   binding sentence has the same list, but it covers the local run that replaces CI, which still
   holds, so the decision needs no change.

2. **`foundations/decisions.md:8681-8684` (WAY-421, second paragraph) — no example covers the
   paragraph on groups.** The pair at `foundations/decisions.md:8690-8706` covers each case of the
   first paragraph and the "save" clause ("a measurement an agent stopped after 30 minutes stands
   once, as a check that did not run, with the proposal"). It has no case for where the proposal
   and the line stand: the proposal under *Fix or let through*, the line under *You accept by
   merging*. No test holds the paragraph either, so a later change that moves item 18 or 19 to
   another group cannot be measured against the decision except by reading its sentence. The writer
   added that paragraph itself and marked the entry `the cycle's`. WAY-419 makes this Important only
   where the base or the foundation step gave the part a test or a pair, and neither did, so it is
   Minor. Suggested complies/violates additions: "the proposal stands under *Fix or let through* and
   the line under *You accept by merging*" / "the line that points to an open task stands under *Fix
   or let through* with a question".

3. **`task-cycle/skill/request_template.md:378-381` (item 19) and WAY-421's second paragraph — a
   line that waits for no answer keeps the human's section from reading `none`.** Item 19 points to
   an open task and asks nothing, yet it stands in *For you to decide*. That section's `none` means
   "nothing below waits for a yes" (WAY-287, and WAY-289's rationale). While a product's gate stays
   over 15 minutes and its speed-up task is open, the section of every request holds item 19 and
   never reads `none`. A human who merges on a `none` loses that signal for as long as the task
   stays open, possibly many requests. WAY-287 lets a decision add a kind to a group it names, so
   this is no contradiction. WAY-300 already has the closer pattern: where its backlog line stands,
   a sentence in *How to merge* "points to it and does not urge". The author rejected *How to merge*
   because "that part asks nothing", but item 19 asks nothing either. Placement was a question the
   task carried to the cycle (its first *Question carried to cycle*), so it is the cycle's choice
   for the human to see. I recommend the WAY-300 form for item 19 (a sentence in *How to merge*) and
   keeping item 18 where it is. Cost: two lines of the template and WAY-421's second paragraph.

4. **`task-cycle/skill/long_checks.md:19-21` — the count of other gate runs is given only for local
   gate runs.** *To do* 3 lists, for each long check, "ile innych przebiegów bramki szło obok" (how
   many other gate runs went alongside it). The change gives that count for local gate runs alone. A
   CI check or an agent's check command gets "not counted". The author says so ("This is the point
   of *To do* 3 met only in part", choice 4). For CI the count means nothing, since CI runs on the
   host's runners. For an agent's command — the motivating case of the task, a measurement an
   agent runs for 23 minutes on one core — the human cannot tell whether other gates slowed it. It
   is Minor and not a missed requirement: *To do* 1, which says what the cycle measures, asks for
   the count only for the run `gate_times.py` measures, and question 3, which *To do* 3 cites, asks
   only about gate runs. Since this narrows a *To do* point, the request should show it to the human
   as a choice of the cycle (item 5).

5. **`task-cycle/skill/long_checks.md:10-13` — one test suite can raise up to three items.** By the
   grouping rule, the local gate, the CI check `tests` and the CI check `tests-windows` are three
   checks, though in the-way all three run the same command (WAY-16). A slow suite therefore gets up
   to three items 18 in one request, each proposing a task to speed up the same suite. Once the task
   stands, it gets up to three items 19. Question 5 chose "raz" (once) so that "człowiek dostaje to
   samo pytanie dwa razy" (the human gets the same question twice) does not happen. That case is
   narrower, but its reason applies here. The author chose this on purpose (choice 7). A rule that
   merges the checks running the product's one gate command into one item, with each run's time
   listed, would keep the human's question single.

## Declined to judge

- An environment fact for GitHub check runs giving `status`, `started_at` and `completed_at`, which
  step 12 relies on: this is the return step's work (WAY-11), and the author's report hands it on.
  This range holds no return step.
- That editing `task-cycle/review/SKILL.md` starts a new series of the count of remarks (WAY-339):
  it is a fact of the audit, which `process-audit/version_analysis.py` detects by directory, and no
  defect of this change.
- A CI check that started late and had run under 15 minutes when the wait ended is never read again,
  so its full length stays unknown even after the local gate that follows. Question 4 settled when
  such a check raises an alarm, and re-reading it later is something the task does not ask for.

## Coverage of the task

- *To do* 1: met. Local gate runs come from `gate_times.md`, unchanged. CI checks are read at step 12
  (`SKILL.md:750-756`) and in a correction (`correction.md:71-73`), counted from start to end, with
  no time in the queue.
- *To do* 2: met for every agent of the cycle that runs check commands (`change/SKILL.md:198-201`,
  `review/SKILL.md:200-203`). Spec, plan and foundation-step agents run no long checks; I searched
  their methods for runs.
- *To do* 3: met, except the count of other runs for anything other than a local gate run (Minor 4).
- *To do* 4: met (`long_checks.md` "An open task that speeds the check up", item 19, and "the
  backlog was not checked").
- *To do* 5: met (`long_checks.md` "A check that did not run", `request_template.md:253-257`).
- Row 1 of *Settlements to record*: WAY-421, faithful to the row. Its *Rejected* is faithful to the
  ways not chosen of questions 1, 3, 4 and 5, with loop2 described in general terms. Its rationale
  matches the sources. The added second paragraph and pair are marked `the cycle's` in the author's
  report.
- Reserved choice: none taken. No trust-boundary file was changed (`task-cycle/gate_times.py` is
  untouched), and no script or test was changed or added.
- Author's own-work check (WAY-164): it tests a weak point (the CI time read as the text gives it)
  and would catch a wrong command. It does not cover the orchestrator's judgment of the backlog or
  the grouping, which no check short of a cycle can reach.
- Walk: the author's judgment that no behaviour a user sees in a running product changes agrees with
  the diff, which changes only instructions and one decision.

## Checks

- `python -B instruction-files/check_instructions.py` in the reviewed worktree, on the head —
  exit 0, 0 errors, 0 warnings, 5 info.
- `python -B elements/common/foundation_check.py` — exit 0, 0 errors.
- `python -B task-cycle/change_file_sizes.py a1037baf8e346d9c380299f8d77023628953950d 30811e6d` —
  exit 0. Eight files, +177 lines. `task-cycle/skill/SKILL.md` grows from 985 to 1007 lines,
  `request_template.md` from 584 to 599, and `long_checks.md` is new with 62. All are instruction
  files, not code.
- The size test of `### Size of a function and a file` was not run in base and head worktrees. The
  rule (WAY-385) covers the functions and files of the-way's scripts, and the range changes no script
  or module, so both runs would give the same result.
- `python -B gate/run_tests.py task-cycle` — exit 0, 620 tests, 2 skipped (157.9 s).
- `python -B gate/run_tests.py agent-instructions` — exit 0, 53 tests (15.5 s).
- A manual check of step 12's command as written:
  `gh api "repos/{owner}/{repo}/commits/2230b956/check-runs?filter=all&per_page=100" --jq '.check_runs[] | [.name, .status, .conclusion, .started_at, .completed_at] | @tsv'`
  — exit 0. `tests` ran 19:01:08Z to 19:03:07Z and `tests-windows` 19:01:08Z to 19:13:58Z, both
  `completed`/`success`.
- A manual check of what `started_at` marks: for each of those check runs,
  `gh api "repos/{owner}/{repo}/actions/jobs/<id>"` gave `created_at` 19:01:06Z and `started_at`
  19:01:08Z, equal to the check run's `started_at`. On this one sample, the check run's start is the
  job's start, after its 2 s in the queue, and not its creation. That supports reading the start as
  the end of the queue, but a 2 s queue is weak evidence.
- `git status --short` after all runs: empty. The reviewed worktree was not changed.

No check command of mine ran longer than 15 minutes.

## Reaches beyond the dispatch

- GitHub, read only: the check runs of commit `2230b956` and the Actions jobs behind them, to verify
  step 12's command and what `started_at` marks.
- `process-audit/version_analysis.py` and `process-audit/SKILL.md` by search: whether a change of the
  reviewer's instructions needs a manual entry for a new series of remarks. It does not.
- `task-cycle/request_check.py` by search: whether the form check holds the answers of an item
  under *Fix or let through*. It holds only the group headings.
- `task-cycle/gate_times.py` by search: the column *Other gate runs at the same time*, which
  `long_checks.md` names.

## Working copies

`.runs/review-whole/` of the worktree held the decision index of my selection (`decision_index.md`),
the list of sections, the diffs of the range, the output of the foundation check and the logs of the
two test runs. I removed it before returning. Nothing remains. I made no worktree or clone.

**Unread material:** I read 10 decisions of the index of my selection whole: WAY-160, WAY-255,
WAY-287, WAY-289, WAY-300, WAY-350 and WAY-421 among the 48 listed in full, and WAY-12, WAY-17 and
WAY-256 from the 157 listed by heading. I read the index of the whole selection.

The selection: the sections "The course of a task cycle", "The work of a cycle's agents", "The
request and the human", "Scripts and the gate" and "Process audit"; the parts `task-cycle`,
`decisions` and `product-guidelines`; and the decisions WAY-255, WAY-160, WAY-350, WAY-287, WAY-107,
WAY-140 and WAY-308. I read the part-map entries `decisions`, `task-cycle` and `product-guidelines`
whole.

No decision bearing on the change stayed unread. I did not read the guideline files
`guidelines/coding.md`, `guidelines/coding-*.md` and `guidelines/testing.md`. The change writes no
code and no test, only instruction files and a decision, so by `product-guidelines/reading.md` none
applies.

**Searches not found or unclear:**
- Whether GitHub's `started_at` of a check run that is still `queued` holds a value, and whether a
  check run's `started_at` marks the end of the queue in every case: unclear. One sample of two
  check runs agreed with the job's start, 2 s after its creation. No queued run was there to read.
