Author report — readiness-check-length-limits (the one author, make-change)

**Status:** done

**Commits** (branch `task/readiness-check-length-limits`, base `389d57f1`)

- `6b9b100c` — moves the three limits and the count of a paragraph (`excess`) into `elements/common/foundation_text.py`; `foundation_check.py` imports them. No change of what `foundation_check.py` reports.
- `75ecc5c8` — condition h of `project-level/readiness_check.py`, its tests, WAY-118 and `project-readiness-check`, the docs.

**Files changed**

- `elements/common/foundation_text.py` — adds `SENTENCE_LIMIT`, `WORD_LIMIT`, `ENTRY_LIMIT`, `quoted_spans`, `excess`; `begins_sentence` takes optional precomputed `spans` and finds the quoted passage by bisection.
- `elements/common/foundation_check.py` — own copies of the limits and `excess` removed; imports `ENTRY_LIMIT`, `excess` from `foundation_text`; the description of the head names where the limits stand.
- `project-level/readiness_check.py` — condition h, `listed_lines`, description at the head, import of the shared module.
- `project-level/test_readiness_check.py` — class `DecisionLengths` (19 tests) and 3 tests in `Command`.
- `foundations/decisions.md` (WAY-118: one paragraph, one sentence; *Verification* gains `tests:`), `foundations/invariants.md` (`project-readiness-check`).
- Docs: `project-level/skill/readiness_approval.md` (7.1), `elements/common/projected_mode.md` (Step 4.3), `elements/decisions/template.md` ("Fields and their readers" row of binding sentences, "Binding sentences" item on `foundation_check.py`), `project-level/definition_template.md` (status table row, section "Projected foundation changes": the item on what is checked at the readiness approval and a new item on the limits), `project-level/task/skill/read_sources.md`, `project-level/plan/skill/read.md`.
- Line counts: `git diff --stat 389d57f1..HEAD`.

**What the change does (task items)**

1. Condition h: each projected decision under `### Decisions` whose heading is `#### (new) — <question>` or `#### <PREFIX>-<NN> — <question>` is read like `foundation_check.py` reads an entry (`binding`), and a paragraph over 3 sentences or 300 words, or all binding sentences over 600 words, is a finding at the heading line: "`<heading>`: paragraph N of its binding sentences has 4 sentences (at most 3)" / "its binding sentences have 601 words in all (at most 600)". With `--before-approval` it is a finding (exit 1). Without it `main` prints it as `listed: h — line N: ...`, counted in no total, exit code unchanged.
2. One code: limits, `excess`, `binding`, `begins_sentence` live in `foundation_text.py`; neither script holds a copy.
3. `readiness_approval.md` 7.1 routes a finding of condition h to the decisions skill in projected mode, which words it by the third paragraph of WAY-05.
4. The places that say what the script checks or that no script checks a projected entry were changed (listed under "Other places").
5. `read_sources.md` sends the `listed:` line, heading and measure, to *Questions carried to cycle* of the document of the task that is to write that decision.

**Checks** (all from the worktree root unless noted; the whole gate was not run)

- `python -B -m unittest test_readiness_check.DecisionLengths test_readiness_check.Command` (from `project-level/`), written first, before the code: failed, `FAILED (failures=13)`, each on an assertion (e.g. `AssertionError: 0 != 1` on the exit code of the approval test); a stub `listed` field existed so that no test stopped on a missing name. After the code: `OK`, 102 then 103 tests, exit 0. The invariant `project-readiness-check` is seen failing and passing: its new tests failed with the code stubbed, and again with the call of `check_decision_lengths` in `check` switched off for a moment (`FAILED (failures=11)`, restored before the commit), and pass now.
- `python -B gate/run_tests.py project-level` — exit 0 (about 2.5 min, run last after all edits).
- `python -B gate/run_tests.py elements/common` — exit 0 after the shared-module commit (about 3 min, includes `test_foundation_check.py`, whose tests for the limits stay unchanged); rerun on the final tree (`75ecc5c8`) — exit 0.
- `python -B gate/run_tests.py elements/part-map` — exit 0 (imports of the new `project-level` to `elements/common` stay within the part map); `agent-instructions` — exit 0 (size invariant, linter, formatter, skill entry points); `product-guidelines` — exit 0; `instruction-files` — exit 0 (5 skipped by the suite).
- `python -B elements/common/foundation_check.py` — `0 errors` on the final tree.
- Equivalence of the moved count with the old one: a script in `.runs/author/` ran the `HEAD` version of `begins_sentence` and the old `excess` against the new ones on 20000 random paragraphs of full stops, quotes (straight and curly) and words, and on every `start` of each: 0 mismatches.
- ruff (the main checkout's `.runs/quality-venv`): `format` unchanged, `check` passed on `project-level` and `elements/common`.

**Own-work check (WAY-164).** The requirement most likely not met: "the script must never crash and must read crafted input as the *Description* gives". Checks written and run: a definition with no `### Decisions` subsection (none, or only `### Invariants`), headings of unexpected shape (`#### Some words`, `#### (new) —`, an invariant's heading, `##### (new) — Deep?`), an entry outside `### Decisions`, an empty and a blank-only binding text, a heading that is the last line, a meaning sentence with 4 sentences (no finding), a 40000-sentence paragraph (measured, two findings, quick), a definition with a section missing in approved mode (exit 1, no crash). All pass. Second likely miss: approved definitions must stay green for `plan_state.py`, which takes every finding of `check()` as a failure; a test holds that `check()` gives no h finding after approval and that the line comes from `listed_lines`.

**Walkthrough.** The change alters no behaviour of a screen, API or running product; it alters the output of a command-line check of a file, covered by the tests of `main` above.

**Choices**

- Where the shared code lives: `elements/common/foundation_text.py`, which the part map assigns as the module that reads the text of an entry and which already holds `binding` and `begins_sentence`; the limits and `excess` are what turns that reading into a measure. Rejected: a new module (a second module for two constants and one function that depend on `begins_sentence` would split what changes together), and `foundation_check.py` (importing it from `project-level` would load the whole checker and its git reading; `foundation_text.py` runs nothing at import and reads no file). `readiness_check.py` imports it with `sys.path.insert` of `elements/common`, as `plan_state.py` already does. Cost if wrong: a move of three names.
- `begins_sentence` was quadratic in the number of full stops (it scanned all quoted passages for each); on 60000 sentences the old count did not finish in 2 minutes, which matters now that a trust boundary calls it. Changed to compute the quoted passages once and bisect; result identical (see the equivalence check). Rejected: leaving it, since "very long paragraphs" were named in the handoff. Not fixed and named: a paragraph of very many `“` openers with no closer is still quadratic inside the regex `QUOTED` (guess: from the pattern `[\u201c\u201e][^\u201d]*\u201d`, not measured).
- `check()` returns the h findings only with `before_approval=True`; the printed lines come from the separate `listed_lines(text)`. Rejected: a `listed` flag on `Finding`: `plan_state.py:644` and `plan_check.py` take every finding of `check` as a failure, and approved definitions with a decision over a limit (the MVP2 case of the task) would have stopped the plan state upkeep.
- Which headings are decisions: `#### (new) — <non-blank question>` and `#### <PREFIX>-<NN> — <non-blank question>` only, under the `### Decisions` subsection; any other heading is not read (not a finding). The body is read as `foundation_check.py` reads an entry (up to the next line beginning with `#`, `binding` stops at the first field or `*Rationale:*`/`*Rejected:*`), and also stops at the meaning line (`>`), so that a malformed entry with no field does not count its meaning sentence. Fences are not tracked, as in `foundation_check.py`.
- Condition letter `h` follows `a`–`g`. No change of the exit codes in the head description beyond the text of h.
- WAY-118: the new sentence stands in a second paragraph of its own (the first paragraph already has three sentences, so a fourth would exceed WAY-05). The sentence is a part of the entry's own question set apart. *Verification* names `tests:` besides the invariant.
- The size rule (WAY-385): `readiness_check.py` was 457 lines and gains about 70 (estimate 70, threshold 1200); `foundation_check.py` only loses lines; no function over 110 lines. No move ahead of the threshold was needed.

**Entries written**

- WAY-118, new paragraph — `row 1`. Meaning (en): a projected decision over the limits of WAY-05 also stops the readiness approval, and in a definition already approved the check only prints it. Znaczenie (pl): przewidywana decyzja ponad limitami WAY-05 zatrzymuje także zatwierdzenie gotowości, a w definicji już zatwierdzonej skrypt ją tylko wypisuje.
- `project-readiness-check` (changed sentence: adds "or a projected decision whose binding sentences run past a limit of WAY-05") — `the cycle's`. Meaning (en): before approval the readiness check rejects a definition with a projected decision over the limits of WAY-05. Znaczenie (pl): przed zatwierdzeniem sprawdzenie gotowości odrzuca definicję z przewidywaną decyzją ponad limitami WAY-05. (The task asks for the update of the invariant where it lists what is rejected; no row carries it.)
- No projected entry of the task's sources; no new term or fact.
- Tests holding sentences: `decision: WAY-118 "A projected decision whose paragraph of binding sentences runs past three sentences or 300 words"` on two tests, `decision: WAY-05 "A decision entry opens ..."` on the class; `invariant: project-readiness-check` on three tests.

**Other places that state what changed**

Searched (whole repository, git-listed files, multi-line, and by the distinctive words `readiness check`, `readiness_check`, `counts the limits`, `no script checked`, `300 words`, `reports nothing`): changed — `readiness_check.py` head description; `projected_mode.md` Step 4.3; `decisions/template.md` (row of binding sentences and the "Binding sentences" item); `definition_template.md` (status row `awaiting approval`, the item "At the readiness approval a projected entry holds whole", a new item on the limits); `readiness_approval.md` 7.1; `read_sources.md`; `plan/skill/read.md` ("must report nothing" now "no finding, a line beginning `listed:` being none"); `foundation_check.py` head (where the shared names stand); `foundation_text.py` head. Found and left, they state what `foundation_check.py` does and it did not change: `README.md:88`, `agent-instructions/README.md:15`, `foundation_check.py` head lines 103-110. Found and left: `project-level/skill/technology.md:7`, `technology/close.md:6` (`--before-approval ... reports nothing`: holds, h is a finding there and a definition at that stage has no decision over a limit only if h passes — they send any finding to `define-project`); `lead/skill/SKILL.md:46`, `skill/existing_definition.md:10` (a `listed:` line is no finding there; they read findings). `foundations/part_map.md` (`project-level` sentences, trust boundary) still hold. Code taken over: the limits and `excess` (one copy, merged into `foundation_text.py`); no other copy found (searched `SENTENCE_LIMIT`, `WORD_LIMIT`, `ENTRY_LIMIT`, `def excess`); `decision_index.py` and `migrate_foundation.py` do not use them.

**Reaches beyond the dispatch.** None except the decision `WAY-385` (read whole), `WAY-19` (not opened), and the files `elements/decisions/skill/projected.md`, `elements/common/projected_mode.md`, `elements/invariants/skill/write.md` read whole to write entries; `project-level/plan_state.py:630-655` (partial) after the search for users of `readiness_check.check`.

**Working copies.** `.runs/author/` held the decision index (`index.md`), the old copy of `foundation_text.py` (`old_text.py`), the equivalence script (`equiv.py`), a backup of `readiness_check.py` and run outputs; no worktree or clone was made; the directory is ignored and its files were removed before return.

**Unread material:** `guidelines/coding-command-runner.md`, `coding-generator.md`, `coding-measuring-report.md`, `coding-repository-changer.md` (first lines judged not to apply: no command runner, generator, report or changer written); decisions of the index other than WAY-05, WAY-118, WAY-344, WAY-385, WAY-12 (the last two partial: WAY-12 only as quoted by the index) were read in the index, not whole; WAY-344 fully applied by the existing structure (a definition with no `### Decisions` subsection is no missing field of the check: the subsection is optional, as the template says). `elements/glossary/skill`, `part-map/skill`, `environment-facts/skill` not read: no entry of those kinds.

**Searches not found or unclear:** none. (Unclear: the handoff says `project-level/plan_check.py` is not to be touched; it is not, but `plan_state.py` calls `readiness_check.check` and was kept green by the design above.)

**Defects left uncorrected:** none beyond the quadratic `QUOTED` regex on many unclosed `“` named under Choices.

**Mismatch with the cycle's rules.** None. The one value that did not pass my reckoning: none.
