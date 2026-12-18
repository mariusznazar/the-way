# Findings for the fix — from review-whole-report.md (reviewer's words)

## Blocking findings

### I1 — Important — the count of all the binding sentences against 600 words, and the wording of both measures, stand as a copy in each script (task item 2)

Place: `project-level/readiness_check.py:388-399` (`check_decision_lengths`) and
`elements/common/foundation_check.py:855-864` (`check_length`).

What is wrong: task item 2 requires that "Liczenie zdań i słów, wycinanie zdań wiążących i trzy
limity są jednym kodem, którego używają oba skrypty … żaden z nich nie trzyma własnej kopii limitów
ani liczenia". The change shares `binding`, `excess` and the three constants, but the count of the
words of all the binding sentences of a decision and its comparison with the 600-word limit are
written twice, line for line:

```python
words = sum(len(paragraph.split()) for paragraph in paragraphs)
if words > ENTRY_LIMIT:
    found.append("its binding sentences have %d words in all (at most %d)" % (words, ENTRY_LIMIT))
```

and so is the list comprehension that turns `excess` into `"paragraph %d of its binding sentences
has %s"`. The whole-entry count is one of the three counts WAY-05 names (paragraph sentences,
paragraph words, all words); it is "liczenie", and each script holds its own copy of it.

Why it matters: the task exists so that the readiness check counts exactly what the foundation check
counts and names it the same way (item 1: "tak jak nazywa je `foundation_check.py`"). A later change
of how the whole entry is counted or worded in one script — the definition of a word, the 600-word
measure, the message — leaves the other counting the old way, and nothing fails: no test compares
the two scripts. This is also code the change repeats from code that exists instead of merging it
(WAY-420).

Evidence: the two passages above; `grep -n "words in all" project-level/readiness_check.py
elements/common/foundation_check.py` gives one copy in each.

Proposed fix: one function in `elements/common/foundation_text.py`, for example
`measures(paragraphs)`, returning the list of "paragraph N of its binding sentences has …" and
"its binding sentences have N words in all (at most 600)", used by both `check_length` and
`check_decision_lengths`; `ENTRY_LIMIT` then need not be imported by either script.

Contradiction: no

### I2 — Important — WAY-118's new sentence carries neither the way not chosen of settlement row 1 nor its reason

Place: `foundations/decisions.md:3926-3929` (the new paragraph of WAY-118), with its *Rationale* and
*Rejected* at `foundations/decisions.md:3948-3957`, which the change leaves as they were.

What is wrong: row 1 of *Settlements to record* goes to "sentence of WAY-118", and its source is
"odpowiedź na pytanie 1 (drogi niewybrane: a, b pod nim)". The answer to question 1 keeps two ways
not chosen: a) "zatrzymuje zawsze, także w definicji już zatwierdzonej — a zmusza do ponownego
zatwierdzania MVP2 dla decyzji, które dziennik już trzyma krócej", b) "tylko ostrzega, bez zmiany
wyniku". WAY-134 binds the cycle to give "a decision written from a row as its rejected options
only the ways not chosen that the row's source keeps", a way with only a cost of the process (a step
to repeat, as a's re-approval) standing there "with `no cost to the product known`"; its rationale
says the ways the human saw and did not choose "outlive the conversation that showed them only in
the task document". WAY-118's *Rejected* gains nothing: way a stands nowhere in the entry, and the
reason why an approved definition only gets a printed line ("a definition already approved is not
approved again for a decision the log holds shorter") stands only in the docstring of
`readiness_check.py:37-38`, not in the decision's *Rationale*. Way b is near the existing rejection
"a final checklist that only warns", as the human's own words under b say, so b alone would be
arguable; a is not.

Why it matters: the row's own column says what the cycle would otherwise guess — "a późniejsza
zmiana może wtedy wrócić do odrzuconej drogi a albo b bez śladu". With the sentence written and a
left out of *Rejected*, a later change that makes the check stop approved definitions too meets no
trace that the human turned that way down, which is the exact loss the row was accepted to prevent.

Evidence: `git diff 389d57f1 75ecc5c8 -- foundations/decisions.md` adds only the paragraph and the
`tests:` clause of *Verification*; task document, *Questions to settle* 1 and *Settlements to
record* row 1.

Proposed fix: add to WAY-118's *Rejected* the way a, in its source's words and cost (stopping an
approved definition too — every approved definition holding a projected decision longer than the
log keeps it goes through the readiness approval again; `no cost to the product known` if the cycle
reads that cost as one of the process only, as WAY-134 gives), and either b or a note that it is the
already rejected warning; add one sentence of *Rationale* for the printed line after approval.

Contradiction: yes — WAY-134, and settlement row 1 with the answer to question 1 of the task
document (its ways not chosen a and b)

### I3 — Important — a projected decision under a heading or subsection that departs from the template is silently not measured, and a test holds that quiet pass (WAY-344)

Place: `project-level/readiness_check.py:91-92` (`DECISIONS`, `DECISION_HEADING`) and `:360-380`
(`projected_decisions`); `project-level/test_readiness_check.py`,
`DecisionLengths.test_a_heading_that_is_no_decision_heading_is_not_read` and
`test_an_entry_outside_the_decisions_subsection_is_not_read`.

What is wrong: the task's *Decisions in play* puts the new reading under WAY-344 ("skrypt gotowości
zaczyna czytać przewidywane decyzje definicji, więc to czytanie podlega tej regule"). WAY-344: where
a field the script looks for data by "is missing or stands under another name the script ends with
an error that names it, never guessing and never reading the absence as an empty value"; a check of
form "reports a missing field whose presence it checks as a finding of its list, with exit code 1";
and "each reading of a file that the rule covers has one test that gives the file without one of the
fields it needs and asserts the failure that names that field". The new reading looks for data by
two such fields: the subsection heading `### Decisions` and the decision heading
`#### (new) — <question>` / `#### <PREFIX>-<NN> — <question>`, which
`project-level/definition_template.md:322-332` makes the only headings an entry under
`### Decisions` may carry. A decision whose heading or subsection stands under another name is read
as no decision at all: no finding of h, of the structure or of any other condition, exit code 0
with `--before-approval`, so the readiness approval passes with a decision over the limits — the
very failure the task exists to stop. The change's tests assert that quiet pass instead of a
failure that names the field, and no test of the new reading gives the file without a field and
asserts its failure.

Why it matters: this is the trust boundary the part map names for `project-level/readiness_check.py`;
a hyphen or an en dash in place of the em dash, `### Decision` or `(New)` is an ordinary slip of a
writer, and the result is a definition approved with an over-limit decision that surfaces only at
the plan's review or the task's foundation check — the cost the task's *Need* describes.

Evidence: probe `.runs/review-whole/probe_headings.py` (removed; its cases and output below), each
definition holding one projected decision of four sentences, run through `readiness_check.check(text,
True)` at the head:

```
baseline em dash                                        h=1 other=[]
hyphen instead of em dash                               h=0 other=[]
en dash instead of em dash                              h=0 other=[]
subsection '### Decision'                               h=0 other=[]
subsection '### decisions'                              h=0 other=[]
'(New)' capital                                         h=0 other=[]
'D-40 (changed)'                                        h=0 other=[]
```

A fix does not reach the approved definitions the task names: in the five loop2 definitions of the
author's notes no `####` heading under `### Decisions` departs from the decision form and no `###`
heading under "Projected foundation changes" lies outside the template's five subsections
(probe `.runs/review-whole/probe_loop2_headings.py`, removed: "odd decision headings: 0 odd
subsections: 0" for each).

Proposed fix: with `--before-approval`, report as a finding a `###` heading under "Projected
foundation changes" that is none of the template's subsections (and not `### Candidates in progress`,
which f already reports), and a `####` heading under `### Decisions` that is no decision heading,
each naming the heading and the form expected; one test that gives the definition with such a
heading and asserts the finding that names it; the two tests named above turned to assert it. In a
definition already approved, list it as the h lines are listed, so that `plan_state.py` stays green.

Contradiction: yes — WAY-344 (a decision of the task's *Decisions in play*)

## Minor findings

1. Within the task. `elements/common/foundation_text.py:20` (`QUOTED`) — the time of `excess` grows
   with the square of the number of `“` or `„` openers that no `”` closes: each opener scans to the
   end of the paragraph. The change made the rest of the count linear and put it behind the trust
   boundary of `readiness_check.py`; measured at the head with
   `.runs/review-whole/probe_quotes.py` (removed), a paragraph of "Word “. " repeated n times:
   5000 → 0.17 s, 10000 → 0.64 s, 20000 → 2.52 s, 40000 → 10.28 s (about 320 KB). No crash and no
   wrong count; a multi-megabyte definition would take minutes. No real definition comes near it,
   hence Minor. The author named it as left; that does not change the grade. A fix: find the quoted
   passages with a scan that stops an opener at the next opener or at the end (or a pattern
   `[“„][^”“„]*”`, checked for the same counts on the foundation of the-way).
2. Within the task. `project-level/readiness_check.py:378` — the binding sentences end at the first
   meaning line (`>`), a stop `foundation_check.py` does not make. A projected decision whose
   meaning sentence stands above its binding sentences, against the template's "Below each entry",
   is read as having none and is not measured (probe in `.runs/review-whole/probe_headings.py`,
   case "meaning first then binding": h=0). Leaving `>` lines out of the body instead of stopping at
   the first one keeps the case the author meant (a meaning sentence not counted) and measures the
   entry wherever its meaning line stands.
3. Within the task. `project-level/readiness_check.py:366-375` — `split` keeps a fenced block from
   opening a section, but `projected_decisions` does not track fences, so a fenced example under
   "Projected foundation changes" holding `### Decisions` and a decision heading is measured as a
   decision (probe case "fenced heading inside decisions": h=1). This follows `foundation_check.py`,
   which tracks no fence either; a definition with such an example is unlikely.
4. Within the task. Prose left unwrapped past the width of 100 of the neighbouring lines:
   `project-level/readiness_check.py:38` (the docstring line "decision the log holds shorter.
   --fingerprint prints …", 110 characters), `elements/common/foundation_check.py:132` (102),
   `project-level/plan/skill/read.md:5` (about 130). The formatter does not wrap docstrings or
   Markdown, so no check catches it.
5. Within the task (item 4, "każde inne takie miejsce"). `project-level/lead/skill/SKILL.md:46` and
   `project-level/skill/existing_definition.md:10` run the check on an approved definition and say
   "A draft, finding, unreadable source or failed command is an obstacle", without saying that a
   line beginning `listed:` is none, as `project-level/plan/skill/read.md:3-4` and
   `project-level/task/skill/read_sources.md:15-18` now say. An agent leading MVP2 meets three such
   lines in the report, each naming a measure "(at most 3)"; the exit code 0 and "readiness: nothing
   found" make it unlikely it stops, hence Minor. One clause in each, as in `read.md`.
6. Within the task. `project-level/test_readiness_check.py`, `Command.test_a_decision_over_a_limit_in_an_approved_definition_is_printed_with_exit_zero`
   asserts "4 sentences (at most 3)" in the output and exit 0, not that the line begins `listed:`;
   `main` printing the h finding as `fail: h …` with exit 0 would pass it. The unit test
   `test_in_an_approved_definition_the_finding_is_only_listed` holds the prefix for `listed_lines`,
   not for what `main` prints. Asserting a line that begins `listed: h — line ` closes it.
