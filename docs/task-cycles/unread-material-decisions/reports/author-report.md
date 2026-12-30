# Author report: unread material decisions

**Status:** done

## Commits (base d1746f45, not pushed)

- 39fa9c83 Skip fenced blocks at any indent when judging the language of a task
- acd6607c Say beside a line range in a slice's Read which function or test it covers
- e469e433 Check that each report with unread material has the orchestrator's decision
- b2ca6b4e Keep WAY-442 to what the task's settlement gives

## Files changed (added, removed)

- `foundations/decisions.md` 33, 0 (WAY-442)
- `guidelines/coding-check.md` 1, 0
- `task-cycle/unread_material_check.py` 209, 0 (new)
- `task-cycle/test_unread_material_check.py` 245, 0 (new)
- `task-cycle/remarks_check.py` 44, 21 (`record_cycle`, `report_names`, `section_end`, `label_body` taken out for the new script to use; no change of behaviour)
- `task-cycle/request_check.py` 1, 1
- `task-cycle/test_request_check.py` 13, 0
- `task-cycle/skill/SKILL.md` 28, 4
- `task-cycle/skill/request_template.md` 2, 1
- `task-cycle/record_template.md` 8, 0
- `task-cycle/plan/SKILL.md` 3, 1

## Foundation entries

WAY-442, `row 1`.

- EN: For each report of a cycle with unread material the cycle record holds the orchestrator's decision; a script lists the reports that lack it before the next dispatch and before the record is committed, and only lists a report without that section, with no error, which narrows WAY-344.
- PL: Każdy raport cyklu z nieprzeczytanym materiałem ma w zapisie cyklu decyzję prowadzącego; skrypt wypisuje raporty bez niej przed następnym zleceniem i przed zatwierdzeniem zapisu, a raport bez tej części tylko wymienia, bez błędu, co zawęża WAY-344.

## Checks

| Command | Exit |
|---|---|
| `python -B -m unittest task-cycle/test_unread_material_check.py`, against a stub script (test first) | 1, 39 failures |
| `python -B -m unittest task-cycle/test_request_check.py -k indented`, against the old `FENCED_TEXT` (test first) | 1, both new tests failed |
| `python -B -m unittest task-cycle/test_unread_material_check.py` | 0, 17 tests |
| `python -B -m unittest task-cycle/test_remarks_check.py` | 0, 77 tests |
| `python -B -m unittest task-cycle/test_request_check.py` | 0, 76 tests |
| `python -B -m unittest task-cycle/test_tracked_files_private_paths.py` | 0 |
| `python -B -m unittest process-audit/test_record_items.py` | 0 |
| `python -B -m unittest process-audit/test_record_reading.py` | 0 |
| `python -B -m unittest process-audit/test_audit_count.py` | 0, 216 tests, 357 s |
| `python -B -m unittest elements/common/test_foundation_check.py` | 0, 236 tests, 183 s |
| `python -B gate/run_tests.py agent-instructions`, first run | 1: the formatter test named `task-cycle/test_request_check.py` |
| the same after `ruff format` | 0, 53 tests |
| `python -B gate/run_tests.py product-guidelines` | 0, 14 tests |
| `python -B elements/common/foundation_check.py` | 0 errors |
| `ruff format --check --config ruff.toml task-cycle`, after the last commit | 0 |
| `ruff check --config ruff.toml --ignore-noqa` on the changed `.py` files of `task-cycle/` | 0 |

The full gate was not run, as the handoff says; CI runs it.

## Own-work check

Requirement most likely missed: the script recognises the section in every form reports use (a joined heading, a label bold or not). A wrong form shows only as a line that changes no exit code. Check: the script's reading was run over the 1680 stage reports of the-way's records from git history, listing each report in which it found no section although a heading or the start of a line named unread material. It listed none. It found no section in 681 reports and a section that needs an entry in 667.

## The walk

The-way has no walk. Real run of the new script (WAY-437) on the record `docs/task-cycles/fewer-test-reruns` at bceb98ab:

```
.../reports/author-report.md: no entry in Slices or Events
.../reports/review-whole-report.md: no entry in Slices or Events
.../reports/correction-1-remarks.md: no **Unread material** section
checked: 9 reports, 2 with unread material, 2 without an entry, 1 without the section
exit 1
```

Both listed reports do name unread material, and that record predates the entry form. The last line of the listing is the human's remarks file, which the rule of which files are reports (WAY-294) takes in; it changes no exit code.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| The new script imports `remarks_check` for the reading of records and sections, as the modules of `process-audit` already do | a new shared module that both import | a rename of the imports of `process-audit` later |
| A missing table: exit 2 where `## Events` holds no table, or `## Slices` is absent or empty, once a report needs an entry. A sentence in place of the *Slices* table stands for no slices, as one-author records write it | requiring a table under both headings | a planned cycle whose *Slices* table was replaced by prose gets exit 1 with its reports listed, not exit 2 |
| An entry counts only with what stayed unread and one of the three outcomes, in a table cell | the prefix with the report's name alone | a free wording of the outcome is listed, and the orchestrator rewrites it |
| A section with no entry under it counts as no section (listed, exit 0) | treating it as empty, or as needing an entry | an emptied section passes with only its line |
| A label with a colon or full stop counts at any line start | only at the start of a paragraph, as the searches label | a wrapped sentence of that shape asks for one entry too many |
| The check of unread material on the original is added inside step 1 of "The record before it is committed" | a step of its own, renumbering steps 2-7 | none seen |
| The script's call and exit codes stand in a section of their own, "The check of unread material", which the paragraph names | inline in the paragraph on agents' reports | none seen |
| The request's *Checks* list names the last run of the new check (`request_template.md`) | leaving it out | one more line in each description |
| WAY-442 holds no list of the three outcomes and no sentence on the whole-change reviewer; the skill, the template and the script's test hold them | writing them into the entry, which would mark it `the cycle's` | none seen |

## Reaches beyond the dispatch

- `elements/decisions/template.md`, `elements/common/rules.md`, `way_of_working.md`, `elements/decisions/skill/read.md` and `decide_entry.md`: the decision skill names them.
- `guidelines/coding-shared-module.md`: to judge whether to take the shared reading into a module.
- `process-audit/` by search: the uses of `remarks_check`.
- The withdrawn numbers of the decision log (WAY-325, WAY-326): the earlier rules on unread material.
- `task-cycle/skill/request_template.md`: it lists the checks of the record.
- The records of earlier cycles from git history: the forms of the section and the real run.

## Order of reading

`task-cycle/skill/SKILL.md`, `request_check.py`, its test, `plan/SKILL.md` and `request_template.md` were read in part before I changed them and whole after the commits. The whole reading called for no further change.

## Working copies

`.runs/author/` of the worktree held the extracted records, the archive of the real run, edit scripts and test logs. It was removed. No git worktree was made. `.runs/index.md` and `.runs/sections.md` are not mine and were left.

## Other places that state what changed

Searched: `unread` and "unread material", `remarks_check`, "three checks", "as a range", "whole or in part", "fenced code" and "fence", "limits the checks", the step numbers of "The record before it is committed".

- Changed: `task-cycle/skill/request_template.md`, *Checks* (the list of the record's checks); step 7 of "The record before it is committed" ("the runs of step 1"); the table of files in `guidelines/coding-check.md`.
- Read and left as they hold: `SKILL.md` "The end of a code review" (settle the gap "in one of the ways Start and record gives"), `request_template.md` item 14 and its "three checks on the record and its copy" (the new check does not run on the copy), `SKILL.md` step 12's "three checks", `correction.md` on a reviewer reading what stayed unread.
- Code repeated: the listing of a record's reports, the end of a heading's section and the body of a label's section now stand once, in `remarks_check.py`. `request_check.split_lines` differs from `remarks_check.split_lines` on purpose (it keeps tabs) and was left apart.

**Unread material:** none

**Searches not found or unclear:**
- The task says a missing table is an error "in which the entry is to stand", and the script cannot tell from a report's name which of the two tables that is; and one-author records write a sentence in place of the *Slices* table. I settled it as the second row of *Choices* gives.
