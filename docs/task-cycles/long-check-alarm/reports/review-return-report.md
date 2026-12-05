PASS 4b2325c2f5453bdabab669344c1702e9af47c83b

# Review of the return step — task cycle `long-check-alarm`

Range `704a25f81454e4f88662715a4a55939bb75b2777..4b2325c2` (one commit, `4b2325c2`), computed with
`git log` and `git diff` of that range; `git rev-parse HEAD` in the worktree is
`4b2325c2f5453bdabab669344c1702e9af47c83b`, the head given. Reviewed against the frozen task
(*Description*, *Questions carried to cycle*, *Context*, *Settlements to record*) and the entries
the step writes or corrects: WAY-421 (corrected) and the environment fact `github-check-run-times`
(new).

Counts: 0 blocking, 2 Minor, 0 out of scope.

## Critical

none

## Important

none

## Minor

### M1 — The record holds no time for a check command the orchestrator runs and times itself

- Place: `task-cycle/record_template.md:186-187` against `task-cycle/record_template.md:202-204`
  and `task-cycle/skill/SKILL.md:697-699`.
- What is wrong: the step makes the orchestrator's own check commands a source of "Long checks"
  ("each check command whose time an agent's report gives, or that you ran yourself beside the
  gate, noting its start and end"), and the record template now lists "those of the orchestrator's
  own check commands" among "These times" that "Long checks" reads. But the rule of what a row of
  *Verification* holds still gives a time only to "a check that its report gives as longer than 15
  minutes, or as stopped after 30". No sentence tells the orchestrator to write its own timed
  command's time into its row; "noting its start and end" does not say where.
- Why it matters: `task-cycle/skill/long_checks.md:15-16` counts the longest run "whatever session of
  the cycle held it". A long command the orchestrator ran in an earlier session (such as the run of
  the failing tests on the base at step 4, `SKILL.md:193`) leaves a row with no time, so a later
  session writing the description finds nothing long and WAY-421's alarm stays silent for it.
- Why Minor and not Important under WAY-263: the files do require the orchestrator to note the time
  and read it, and line 203 places those times among the record's, so a careful reader writes it
  into the row; the gap is one of wording, not a requirement the files fail to make, and the case
  (an orchestrator's own check of over 15 minutes beside the gate, across a session break) is rare.
- Evidence: the three lines quoted above; a search of `task-cycle/` for `its start and end`,
  `noting its`, `stands with that time` and `own check command` finds only those lines.
- Fix it would take: at line 187, "a check that its report gives, or that the orchestrator ran and
  timed, as longer than 15 minutes, ... stands with that time".

### M2 — The passages of `github-check-run-times` do not hold the field names its sentence states

- Place: `foundations/environment_facts.md:343-345`.
- What is wrong: the sentence names `status`, `started_at` and `completed_at`; the four passages
  quote only the descriptions ("The time that the check run began. ...", "The time the check
  completed. ..."), and on the page the names stand in text blocks of their own above each
  description (`status string`, `started_at string`). Were GitHub to rename `started_at`, every
  quoted passage would still be found word for word, so a reader comparing the passages with the
  source (the use the template gives a passage, `elements/environment-facts/template.md:147-148`)
  would not see the sentence fall. Step 12 reads exactly those names
  (`task-cycle/skill/SKILL.md:751-754`).
- Why Minor: a departure of form whose content agrees with the source (WAY-364); the names do stand
  at the place cited, and no sentence of the files reads wrongly today. Adding `started_at string`
  and the like as further passages of the same place, joined by ` · `, would close it.
- Evidence: the probe `reports/review-return-probe-fact-context.py`, run as
  `python -I -B review-return-probe-fact-context.py archived.html context.txt` on the archived
  capture the fact cites; its output is `reports/review-return-probe-fact-context.txt`, which shows
  `started_at string` and the quoted description as two separate text blocks.

## Verified as claimed

- WAY-421 now holds a third paragraph for the task's second *Question carried to cycle* (how a cycle
  knows an open task that speeds a check up): open as the rules of the task place say, judged by what
  the line sets out to do, from its name and where needed its linked description, no fixed mark, and
  in doubt a proposal naming the line. It agrees with `task-cycle/skill/long_checks.md:31-41` word for
  meaning, including "a task that ... lengthens it, is none", which the new violating example ("the
  request points to a task that makes the check longer in place of proposing one") holds.
- The added pair holds each new part of the paragraph (WAY-12); no pair or test was removed, so no
  part of a binding sentence lost its hold (WAY-419).
- The paragraph is two sentences; `foundation_check.py` reports 0 errors, so the limits of length
  and the holding of the altered decision pass.
- *Rejected* unchanged is right: the third paragraph is the cycle's, and the decisions' template
  (`elements/decisions/template.md:93-107`, WAY-134) keeps a way the writer derives — such as a fixed
  mark in the line's name — out of *Rejected*; the ways kept there are those of the row's source. The
  rationale sentence added names no file and says why, not how the decision was reached.
- *Relations* "derives from WAY-107": the new paragraph takes "open" from the rules of the task place,
  as WAY-107 gives, and writes no rule of how a line is made, so it does not collide with WAY-107's
  "never from text written ... in the-way's skills". WAY-300's fixed mark for the review line is a
  different choice for a different line; no collision.
- *Based on* `github-check-run-times`: the fact exists, its four passages are found whole on both the
  live page and the archived capture of 2026-12-04 under `Parameters for "Create a check run"`
  (archived: passages 1, 2 and 4 twice, passage 3 once; live: the same), the capture predates the
  read date, the links are public (invariant `outbound-link-reach`), and the identifier names the
  subject, not a value.
- The first-paragraph mismatch the step corrected ("a check command of the cycle" against a skill
  that read only agents' reports) is closed in `SKILL.md`, `long_checks.md` and `record_template.md`,
  save the row rule of M1. The settlement row 1 ("polecenie sprawdzenia w cyklu") covers the
  orchestrator's own commands, so the extension is no addition nobody asked for.
- The reason added in `long_checks.md:26` ("since only the script that runs the gate counts them")
  agrees with WAY-350.
- WAY-160, WAY-255, WAY-287, WAY-300, WAY-350: the range touches none of what they bind; no
  contradiction found.
- No glossary entry is needed (WAY-95): the figure stands beside "long" in each place that uses it.
- Part map entries `task-cycle`, `decisions`, `environment-facts`: the changed files fall in their
  globs; no change needed.
- No reserved choice taken; no code changed, so no test-gaming code to look for; no trust boundary
  touched. No changed invariant test.

## Declined to judge

- Step 12's naming of a started check with no end among the ways of "no result", against the list
  in WAY-160 — outside this range; the review of the whole change judged it.

## Checks

- `git log` / `git diff 704a25f81454e4f88662715a4a55939bb75b2777..4b2325c2` — read whole.
- `git diff --check 704a25f8..4b2325c2` — exit 0.
- `python -B elements/common/foundation_check.py` — exit 0, `0 errors`.
- `python -B task-cycle/tracked_private_paths_check.py tracked-file-private-paths` — exit 0,
  349 files, 0 listed.
- `python -B gate/run_tests.py task-cycle` — exit 0, 620 tests, 2 skipped, 120 s (started 14:19:44,
  ended 14:21:45).
- `python -B gate/run_tests.py elements/common` — exit 0, 317 tests, 172 s (ended 14:24:37).
- A first call `python -B gate/run_tests.py task-cycle elements/common foundations` ended with exit
  2 at once: the runner takes one directory; it was my error of usage, and the two runs above replace
  it.
- `curl -sSL` of https://docs.github.com/en/rest/checks/runs and of the archived capture
  https://web.archive.org/web/20261204103343/https://docs.github.com/en/rest/checks/runs — HTTP 200
  each; a script under `python -I -B` split each page into text blocks and counted the four passages
  as whole blocks (counts above).
- The probe of M2 (above).
- `git status --short` after the checks — empty; the reviewed worktree was not changed.
- Not run: the whole gate (the cycle's own run, and CI on the request); the other test directories,
  which no file of the range reaches.

No check command ran longer than 15 minutes.

## Reaches beyond the dispatch

- `elements/decisions/template.md` (lines on *Rejected*, `the cycle's`) — to judge whether WAY-421's
  unchanged *Rejected* should have taken the fixed-mark way.
- `task-cycle/skill/foundation_step.md` whole — the meaning of the mark `the cycle's` and its
  *Rejected*.
- `task-cycle/skill/request_template.md` lines 112-114, 207-210, 254-257, 299-303, 481-483 — whether
  item 18 and *How to merge* agree with the new paragraph.
- `task-cycle/skill/SKILL.md` lines 691-701 and 749-756 — "Long checks" and step 12's reading of
  `started_at`, which the fact supports.
- `task-cycle/skill/long_checks.md` whole and `task-cycle/record_template.md` lines 170-229.
- `foundations/environment_facts.md` lines 300-345 — earlier GitHub facts as examples of form.
- Outside the repository, read only: the GitHub REST page on check runs and its archived capture.

## Working copies

`.runs/review-return/` of the worktree held the two downloaded pages, my two scripts, a context
extract and the test logs; removed with `rm -rf` by its full path. The probe of M2 (script and
output) is kept in `reports/` as `review-return-probe-fact-context.py` and
`review-return-probe-fact-context.txt`. No worktree or clone was made. Nothing remains.

**Unread material:** none. Every entry the handoff names was read whole: WAY-421, WAY-255, WAY-160,
WAY-350, WAY-287, WAY-107, WAY-300, WAY-12, WAY-82, WAY-95, WAY-419; the fact
`github-check-run-times`; the part-map entries `task-cycle`, `decisions`, `environment-facts`; the
invariants `outbound-link-reach`, `tracked-file-private-paths`, `own-foundation-check-report`,
`return-step-record`; `elements/environment-facts/skill/SKILL.md` and
`elements/environment-facts/template.md`.

**Searches not found or unclear:**
- Where the orchestrator writes the start and end of its own timed check command — not found in
  `task-cycle/` (M1).
- What `started_at` holds for a queued check run — the page does not say (as the return report also
  found); step 12 does not depend on it, since it reads the start only by the status.
