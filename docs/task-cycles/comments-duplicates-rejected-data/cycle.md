# Cycle record — the way: poprawki z audytu jakości kodu loop2 — reguła o komentarzach, scalanie kopii w zakresie zadania, los odrzuconych danych użytkownika

- Task source: the task's note in the author's backlog, `Status: ready for cycle`, updated 2026-12-16
- Task relation: independent
- Product repository: mariusznazar/the-way
- Process pin: `58f27efd` (the-way itself; the checkout was fast-forwarded from `1bc75435` to it at the start)
- Target branch and base: foundations, `58f27efd`
- Task branch: task/comments-duplicates-rejected-data
- Status: request open

## Two questions at start

- Trust boundary: yes — the part map names `task-cycle/cycle_measures.py` and `task-cycle/gate_times.py` as trust boundaries (files from outside); the change touches their comments and docstrings only; every code review is told so and checks crafted input at those boundaries, and that no behaviour changed
- Irreversible operation: no

## Spec and execution route

- Open design choice at start: none — the five rows of *Settlements to record* settle the two new decisions and the sentences of WAY-420 and WAY-235, and *Questions to settle* 1–10 settle the ways of each rule; what is left is wording
- Reserved choice: none
- Execution route and reason: one author without a plan — the change is one rule family over templates, skills, guidelines and comments, and its reading fits one agent; orchestrator's judgment from the task at the start
- Author: `the-way-author`, class `same` (the change goes across many parts and needs no design), worked on claude-sonnet-5-5
- Strongest class: session 04b7bbb6: asked for opus, the probe's agent worked on claude-opus-5-5; model fixed: claude-opus-5-5 (opus, named by the human)
- Plan: none
- Discarded attempt: none
- Slices returned too large: none
- Agent waiting: native completion notification or the blocking `Agent` call
- Whole-change review: `the-way-stage` on claude-opus-5-5, range `58f27efd..27cb527f`, `FAIL 27cb527fd569008a01526ff8b5f57bdd7050d6e8`, `reports/review-whole-report.md`; each to-do and settlement row carried; 24 files
- Review rounds:
  - findings `reports/review-whole-findings.md`, contradiction yes: review of the whole change, `58f27efd..27cb527f`, `reports/review-whole-report.md`; blocking I-1, I-2, I-3; Minor M-1 to M-4 fixed in the same fix; fix range `27cb527f..0267145c`; review of the fix `reports/review-fix-report.md` `PASS`, no blocking finding remained; new Minor N-1 to the request's list
  - findings `reports/correction-1-remarks.md`, contradiction no: correction 1 after the human's remarks; its review `reports/review-correction-report.md`, range `a29d8507..3c6da583`, `PASS`, no blocking finding; two Minor, C-1 and C-2
  - review `reports/review-return-report.md`, PASS: the return step's commit `a774f2bf`, range `0267145c..a774f2bf`
  - review `reports/review-reading-report.md`, PASS: the three decisions left unread by the whole-change review, against `58f27efd..a774f2bf`
- Weakest-point checks: author: the six exemplars meet the new rule; listed the remaining function docstrings through `ast`, one repeat of a name removed; `reports/author-report.md`

## Slices

| Slice | Base | Class, executor and model | Risk | Head | Mechanical check and retry | Review, fix and review of the fix |
|---|---|---|---|---|---|---|

## Events

| Time | Stage | Actor and model | Handoff, skill and inputs | Output or full report | Short result and next step |
|---|---|---|---|---|---|
| 2026-12-16 21:00 | start | orchestrator, claude-sonnet-5-5, session 04b7bbb6-ad62-4dd5-94d8-202f69c11dbb | task document | this record | `remove_merged_worktrees.py --apply --target foundations` exit 0, one directory removed; branch and worktree made |
| 2026-12-16 21:05 | author | `the-way-author`, asked for sonnet | `reports/author-handoff.md`, `task-cycle/change/SKILL.md` | `reports/author-report.md` | done with concerns; commits `8cdc7e34`, `2abea855`, `27cb527f`; clean worktree |
| 2026-12-16 21:40 | model probe 1 | `the-way-stage`, claude-opus-5-5 | — | — | ready; Opus fixed as the strongest class |
| 2026-12-16 21:41 | review of the whole change | `the-way-stage`, asked for opus | `reports/review-whole-handoff.md`, `task-cycle/review/SKILL.md` | `reports/review-whole-report.md` | `FAIL 27cb527f`: 3 Important, 4 Minor within the task, 1 outside; worked on claude-opus-5-5 |
| 2026-12-16 22:00 | fix of the findings | `the-way-author`, resumed, sonnet | `reports/author-fix-handoff.md`, `reports/review-whole-findings.md` | `reports/author-fix-report.md` | done; commit `0267145c`; clean worktree |
| 2026-12-16 22:10 | review of the fix | `the-way-stage`, the same reviewer resumed, opus | `reports/review-fix-handoff.md`, `reports/review-whole-findings.md` | `reports/review-fix-report.md` | `PASS 0267145c`; one new Minor N-1, to the request's list |
| 2026-12-16 22:20 | return step | `the-way-author`, resumed, sonnet | `reports/author-return-handoff.md`, `task-cycle/skill/return_step.md` | `reports/author-return-report.md` | done; commit `a774f2bf` |
| 2026-12-16 22:30 | review of the return step | `the-way-stage`, fresh, asked for opus | `reports/review-return-handoff.md`, `task-cycle/review/SKILL.md` | `reports/review-return-report.md` | `PASS a774f2bf`; one Minor to the request's list |
| 2026-12-16 22:40 | reading of WAY-02, WAY-13, WAY-392 | `the-way-stage`, the reviewer of the whole change resumed, opus | message naming the three decisions and the report path | `reports/review-reading-report.md` | `PASS a774f2bf`; the gap of the whole-change review's reading is closed |
| 2026-12-16 22:30 | correction 1: remarks | orchestrator | comment 7786253024 of request #171 | `reports/correction-1-remarks.md` | two items to fix in the request, one Minor let through; target branch unchanged |
| 2026-12-16 22:31 | correction 1 | `the-way-author`, resumed, sonnet | `reports/author-correction-handoff.md`, `reports/correction-1-remarks.md` | `reports/author-correction-report.md` | done with concerns; commits `b54aa5eb`, `3c6da583` |
| 2026-12-16 22:40 | review of correction 1 | `the-way-stage`, the reviewer of the whole change resumed, opus | `reports/review-correction-handoff.md`, `reports/correction-1-remarks.md` | `reports/review-correction-report.md` | `PASS 3c6da583`; two Minor, C-1 and C-2, not fixed |
| 2026-12-16 22:50 | return step after correction 1 | `the-way-author`, resumed, sonnet | `reports/author-return2-handoff.md`, `task-cycle/skill/return_step.md` | `reports/author-return2-report.md` | done; no commit |

## Questions and autonomous choices

| ID | Question and source | Answer or choice | Evidence | Alternative rejected | Cost if wrong | Used by |
|---|---|---|---|---|---|---|
| Q2 | The author's report says some changed files were not read whole before the change (autonomous) | Carried to the reviewer of the whole change, which reads the whole diff and can judge it; the author is not resumed | `reports/author-report.md`, *Unread material* | resume the author to read them first: a second full turn of the author with no finding to act on | a fault from an unread passage that the review misses | review of the whole change |
| Q3 | The reviewer did not read whole WAY-02, WAY-13, WAY-392, WAY-350, WAY-375, WAY-394 (autonomous) | Carried to the review of the fix, by the same reviewer resumed | `reports/review-whole-report.md`, *Unread material* | resume the reviewer for them alone: a turn with no range to judge | a contradiction with one of them that stays unseen | review of the fix |
| Q4 | The rule of comments has no threshold, so who carries it in a product? (author) | The decision adopting the coding template | `reports/author-report.md`, *Choices* | one decision of the product on comments alone, as the rule of size has | a departure needs a decision the template does not shape | request item 3 |
| Q5 | How does a product that adopts the rule treat exemplars that do not meet it? (author, fix) | The adopting task brings them to it; no recorded exceptions | `reports/author-fix-report.md`, I-3 | a list of exemplars that do not yet meet it | a larger adopting task | request item 4 |
| Q6 | Does the review method name an unmerged repeat? (author) | Not changed; the task leaves the review out | `reports/author-report.md`, *Choices* | add the sentence to the review | a reviewer of a fix misses an unmerged repeat outside the diff | request item 5 |
| Q7 | Is the-way's registry of running gates such data? (author) | Yes, settled by WAY-350 | `reports/author-report.md`, *Choices* | treat it as outside the rule | one paragraph of `guidelines/testing.md` | request item 6 |
| Q8 | Where does the one function stand that both exemplars call? (author, correction) | A new module `task-cycle/markdown_cell.py`, named in the trust boundary of `task-cycle` | `reports/author-correction-report.md`, *Choices* | one exemplar holds it and the other imports it | a sixth file to read for a few lines | request |
| Q1 | Did a source of the task change since it was accepted? The base moved from `1bc75435` to `58f27efd` | No effect: the nine commits add WAY-422 and change styleguide and request texts; WAY-420 and WAY-235 are unchanged; new decisions take numbers from WAY-423 | `git diff 1bc75435..58f27efd -- foundations/decisions.md` | none | a row of the settlements written against a stale sentence | author |

## Artifacts

| Kind | Path or commit | Author or agent | Review result |
|---|---|---|---|
| frozen task | `task.md` | project-level | accepted at readiness |
| code and foundation | `58f27efd..27cb527f` | author | `FAIL`, 3 Important |
| fix | `0267145c` | author | `PASS` |
| return step | `a774f2bf` | author | `PASS` |
| correction 1 | `b54aa5eb`, `3c6da583` | author | `PASS 3c6da583` |

## Verification

| Command or manual check | Actor, commit and environment | Exit code and result | Failed or unchecked |
|---|---|---|---|
| base: list of tests failing before the change, taken from the final gate of the merged cycle `styleguide-screens-from-code` — base `58f27efd` is a merge commit whose tree equals the tree of its second parent (`37ea5a21…` both), so the gate was not run on it; that cycle's copy `docs/task-cycles/styleguide-screens-from-code/cycle.md` (added in `16cabe22`) says its final gate ran in CI, so the list is read from *Checks* of request #170 | orchestrator, `gh pr checks 170` | CI run on head `4a3b6962`: `tests` success, `tests-windows` success; the list is empty | none failing on the base |
| focused runs of the test directories `agent-instructions`, `task-cycle`, `project-level`, `process-audit`, `product-guidelines`, `elements/common`, `elements/part-map`, `relation-model`, `instruction-files`, `installation` | author, `27cb527f` | exit 0 each; the first `agent-instructions` run exit 1 on the formatter, passed after reformatting | `installation` ran before the last wording edits of Markdown files; the whole gate not run by any agent |
| `python -B elements/common/foundation_check.py` | orchestrator, `a774f2bf` | exit 0, 0 errors | none |
| `python -B task-cycle/review_reminder.py origin/foundations` | orchestrator | exit 0; tag foundation-review/2026-11-15, merges 44, threshold 60, `reminder: no` | none |
| `task-cycle/cycle_stages.py` and `task-cycle/cycle_measures.py` with `--output`, session 04b7bbb6 | orchestrator | exit 0 and exit 0 | none |
| `python -B task-cycle/remarks_check.py` and `record_form_check.py` on the original | orchestrator | exit 0 and exit 0, one run each | none |
| the four checks on the copy: private paths, image files, remarks, form of the rounds | orchestrator, copy of the record | exit 0 each, one run each | none |
| final gate | CI | the final gate is the CI run on the request's last head; the cycle has no local time of it; its result stands in *Checks* of the request's description and not in this copy | none |
| [CI run on head `a29d8507`](https://github.com/mariusznazar/the-way/actions/runs/49905918449) | CI, Linux and Windows | success: `tests` 1 min 21 s, `tests-windows` 11 min 1 s | none |
| focused runs: `task-cycle`, `agent-instructions`, `elements/part-map`, `product-guidelines`, `instruction-files`, linter, formatter, foundation check | author and reviewer of correction 1, `3c6da583` | exit 0 each | `process-audit`, `project-level`, `elements/common`, `installation`, `relation-model` and the whole gate not run: no file they test changed |

## Return step

- Foundation compared with code: WAY-235, WAY-360, WAY-420, WAY-423, WAY-424 and the entries the task names, with the own search by the words the change adds; one mismatch in the binding text of WAY-235 and two rationales, corrected in `a774f2bf`; part map unchanged
- Decisions written or changed: WAY-423, WAY-424 written; WAY-420, WAY-235 changed; WAY-360 example only
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written whole or in part: none
- After correction 1: the return step ran on `a29d8507..3c6da583` and changed nothing (`reports/author-return2-report.md`); the part map gained `task-cycle/markdown_cell.py` in the trust boundary of `task-cycle` in the correction itself
- Rows of *Settlements to record* written: 1 WAY-423; 2 WAY-424; 3 WAY-420; 4 WAY-235; 5 WAY-235

## Request handoff

- Request URL and status: https://github.com/mariusznazar/the-way/pull/171, ready
- Description: `request.md` beside this record, written by `task-cycle/skill/request_template.md`; form check `task-cycle/request_check.py` exit 0, private paths check exit 0, 1 run each
- Writes to the task's line in the backlog: the request link
- Working copies left: none
- Directories of earlier tasks kept: none
- Corrections after the request opened:
  - correction 1, remarks `reports/correction-1-remarks.md`: item 8 · defect, item 8 · not-required
- Process remarks on the-way:
  - review of the whole change, reports/review-whole-report.md: Unclear: whether WAY-263 reaches a description that restates a decision the change does not write
    or change (WAY-375 in I-2); I graded I-2 Important by its consequence for a script that removes
    directories, not by WAY-263.
  - author, reports/author-report.md: Ruff is not on the path nor installed as a Python module; it stands in the main checkout's `.runs/quality-venv`, as the linter's test says.
  - author, reports/author-report.md: The handoff lists `WAY-199` to `WAY-418` to read without saying which the change touches.
