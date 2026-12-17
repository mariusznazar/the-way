FAIL 0fb25a46a2cce59b3a569033678ff6093b3fa38e

# Review of the whole change — review-reports-copies-and-comments

Range `f9f03314..0fb25a46` (commits `e793c8ff`, `8af1fa28`, `d9e7c521`, `0fb25a46`), one author, no
plan: this is the one review of the change, so every blocking finding below comes from no slice.
`git rev-parse HEAD` in the reviewed worktree gave `0fb25a46a2cce59b3a569033678ff6093b3fa38e`, the
head of the dispatch.

## Findings

### Important

1. **`task-cycle/review/whole_change.md:63-65` still states WAY-363 as a grade alone.** The
   sentence reads "Where that heading holds `none —`, or the product's guidelines hold no such
   rule, there is no such test, the first numbers and the diff are your material, and a finding of
   structure is Minor (WAY-363)." The change rewrote WAY-363 to "A reviewer reports, and grades as
   Minor, a finding about the structure of code …" and rewrote `task-cycle/review/SKILL.md:156` the
   same way, because the reviewer of the whole change read "is Minor" as "need not be reported"
   (task, *Need*, first point; *Context*, the loop2 report: "below any threshold, so at most Minor
   and I do not raise it as a finding"). This file is the one that reviewer follows for the
   structure of the code, the change edits the same section (lines 43-46), and the sentence it
   left keeps the very wording the task removes, in the case of a product with no rule of size,
   where this sentence is the one statement of the grade in the section. Under WAY-263 a file of the change that
   restates an entry the change writes "differently, including … without a qualification" is
   Important; WAY-420 also had the author find it by the distinctive words of the rule (the author's
   report names `product-guidelines/coding/settle.md:97` and `template.md:80` as left, not this
   line). Evidence: `git grep -n "Minor" -- task-cycle/review` at the head; the line is unchanged
   since the base. Fix: say that the finding is reported and graded Minor, e.g. "… and a finding of
   structure is reported and is Minor (WAY-363)".
   Contradiction: yes — WAY-363 as the change writes it, and row 1 of *Settlements to record*
   ("recenzent je zgłasza").

2. **`foundations/part_map.md:141` adds `elements-common` to the *Depends on* of `process-audit`
   with no source that allows it.** Commit `e793c8ff` writes the dependency because the new
   `elements/common/command_line.py` is imported by `process-audit/audit_count.py`,
   `audit_report.py`, `audit_shared.py`, `problem_register.py`, `record_reading.py` and
   `version_analysis.py`. `elements/part-map/template.md:113-123` ("Allowed dependencies") allows
   only "a dependency that a settlement of the task names, or that the human allows, … its source
   named in the commit message"; "a dependency of a part that the code holds and *Depends on* does
   not allow goes to the human", and "*Depends on* is never rewritten to fit what the code reaches
   for today (WAY-225, WAY-51)". WAY-225 lists among its violations "the allowed dependencies of a
   part in the part map copied from the current import graph". The task names no such settlement:
   its *Context* says only that the map does not let `elements-common` import from `task-cycle`
   and that "gdzie trafi scalony kod, wybiera cykl" — the place of the merged code, not a new
   dependency; the commit message of `e793c8ff` has no body and names no source; the author's
   report lists the dependency among its own choices. Why it matters: the test of
   `cross-part-imports` passes only because the map was widened to the new imports, so the one
   check that guards the boundaries of parts was satisfied by the change itself, and the human
   who merges sees a rule of the foundation changed as a side effect of a refactoring. Evidence:
   `git show e793c8ff -- foundations/part_map.md`; `git log -1 --format=%B e793c8ff`. Ways to
   resolve, for the orchestrator: (a) put the dependency before the human, who allows it or not
   (the orchestrator's delegation does not make its own answer the human's allowance); with an
   allowance the fix names it as the source in its commit; (b) put the module where every
   importing part may already reach: `project-level` is named in the *Depends on* of
   `elements-common`, `task-cycle` and `process-audit` and holds one of the five `display` copies
   (`plan_state.py`), so no dependency is added, at the cost of a module of the command line in a
   part that answers for project definitions and plans, whose sentence would have to grow; (c)
   leave `process-audit` reaching the merged code through `task-cycle` as at the base
   (`remarks_check.display`), which keeps the map but reaches code of `elements-common` through a
   name another module only imports. I recommend (a): the place the author chose fits the
   responsibility of `elements-common`, and only the allowance is missing.
   Contradiction: yes — WAY-225 and the rule "Allowed dependencies" of
   `elements/part-map/template.md`.

### Minor

3. **`task-cycle/record_form_check.py:31`** — the description says "Standard library and
   `process-audit/record_items.py`.", while the script imports `remarks_check` (already at the
   base) and, since this change, `command_line` from `elements/common/`. The sentence reads as the
   complete list of what the script imports, and the change made it wrong by one more module;
   WAY-424 brings a description to the rule `### Comments` where the change alters what it says,
   and `gate_times.py:55` shows the form the change itself chose for the same fact ("with
   `markdown_cell.py` beside it and `command_line.py` of `elements/common/`"). Within the task.
4. **`foundations/decisions.md:8172-8199`, WAY-363** — commit `d9e7c521` is named "Reflow WAY-363",
   yet line 8174 runs to 113 characters, line 8187 breaks after "that a script of", and line 8196
   runs past 130 characters, while the rest of the log stays near 100. Polish only: no reader reads
   the entry wrongly through it. Within the task.

### Out of scope

none (see *Declined to judge*).

## Task coverage

- Item 1 — `task-cycle/review/SKILL.md:156-161`: "Report a finding about the structure of code …,
  and grade it Minor"; met. The same duty is missing from `whole_change.md:65` (finding 1).
- Item 2 — `task-cycle/review/whole_change.md:43-46`: the list gains "code that the change repeats
  from code that already exists instead of merging it (WAY-420), and a comment that breaks the rule
  `### Comments` of the product's coding guidelines"; it points to the product's rule and repeats
  no part of it, as answer 2 of *Questions to settle* gives; met.
- Item 3 — all ten `class Parser` and all five `def display` are gone; `git grep` at the head
  finds `isprintable() else ascii(` and a subclass of `argparse.ArgumentParser` only in
  `elements/common/command_line.py`; every caller named in the task's *Context* imports it;
  `cell` in `task-cycle/cycle_stages.py:385-388` stays apart with the comment of settlement 2. The
  difference of the drifted copies (docstrings; `plan_state.display` without types) is named in the
  author's report. Met, with the dependency of finding 2.
- Item 4 — `task-cycle/markdown_cell.py` no longer names its importers; its description is a
  contract of the module, within the rule `### Comments`; met.
- Item 5 — `task-cycle/test_gate_times.py:1042-1073`, `TextTest`: reads `gate_times.py`,
  `markdown_cell.py` and `command_line.py`, asserts that the modules of the repository among their
  imports are exactly those two and that the only program started is `gate_times.py:
  subprocess.Popen`. Seen failing by me (checks below); met.
- Item 6 — `task-cycle/skill/correction.md:63-74` and `task-cycle/skill/request_template.md:224-227`
  and the row at line 604, against the four findings of PR #172 the task cites ("Minor findings"
  2-5): the review of the fix — or of the correction — that asked now comes before the slices not
  made (2); the answer "spec first" opens a design choice, discards the code the stop left as
  "Design and execution choice" gives, runs step 6 and step 7 and then every later step of that
  route (3), which agrees with WAY-135; the review of a correction is listed (4); the row lists the
  review of the plan, the plan's *Foundation entries*, the review of the fix or of the correction
  that asked, the slices not made, the review of the whole change, the return step and the
  reconciliation, and says that the spec way discards the code made so far (5); met.
- Settlement row 1 — WAY-363's sentence now reads "reports, and grades as Minor"; its
  *Verification* gains a pair of examples for the new part (a copied helper listed as Minor; a
  copied helper left out as "Minor at most"); its *Rejected* gains the question of
  understandability and the separate exception for a stale name or comment, the two ways the
  row's source keeps. Met in the entry; restated without the duty in `whole_change.md:65`
  (finding 1).
- Settlement row 2 — the comment at `cell` (`task-cycle/cycle_stages.py:386-387`): "Kept apart from
  `markdown_cell.cell` on purpose: that one also blanks control and format characters, which would
  change what this report prints." It says why, and agrees with the code (`markdown_cell.cell`
  blanks every character of Unicode category C); met.
- Questions to settle — answer 1 (grade stays Minor, no new question, no separate exception):
  nothing in the change gives another grade or a question of readability; met. Answer 2: met as in
  item 2.
- Decisions in play — WAY-363, WAY-161, WAY-168, WAY-420, WAY-424: the change agrees with each,
  save the restatement of finding 1.

## Structure of the code the change leaves

`python -B task-cycle/change_file_sizes.py f9f03314 0fb25a46` (reviewed worktree): every changed
script shrank or grew by at most 2 lines (`record_form_check.py` 108 → 110, `cycle_stages.py`
582 → 584, `remove_merged_worktrees.py` 596 → 597); new `command_line.py` 24 lines. The test of
`function-and-file-size` passes on the base and on the head, so the change pushed nothing over a
threshold, and no move was made because of one (WAY-365 not reached by a move). No code repeated
from existing code is left: the merge removed the copies. Comments the change writes: the
docstrings of `Parser` and `display`, the comment at `cell`, the comment in `TextTest` and the
comment in `test_remove_merged_worktrees.py:532` each say why or state a contract; finding 3 is
the one description left stale.

## Trust boundary

The dispatch names the boundary files the change touches (`gate_times.py`, `markdown_cell.py`,
`cycle_stages.py`, `plan_state.py`, `audit_count.py` and the other `process-audit` boundaries).
The change moves the escaping of text the scripts do not control into `command_line.display`; its
expression is byte for byte the one of the five copies. My probe
(`.runs/review-whole/probe.py`, removed; result below) ran 18 cases of 13 scripts on the base and
on the head with arguments holding a newline, an escape sequence and U+2028, from an unrelated
working directory: 0 differences in exit code, stdout and stderr. Where a script prints text of a
file or a path through `display`, the head escapes it as the base did. `elements/common/
test_command_line.py` tests `display` directly on newline, CR and tab, ESC, U+2028, a lone
surrogate and Polish letters, with the expected values written out.

## Declined to judge

- A parser complaint of `gate_times.py`, `audit_count.py`, `remove_merged_worktrees.py` and
  `compare_log_entries.py` prints the caller's own argument with a newline or an escape sequence
  unescaped (probe cases 3, 13, 14, 15) — the same on the base; the text comes from whoever runs
  the script, not from outside the product; outside the task.
- Whether `elements/common/command_line.py` belongs on a *Trust boundary* as `task-cycle/
  markdown_cell.py` does (added in `b54aa5eb`) — WAY-48 records only files that take in what the
  product does not control and rejects "every script that reads a file as a boundary";
  `command_line.py` takes text only from its callers, which stay listed; set aside.
- "Standard library only." in the descriptions of scripts that import a module of the repository
  (`tracked_private_paths_check.py:24`, `image_files_check.py:24`, `audit_shared.py:10` and
  others) — the base uses the phrase for "no package outside the standard library" across the
  code; outside the task.
- The table *Files of this kind* of `guidelines/coding-shared-module.md` lists neither
  `markdown_cell.py` nor `command_line.py` — the base practice; outside the task.
- `# noqa: E402` on the new imports, a rule `ruff.toml` does not select — the base convention.
- `product-guidelines/coding/settle.md:97` and `product-guidelines/coding/template.md:80` ("always
  Minor (WAY-363)") — they tell a product's human what a departure from the rule of size costs, a
  grade that still holds; no reviewer follows them.
- The comment-only change of `task-cycle/cycle_stages.py` and the change of `gate_times.py` start a
  new series of the cost and of the gate times (WAY-339), and the audit gives this cycle's measures
  of those tools as unknown — required by settlement 2 and item 3; the author's report names it for
  the request.

## Checks

- `git rev-parse HEAD` (reviewed worktree) — `0fb25a46…`, the dispatch's head.
- `python -B task-cycle/change_file_sizes.py f9f03314 0fb25a46` (reviewed worktree) — exit 0.
- `python -B -m unittest discover -s agent-instructions -p test_size_invariant.py` in a worktree
  of the base and one of the head — exit 0 both (4 tests, OK); nothing over a threshold.
- `python -B instruction-files/check_instructions.py` (reviewed worktree, the command
  `installation/README.md:82` gives, without `.the-way/` in the-way itself) — exit 0, "0 error, 0
  warn, 5 info".
- `python -B elements/common/foundation_check.py` (reviewed worktree) — exit 0, "0 errors".
- `python -B elements/common/decision_index.py --sections …` and the index of the selection —
  exit 0 both.
- In a worktree of the head: `python -B gate/run_tests.py elements/common` exit 0 (320 tests);
  `elements/part-map` exit 0 (40 tests, the test of `cross-part-imports` among them);
  `project-level` exit 0 (302 tests); `process-audit` exit 0 (386 tests, 490 s);
  `task-cycle` exit 0 (642 tests, 2 skipped for Windows: a bar in a file name, a signal number);
  `agent-instructions` exit 0 (53 tests, the linter and formatter invariants among them, none
  skipped). The five directories ran one after another from 02:11:53 to 02:27:21.
- Mutation of `TextTest` (worktree of the head, restored): a call `subprocess.run` added to
  `markdown_cell.py` — `python -B -m unittest discover -s task-cycle -p test_gate_times.py -k
  TextTest` exit 1, "markdown_cell.py: subprocess.run"; a call `os.system` added to
  `command_line.py` — exit 1, "command_line.py: os.system"; an `import json` added to
  `command_line.py` — exit 0 (a standard module is allowed, as the test means).
- Probe `python -B probe.py <base> <head> <cwd> <out>` — exit 0, "differences: 0 of 18".
- `gh pr view 172 --json body` — read the four findings the task cites for item 6.
- No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `foundations/decisions.md`: WAY-225 and WAY-48 read whole — WAY-225 for the dependency of
  finding 2, WAY-48 for the trust boundary.
- `elements/part-map/template.md` ("Allowed dependencies", "Trust boundary") and
  `elements/part-map/skill/SKILL.md` step 3 — for finding 2 and the trust boundary.
- `foundations/glossary.md`, "dependency of a part" — for finding 2.
- `git show b54aa5eb` — how `markdown_cell.py` came onto the trust boundary.
- PR #172 description (`gh pr view 172`) — the source the task cites for item 6.
- `ruff.toml` — whether E402 is a rule that blocks.

## Working copies

All under `.runs/review-whole/`:
the worktrees `base` (`f9f03314`), `head` (`0fb25a46`) and `mut` (`0fb25a46`, for the mutations,
restored before use by other runs), the probe `probe.py` with its empty working directory `cwd`,
and the outputs of the runs. The three worktrees were removed with `git worktree remove --force`
by their full paths, `git worktree prune` ran, and the directory `.runs/review-whole/` was deleted
with all it held; `git worktree list` names none of them, and `git status` of the reviewed worktree
is clean. Nothing remains.

## Unread material

Decisions of the index of my selection read whole: 8 — WAY-363, WAY-420, WAY-424, WAY-161,
WAY-168, WAY-365, WAY-48 and WAY-225. The index (written by `elements/common/decision_index.py`
with the sections "Review of a change", "Coding guidelines", "The work of a cycle's agents", "The
part map and derived files", "The course of a task cycle" and "Process audit", the parts
`elements-common`, `part-map`, `decisions`, `process-audit`, `project-level` and `task-cycle`, and
the decisions 363, 161, 168, 420, 424, 365, 339 and 48) lists 55 decisions in full and 153 by
heading; I read the binding sentences of the 55 and ran through the 153 headings. Of the decisions
that bear on the change, none stayed unread; WAY-339 was read in its binding sentences only, which
settle what the change does to the series of the audit. Guideline files: none unread — `guidelines/coding.md`, `guidelines/testing.md`,
`guidelines/coding-shared-module.md`, `coding-check.md`, `coding-command-runner.md`,
`coding-repository-changer.md`, `coding-measuring-report.md` and `coding-generator.md` read whole.
Of `foundations/invariants.md` all entries read; of `foundations/part_map.md` the whole file; of
`foundations/glossary.md` the entries from "open design choice" to "exemplar" and "dependency of a
part".

## Searches not found or unclear

- The task's *Context* says of the merged code only "gdzie trafi scalony kod, wybiera cykl"; it is
  unclear whether that was meant to allow a new dependency of a part, which the part map's
  template keeps for a settlement or the human (finding 2).
