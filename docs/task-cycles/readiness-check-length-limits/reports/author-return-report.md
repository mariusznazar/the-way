Author return report — return step (step 11) of readiness-check-length-limits, on head `fd0fc7cc`

**Status:** done. **Commits:** none (nothing needed correcting).

**Return step lines**

- Foundation compared with code: yes, with the final code of `fd0fc7cc`. Compared WAY-118 (new paragraph, *Rationale*, *Rejected*, *Verification* `tests:` clause), `project-readiness-check`, WAY-05 and WAY-344 (named by the task), and the part map's `project-level` and `elements-common`. Found matching: the WAY-118 sentence (a projected decision over a limit blocks the approval; printed only in an approved definition) is what `check` (only with `--before-approval`) and `listed_lines` do; its *Verification* clause names the tests that hold it, and the pair of examples there concerns only the foundation search, which no test holds, so no part of a pair was removable; the invariant sentence still holds. The odd-heading findings the fix added are a reading of WAY-344 and need no sentence of their own; the invariant lists what the check rejects by example and is not made untrue by them.
- Search by the names and words the code adds (`measures`, `quoted_spans`, `begins_sentence`, `listed_lines`, `read_decisions`, `check_projected_decisions`, `listed:`, `condition h`, `words in all`, `ENTRY_LIMIT`, `SENTENCE_LIMIT`, `WORD_LIMIT`, `def excess`), whole repository, git-listed files, outside `.the-way`: every place that states what holds today agrees with the final code — `readiness_check.py` head, `foundation_text.py` and `foundation_check.py` heads, `definition_template.md`, `readiness_approval.md` 7.1, `projected_mode.md` 4.3, `decisions/template.md`, `read_sources.md`, `plan/skill/read.md`, `lead/skill/SKILL.md`, `existing_definition.md`. The other hits of `listed:` and `read_decisions` belong to other scripts (the foundation check's own `listed:` lines and its `read_decisions` method, task-cycle checks) and state nothing this change altered. No code of the same kind was left in two places.
- Decisions written: none beyond WAY-118's new paragraph, *Rationale* and *Rejected* (row 1, written in the foundation step and the fix).
- Invariants written: none new; `project-readiness-check` changed (named, the cycle's), written earlier.
- Environment facts written: none. Glossary terms written: none. Part-map changes: none — the `elements-common` sentence "the module that reads the text of an entry" still holds (the module now also counts the binding sentences against the limits of WAY-05; the word "reads" covers it), and `project-level` depending on `elements-common` is already listed.
- Projected entries written: none (the task has no projected source).
- Rows of *Settlements to record* written: row 1 (sentence of WAY-118), written; no other row.
- No choice binding after the merge was left without an entry that the questions of the decisions template give: the choices of the cycle (where the shared code lives, the form of `check` against `listed_lines`) are choices of the code, stated in the author reports.

**Unread material:** none (the foundation entries named above were read whole in the earlier turns; this turn re-read the part-map sections and the invariant, and read the search output).

**Searches not found or unclear:** none.

**Working copies:** none made in this turn; `.runs/author/` was removed in the previous one.
