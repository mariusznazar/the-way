# Planner report — ai-review-28-11-fixes

Status: done with concerns

- Plan: `.runs/task-cycles/ai-review-28-11-fixes/plan.md` — seven foundation entries (rows 1–7 of
  *Settlements to record*) and eight slices, every one `cheaper`.
- Size report: `.runs/task-cycles/ai-review-28-11-fixes/plan-size.md` — the last run of
  `python -B task-cycle/slice_size.py .runs/task-cycles/ai-review-28-11-fixes/plan.md` exited 0.
  Slices 1–6 `fits`. Slices 7 and 8 `fits by ranges of process-audit/audit_count.py`: they change
  only its docstring, and their *Read* names `process-audit/audit_count.py:111-214`.
- Risk marks (step 4: trust boundary yes): slice 4 `trust boundary — process-audit/record_items.py ·
  process-audit/audit_count.py`; slices 7 and 8 `trust boundary — process-audit/audit_count.py`
  (only their docstrings in that file). No other slice changes a file the part map names as a trust
  boundary. Slice 6 imports `process-audit/record_items.py` but does not change it. Irreversible
  operation: none.
- No open design choice (section 2) and no reserved choice. The plan takes the two *Questions carried
  to cycle* under *Choices*: the form of the handoff check, and the first word `spec` of the spec
  round.
- No slice changes a skill's `description:` or `name:`, and no slice touches
  `task-cycle/agent-types/`. No slice runs `skill_entry_points.py --write` or
  `agent_type_copies.py --write`.
- Rule of size (WAY-365, WAY-385: 110 lines a function, 1200 a file). I measured with `ast` on the
  base every script the slices change. Nothing stands over a threshold, so no slice has to move code
  out first. Closest to the limits: `process-audit/version_analysis.py` at 1067 lines, and
  `process-audit/audit_report.py` `versions_lines` at 84 lines. Slices 7 and 8 name the 1067 lines
  in their *Goal*, and their *Checks* run `agent-instructions`, which runs the size test.

## Order and the styleguide

The-way has no styleguide and no user interface, so the order-of-work example does not apply. The
order follows dependency:

1. the index script;
2. the four sentences the task gives word for word;
3. the handoff check;
4. the count's reading of the spec round, before the texts that write that form;
5. the template and the spec texts;
6. the record form check, which needs the reader and the template;
7. and 8. the per-repository cost, then the per-repository gate total, which change the same files.

Wherever two slices change one file, the later depends on the earlier:

- `process-audit/SKILL.md`: slices 2, 4, 7, 8;
- `process-audit/audit_count.py`: slices 4, 7, 8;
- `task-cycle/record_template.md`: slices 5, 6;
- the audit modules and their tests: slices 7, 8.

## Guidelines found missing or uncertain

- **`elements/common/decision_index.py` (slice 1) matches no kind row** in the index of
  `guidelines/coding.md`. It is not a check, a measuring report or a generator, so slice 1 reads
  `guidelines/coding.md` and `guidelines/testing.md` only.
- **`task-cycle/handoff_rows_check.py` (slice 3) has a `--fix` switch that rewrites the file it is
  given.** No kind describes that. `repository-changer` covers files of the repository's tree, and
  the handoff lies in ignored `.runs/`. The plan makes it a `check` that writes only under `--fix`
  (*Choices*).
- **The `shared-module` table of `guidelines/coding-shared-module.md` lists only its exemplar**, yet
  the process-audit modules the slices change are imported by other scripts: `record_items.py`,
  `version_analysis.py`, `series_summary.py`, `audit_report.py`. The plan reads that file for slices
  4, 7 and 8 all the same.
- `guidelines/coding-generator.md` applies to no slice: no generator is touched.

## Reaches beyond the dispatch

- `guidelines/coding-repository-changer.md`, read whole: to classify the `--fix` switch of the
  handoff check.
- `elements/part-map/template.md:88-125` ("Allowed dependencies") and
  `foundations/glossary.md:37-41` (dependency of a part): to see whether a script of `task-cycle`
  may import `process-audit/record_items.py`.
- `elements/part-map/test_cross_part_imports.py:1-50`, the docstring: to check that such an import
  breaks the invariant `cross-part-imports` unless *Depends on* allows it.
- `elements/decisions/skill/SKILL.md:30-45`: to check how the new decision of row 2 can be held
  (WAY-12).
- `git show 399b46c7:docs/task-cycles/small-fixes-from-ai-review-and-audit/reports/executor-2-handoff.md`
  and `review-slice-2-handoff.md` in the-way's history: to see how a copied slice section stands in
  a real handoff. The section is under `## Your slice, word for word from the plan`, as
  `### Slice <id> — …`, followed by `## Notes …` or `## What you return …`.
- `task-cycle/skill/request_template.md:325-340, 505-515, 570-579` and
  `task-cycle/skill/correction.md:20-80`: to see where the way out of WAY-295 reaches the request,
  and what the correction gives its reviewer.
- `foundations/decisions.md` read whole beyond the *Decisions in play*: WAY-344 (first paragraphs,
  3043-3072) and WAY-385 (11378-11425). I needed them for the new scripts' missing fields and for
  the rule of size.

## Working copies

- `.runs/planner/` held my working files:
  - `index.md`: the list of sections from `decision_index.py --sections`;
  - `sel.md`: the index of my selection;
  - `fsize.py`: a script that counted function and file sizes with `ast`;
  - `ranges.txt`: the line ranges of the decision headings.

  I removed it with `rm -rf` on its full path; it no longer exists. Nothing from it is needed in
  `reports/`.

## Concerns and questions for the orchestrator

1. **The record form check makes `task-cycle` depend on `process-audit`** (slice 6). The check that
   *To do* 5 puts in `task-cycle/` reads with `process-audit/record_items.py`. Today the
   `task-cycle` part's *Depends on* does not name `process-audit`, so the import would fail
   `cross-part-imports`.
   - Proposed answer: slice 6 adds `process-audit` to that *Depends on*, and its commit names the
     source.
   - Evidence: `elements/part-map/template.md:113-115` lets a change write "a dependency that a
     settlement of the task names". To do 5 and the answer at `task.md:117-118` name both the script
     and the reader it must use. A two-way dependency is already allowed between `task-cycle` and
     `project-level`.
   - If you hold that the task does not name this dependency, the template sends it to the human,
     and slice 6 cannot be made as planned.
   - Recorded under *Choices*.
2. **The writer of row 4 may also need to extend WAY-287** (foundation step).
   `foundations/decisions.md:7925-8054` lists "a listing of the remarks check that the cycle holds
   wrong (WAY-295)" among the request's items. Once row 4 extends WAY-295's way out to
   `record_form_check.py`, WAY-287's list and its template either cover that listing too or need a
   word. The search of the foundation (WAY-33) by the agent writing row 4 should meet it. Slice 6
   already changes the request template (item 10, *Checks*, the variant row), so that the skill's
   way out reaches the request.
3. **Q3 per repository is often `unknown`** (slice 7). The plan reads WAY-417's "a version against
   the previous version of its series" literally. A repository's row for a version is compared
   with the same repository's row for the version just before. Where that version has no cycle of
   the repository, Q3 is `unknown`, as the gate times' directory rows already behave. Many
   per-version rows will show Q3 `unknown`; the image and the comparison before and after a fix,
   where the task's evidence lies, give answers.
   - The alternative is to compare with the previous version that holds cycles of that repository.
     That would need a sentence in WAY-417 or in row 5, which the task does not carry.
   - If you prefer it, the writer of row 5 would word it and slice 7's *Goal* would change.
4. **The new decision of row 2 must be held** (foundation step). WAY-12 has the foundation check
   report a new decision that nothing holds. The sentence is a reviewer's grading rule, so no test
   holds it, and it needs a pair of examples. `elements/decisions/skill/SKILL.md:36-39` lets the
   foundation step propose one in a cycle, accepted at the merge (WAY-114). This is no gap in the
   plan, but the foundation agent has to do it.
5. **The correction's remarks file and the cost share** (not covered by any slice). The template
   form for a correction that *To do* 5 asks for names `reports/correction-<n>-remarks.md`.
   WAY-337 ties a round's turns only where the messages of the correction and of its review name
   that path. `task-cycle/skill/SKILL.md:246-249` asks this of the messages of a fix.
   `task-cycle/skill/correction.md:43-45` gives the remarks "in place of a findings file", without
   saying so. No *To do* item names `correction.md`, so the plan leaves it as it is. The share of a
   correction round stays `unknown` where its messages do not name the remarks file.
6. **Row 3's sentence must use the form the plan chooses.** That form is the word `spec` and the
   path, with no field of contradiction. Please give the plan's *Choices* row on the spec round
   (`plan.md:507-522`) to the foundation agent with the rows.

## Unread material

- `guidelines/coding-generator.md`: read whole; it does not apply to any slice.
- The code I read only in parts, as far as I needed to cut slices:
  - `process-audit/audit_count.py`: lines 1-40 and 80-214, the imports and the function list;
  - `process-audit/version_analysis.py`: lines 575-1066;
  - `process-audit/series_summary.py`: lines 140-329;
  - `process-audit/audit_report.py`: lines 100-140, 373-452 and the function list;
  - `process-audit/record_reading.py`: lines 585-610 and 655-749;
  - `task-cycle/skill/SKILL.md`: lines 225-264, 440-549 and 818-941;
  - `task-cycle/change/SKILL.md`: lines 60-129;
  - `task-cycle/review/SKILL.md`: lines 130-174;
  - `task-cycle/remarks_check.py`: lines 1-40;
  - `task-cycle/slice_size.py`: lines 1-70;
  - `elements/common/decision_index.py`: lines 1-30 and 315-370.
  - The test files I listed by their test names alone; I did not read them.
- The invariants of the touched parts, `foundations/invariants.md`: I listed every entry whose
  *Part* names a touched part or `every`. I read lines 80-185, 371-410, 421-480 and 555-579 whole.
  The others I read by their heading and *Part* line alone: the entries at lines 1-79, 284-300 and
  481-554 (among them `skill-entry-points`, `repository-changer-acts-only-when-told`,
  `command-runner-passes-exit-code`, `cycle-stages-refuses-crafted-names` and
  `gate-times-refuses-impossible-entry`). No slice touches their files, or the touched file is no
  script of their kind.
- All other files and entries the dispatch names I read whole: the task, the fifteen decisions of
  *Decisions in play*, the part map entries of the touched parts and the six guideline files.

## Searches not found or unclear

- `task-cycle/skill/planning.md` at the base does not hold the sentence that *To do* 2 quotes as
  its starting text ("Where the copied section names a row of the task's *Settlements to record*
  by its number…"). `git grep "row's words"` finds nothing. I read it as wording to start from
  (the task: "zdanie, od którego brzmienie wychodzi"), and slice 3 writes it changed as the task
  says.
- The words "z kreską sprzeczności" in *To do* 5, on the new check reading with the count's reader,
  are unclear. I read them as: the check also fails, with the count's reason, where a `findings`
  sub-item carries no mark of contradiction. That is what `read_contradiction` in
  `process-audit/record_items.py:348-349` reports.
- In the-way's tree at the base, no slice handoff of a planned cycle shows the copied section. The
  committed records are removed from the final tree, so I took the form from git history (commit
  `399b46c7`; see the reaches above).
- `rg -U` behaved oddly while I checked the patterns of the plan's *Checks* against the task. The
  pattern `line\s+.decision:.,` found nothing, though `line .decision:.,` and `.decision:.,` both
  match the same text. The plan's patterns use `\W` for a backtick; each was checked against the
  task text, which holds the passages, and matched once.
