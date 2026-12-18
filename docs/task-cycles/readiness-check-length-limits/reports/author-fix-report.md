Author fix report — fix 1 of readiness-check-length-limits (the one author, make-change: the fix of a review's findings)

**Status:** done. No finding held wrong.

**Commits:** `fd0fc7cc` (on `75ecc5c8`).

**Findings and how each was fixed**

- **I1** — one function `measures(paragraphs)` in `elements/common/foundation_text.py` returns the "paragraph N of its binding sentences has …" lines and the "its binding sentences have N words in all (at most 600)" line. `foundation_check.py` `check_length` and `readiness_check.py` `check_projected_decisions` both call it; neither imports `ENTRY_LIMIT` or `excess` any more. Searched `words in all`, `ENTRY_LIMIT`, `excess(`: one copy, in `foundation_text.py`. Tests: `elements/common/test_foundation_text.py` (new, `Measures`); the unchanged tests of `foundation_check.py` for the limits pass.
- **I2** — WAY-118 *Rejected* gains way a (stopping an approved definition too — every approved definition holding such a decision goes through the readiness approval again for a decision the log keeps shorter, `no cost to the product known`, as WAY-134 gives for a cost of the process) and way b (a warning that leaves the result as it is, tied to the entry's existing "a final checklist that only warns"); *Rationale* gains one sentence for the printed line after approval. Wording avoids names of files and scripts (WAY-05). The binding sentence is unchanged.
- **I3** — with `--before-approval`, condition h also reports a `###` heading under "Projected foundation changes" that is none of the template's five subsections (nor `### Candidates in progress`, which f reports), and a `####` heading under `### Decisions` that is no decision heading (`#### (new) — <question>` / `#### <PREFIX>-<NN> — <question>`, question not blank); each names the heading and the form expected. In an approved definition they are `listed:` lines like the length lines. Tests: `test_a_heading_under_decisions_that_is_no_decision_heading_is_a_finding_that_names_it` (hyphen, en dash, `(New)`, `D-40 (changed)`, empty question, plain words, an invariant heading; one finding each), `test_a_subsection_that_is_none_of_the_templates_is_a_finding_that_names_it` (`### Decision`, `### decisions`, `### Decisions and more`), `test_the_other_subsections_of_the_template_and_the_working_table_are_no_finding`, and the Command test of the approved case; the two earlier tests that held the quiet pass were replaced. The description of the head of the script, `definition_template.md` and `readiness_approval.md` 7.1 say it. Probe of the reviewer: all seven cases of `probe_headings.py` now give one h finding (covered by the tests above, not re-run as the probe is removed).
- **Minor 1** — `quoted_spans` is now a loop that, past the last `”` of the paragraph, searches with the straight-mark pattern alone (a curly opener cannot match there), so an unclosed opener is not rescanned to the end for each of its fellows. Identical result to `QUOTED.finditer`: 30000 random paragraphs of quotes, full stops and words, and `begins_sentence` at every start, 0 mismatches against `HEAD~1`'s code (script in `.runs/author/`, removed). Test `test_many_curly_openers_that_no_mark_closes_are_measured_quickly` (100000 openers) and four hand-counted cases in `test_foundation_text.py`.
- **Minor 2** — `>` lines are left out of the body instead of ending it; test `test_a_meaning_sentence_above_the_binding_sentences_leaves_them_measured` (and the earlier test that a meaning sentence of four sentences below is not counted still passes).
- **Minor 3** — fences are tracked in `read_decisions` as `split` tracks them; test `test_a_fenced_example_holds_no_heading`. This differs from `foundation_check.py`, which tracks none: named here, since the readiness check then measures what an agent would write as a real entry and not an example.
- **Minor 4** — wrapped: `readiness_check.py` head, `plan/skill/read.md`, `lead/skill/SKILL.md`, `readiness_approval.md`, `foundation_check.py` head. Lines still over 100 characters in the files I touched were over it before the change (tables of `definition_template.md`, `SKILL.md` frontmatter and others).
- **Minor 5** — one clause each in `project-level/lead/skill/SKILL.md` and `project-level/skill/existing_definition.md`: a line beginning `listed:` is no finding.
- **Minor 6** — the Command test asserts a line matching `^listed: h — line \d+: …4 sentences (at most 3)` and no `fail:`.

**Files changed:** `elements/common/foundation_text.py`, `elements/common/foundation_check.py`, `elements/common/test_foundation_text.py` (new), `project-level/readiness_check.py`, `project-level/test_readiness_check.py`, `foundations/decisions.md`, `project-level/definition_template.md`, `project-level/skill/readiness_approval.md`, `project-level/skill/existing_definition.md`, `project-level/lead/skill/SKILL.md`, `project-level/plan/skill/read.md`. Counts: `git diff --stat 75ecc5c8..HEAD`.

**Checks**
- The new tests of I3 and Minor 2, 3, 6 fail on the previous code and pass now: `python -B -m unittest test_readiness_check` (from `project-level/`) with `readiness_check.py` of `75ecc5c8` put back for a moment: `FAILED (failures=13)`; restored, 109 tests `OK`. I wrote the code first, then the tests, and saw them fail only that way (no test-first run; named as a departure).
- `python -B gate/run_tests.py project-level`, `elements/common`, `elements/part-map`, `agent-instructions`: all four exit 0 on the final tree. `python -B elements/common/foundation_check.py`: `0 errors`. ruff `format` and `check` on `project-level` and `elements/common`: clean. The whole gate was not run.

**Own-work check.** Requirement most likely not met: item 2 of the task, "neither script holds its own copy of the limits or the counting". Check: search of the repository for `words in all`, `ENTRY_LIMIT`, `def excess`, `SENTENCE_LIMIT`: each stands once, in `foundation_text.py` (plus the docstring of `check_length` naming the constants). Second: WAY-344 for the headings — the tests above name the missing form.

**Other places that state what changed:** searched `readiness check`, `listed:`, `reports nothing`, `must report`, `words in all`, `heading` forms: changed `definition_template.md` (limits item now names the heading findings), `readiness_approval.md`, `existing_definition.md`, `lead/skill/SKILL.md`; checked and unchanged `technology.md`, `close.md` (`--before-approval`, where h findings are findings), `read_sources.md`, `plan/skill/read.md` (already say it). The description of `foundation_text.py` (head) and `foundation_check.py` (head, `check_length`) name `measures`/the limits there.

**Choices:** the loop of `quoted_spans` over the reviewer's proposed pattern change, because a pattern `[“„][^”“„]*”` would change which passages `foundation_check.py` reads for an opener followed by another opener (this keeps its output identical; cost if wrong: a loop of eight lines in a shared module). WAY-118 *Rejected* names way b by tying it to the existing rejection instead of a second copy of its words.

**Reaches beyond the dispatch:** `foundations/decisions.md` WAY-134 (the passage on *Rejected* and `no cost to the product known`) and the *Rationale*/*Rejected* of WAY-118, read to write I2.

**Unread material:** the whole `review-whole-report.md` (the findings file was enough; no finding points to it for more).

**Searches not found or unclear:** none.

**Defects left uncorrected:** none. (Minor 7 is outside the task and not mine.)

**Working copies:** none made; `.runs/author/` held scratch (old copy of `foundation_text.py`, the equivalence script, run outputs) and was removed before return.
