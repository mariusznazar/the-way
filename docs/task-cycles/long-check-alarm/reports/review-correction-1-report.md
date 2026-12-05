FAIL f502cffcd0619c207629e92eec295a52e91b1f59

# Review of correction 1 — task cycle `long-check-alarm`

Range `9ab95ff97fa5e0d93a5aeddfd156a28bf0209c1c..f502cffcd0619c207629e92eec295a52e91b1f59`, one commit
(`f502cffc`); `git rev-parse HEAD` in the worktree is `f502cffcd0619c207629e92eec295a52e91b1f59`, the
head given. Method: `task-cycle/review/SKILL.md` with `task-cycle/review/fix.md` (a correction made for
the human's remarks: the remarks take the findings file's place).

## Findings

### Critical

none

### Important

1. **WAY-160's binding sentence now extends "wherever it speaks of that run" to a run none of whose
   checks started, which the remark did not ask for, the author's stated meaning does not hold and
   the instructions do not carry out.** (within the task)

   Place: `foundations/decisions.md:2991-2994`, against `task-cycle/skill/SKILL.md:775-778`,
   `task-cycle/skill/request_template.md:254-256` and `:513-516`, and the meaning the correction
   report gives for the request.

   The sentence as reworded: "the description says that the gate ran on the cycle's own system and,
   wherever it speaks of that run, that CI did not answer or, where a check that started has not
   ended, that CI gave no result in those 30 minutes and how long each such check had run". The
   clause "wherever it speaks of that run" stands before the disjunction, so it governs both
   alternatives: for a run that never started, or stood in a queue, or whose host did not answer,
   the description must now say "CI did not answer" in every place that speaks of that run, an item
   4 of *For you to decide* among them. Before the correction the sentence asked only that "the
   description says that CI did not answer", which *Checks* alone meets.

   The files do not do what the new sentence requires for that case:
   - step 12 (`task-cycle/skill/SKILL.md:775`) has the orchestrator "write into *Checks* that the
     gate ran on your own system and that CI did not answer", and gives "in the same words wherever
     the description speaks of that run" only for the started case;
   - the request template's item 4 (`request_template.md:254-256`) gives words only for "a check of
     CI that had started and gave no result", and its *Checks* paragraph (`:513-516`) gives the one
     sentence of *Checks*;
   - the README (`agent-instructions/README.md:123-126`) says only "say in the description".

   The author's own account says the plain case is unchanged: the report's meaning for the request,
   "of a check that had started and not ended it says that CI gave no result in those 30 minutes and
   how long the check had run, the same wherever it speaks of that run, and not that CI did not
   answer", and "A run that does not start, stands in a queue or whose host does not answer keeps
   'CI did not answer' … I judge that the change goes no further than the remark". The meaning the
   human is to accept at the merge (WAY-114) is therefore narrower than the binding text, and the
   report's claim that the change reaches only the case the remark speaks of is false of the
   sentence's grammar.

   Why it matters: a later reviewer compares a cycle with WAY-160's binding sentence; a cycle that
   follows step 12 and the template exactly — *Checks* says "CI did not answer", an item 4 names the
   never-started check as not run without those words — reads as a violation of WAY-160, while
   step 12 reads as complying. That is the change's files restating the entry it changes more
   narrowly, and an entry that changes the meaning of an approved decision beyond what the remark
   carries without the question WAY-114 and WAY-30 ask for. The pair of examples matches the narrow
   reading (its complying plain case speaks only of "the description says that CI did not answer"),
   so the binding sentence also says more than its own examples. Graded Important by the paragraph
   on WAY-263 of section 3 of the method.

   Evidence: the lines quoted above; `git diff --word-diff 9ab95ff9..f502cffc -- foundations/decisions.md`
   shows `[-CI did not answer and that-]` removed and `{+system and, wherever it speaks of that run,
   that CI did not answer or, where a check+}` added, the clause placed before both alternatives.

   A fix of one phrase either way: move the clause into the second alternative ("… that CI did not
   answer or, where a check that started has not ended, that CI gave no result in those 30 minutes
   and how long each such check had run, wherever it speaks of that run"), which is what the report
   says was meant; or keep it and have step 12 and the template say the same of the plain case.

   Contradiction: yes — WAY-160 (the binding sentence the change itself rewrites, against step 12
   and the request template), and WAY-114 (an approved decision's meaning changed beyond the
   remark without a question).

### Minor

none

## The remarks, each as made or not

1. **Remark 1, first gap** — a started CI check with no result after 30 minutes is no longer called
   unanswered; *Checks* and the long-check item give one account of the run: **made** for the case
   the remark names. WAY-160 (sentence, pair, rationale), step 12, the template's item 4 and
   *Checks*, `long_checks.md` (example and item 4's words "in the words *Checks* uses"), the record
   template's row and the README all say, for a started check with no result, "CI gave no result in
   30 minutes" and how long the check had run, and item 4 forbids "CI did not answer"; a search of
   the tree (below) finds no place left that calls a started check unanswered. The Important
   finding above is about how far the reworded sentence reaches beyond this case, not about the
   case itself.
2. **Remark 1, second gap** — the record states where the leading agent writes the time of a check
   command it runs and times itself: **made**. `task-cycle/record_template.md:186-190`
   (*Verification*: "a check command the orchestrator runs and times itself that takes longer than
   15 minutes: the orchestrator writes its time into the row of that command once it ends, so that a
   later session writing the description finds it") and `task-cycle/skill/SKILL.md:697-700` ("Long
   checks": "writing its time into its row of *Verification* once it ends"); the record template's
   sentence naming "those of the orchestrator's own check commands" as what "Long checks" reads
   (`record_template.md:206-207`) now has a place to read them from.
3. **Remark 2** — the GitHub fact names fields its passages did not hold: **made**, by quoting
   passages that hold them. `foundations/environment_facts.md:345` now quotes three table cells
   under "Create a check run", each opening with the field's name (`status string …`, `started_at
   string …`, `completed_at string …`); the sentence is unchanged. Verified by my own probe on the live
   page and the archived copy (Checks, below): each passage equals exactly one table cell of the
   section on both pages, with markup dropped and whitespace collapsed, as the template's rule on a
   passage gives (`elements/environment-facts/template.md:138-140`); the sentence's values `queued`,
   `in_progress`, `completed` stand in the first passage.

Items 2–8 under *You accept by merging* were accepted by the remarks; the range changes nothing
they describe (WAY-421 and the sentence of `github-check-run-times` are unchanged).

## Declined to judge

- The mixed case the author chose (one check started and still runs, another never started: the
  run is not called unanswered, the unstarted check is named as not run) — within the remark and
  consistent with WAY-160's "where a check that started has not ended"; nothing set aside.
- Edits of the request's description and the item of kind 17 for the correction — the
  orchestrator's work after this review, not in the range.

Nothing else was set aside.

## Checks

On the reviewed worktree at `f502cffc` (no file changed, none needed changing):

- `python -B elements/common/foundation_check.py` — exit 0, `0 errors`.
- `python -B instruction-files/check_instructions.py <worktree>` — exit 0, `0 error, 0 warn, 5 info`.
- `python -B task-cycle/tracked_private_paths_check.py tracked-file-private-paths` — exit 0,
  `checked: 349 files, 0 listed`.
- `git diff --check 9ab95ff9..f502cffc` — exit 0.
- `python -B gate/run_tests.py agent-instructions` — exit 0, 53 tests.
- `python -B gate/run_tests.py task-cycle` — exit 0, 620 tests, 2 skipped (14:56:39–14:58:05).
- Probe of the fact's passages: `curl -sSL` of `https://docs.github.com/en/rest/checks/runs` and of
  `https://web.archive.org/web/20261204103343/https://docs.github.com/en/rest/checks/runs`, each HTTP
  200; a script run under `python -I -B` took the three passages from the *Source* line of
  `github-check-run-times` and the text of each table cell from the heading "Create a check run" to
  its "HTTP response status codes" (18 cells on each page), markup dropped, whitespace collapsed:
  exit 0, each passage equal to exactly one cell on both pages. A first run that joined inline
  markup with spaces ("Default : queued") found no equal cell; that was the probe's own error,
  corrected before the run counted.
- Search for places that still call a started check unanswered: `git grep -n -i -E "did not
  answer|does not answer|not answer|unanswered|no result|gave no result|gives no result" -- .
  ':!docs/task-cycles' ':!.runs'`, every hit read: the remaining "CI did not answer" stands in
  WAY-160 (sentence and complying example for a run none of whose checks started), step 12, the
  record template and the template's *Checks*, each beside the words for a started check, and in
  item 4 of the template as forbidden; WAY-421's *Rejected* ("no alarm for a check of CI that has no
  result") and `installation/README.md:179` speak of no started check; the other hits concern other
  matters.
- Search for tests holding WAY-160 by a line `decision:`: none (Grep over `*.py`).
- No check command of mine ran longer than 15 minutes.

Not run: the whole gate (the CI run on the request is the cycle's final gate) and the test
directories other than `task-cycle` and `agent-instructions`, which the range does not reach.

## Reaches beyond the dispatch

- `task-cycle/review/fix.md`, which the method names for a correction.
- Outside the repository, read only: the GitHub REST page on check runs and its archived copy, to
  verify remark 2.
- The scripts rule of the session's global instructions, before writing the probe.

## Working copies

`.runs/review-correction-1/` of the worktree held the two downloaded pages (`download/`), the probe
script (`scripts/probe_fact.py`) and its output, and the outputs of the checks above; removed before
returning, with `rm -rf` on its full path (exit 0); nothing remains. No worktree or clone was made,
and nothing of it is kept in `reports/`, since the probe shows no finding.

## Unread material

none — the remarks, the request (its item 1 under *Fix or let through* and its *Minor findings*),
the correction report, the frozen task, the decisions WAY-160, WAY-421, WAY-255, WAY-287 (its binding
part and pair, up to the end of its complying examples and the start of the violating ones), WAY-261,
WAY-420, WAY-30, WAY-114, WAY-33, WAY-82, WAY-364, WAY-12 and WAY-419, the fact
`github-check-run-times`, the part-map entries `task-cycle`, `decisions`, `environment-facts` and
`agent-instructions`, the invariants `outbound-link-reach`, `tracked-file-private-paths` and
`own-foundation-check-report`, the template of an environment fact, and the files of the range were
read. WAY-287's violating examples past its first lines and its rationale were not read; they bear
on what a request puts before the human, which the range does not change.

## Searches not found or unclear

none
