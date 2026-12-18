FAIL 75ecc5c8ff0ba81e9a7f918a31bf3e376033c719

# Review of the whole change — readiness-check-length-limits

Range: `389d57f1..75ecc5c8` (commits `6b9b100c`, `75ecc5c8`; one author, no plan, no spec, no
slices). `git rev-parse HEAD` in the reviewed worktree is `75ecc5c8ff0ba81e9a7f918a31bf3e376033c719`,
the head given.

Counts: blocking 3 (Important 3, Critical 0); Minor 7 (one of them outside the task's scope);
outside the task's scope 1.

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
7. Outside the task's scope. `guidelines/coding-shared-module.md:10-14` — `elements/common/foundation_text.py`
   is now imported by a script of another part (`project-level/readiness_check.py`) and stands in no
   row of "Files of this kind", nor does any other module of `elements/common/` imported across
   parts (`command_line.py`); the gap is older than this change.

## Declined to judge

- Whether `project-level/plan_check.py` should count the limits — settled by the answer to question
  3; the change leaves it untouched, as it should.
- The approved loop2 definitions MVP and MVP2 holding decisions over the limits — the task's "Out of
  scope"; the change only prints them, as answer 1 gives.
- The values of the limits and the rules of the decisions template — the task's "Out of scope"; the
  change moves the constants with their values unchanged (3, 300, 600) and adds to the template only
  the reader of the binding sentences.

## The task, item by item

- Item 1 — met, apart from I3: condition h with the heading, the paragraph and each measure with its
  value and limit, in the words of `foundation_check.py`; a finding with exit 1 under
  `--before-approval`, a `listed:` line with the exit code unchanged without it. On the real loop2
  definitions the head gives exactly the task's measured values: MVP2 D-280 "4 sentences", D-96
  "384 words", D-246 "309 words"; MVP "What pays, and what takes from the chest?" "6 sentences";
  project 4 (and projects 2 and 3) none; every approved definition exits 0 (`.runs/review-whole/loop2-defs.txt`, removed).
- Item 2 — not met in full: I1.
- Item 3 — met: `project-level/skill/readiness_approval.md:16-20` sends h to the decisions skill in
  projected mode by the third paragraph of WAY-05.
- Item 4 — met for the four places named and the docstring; Minor 5 for two more places.
- Item 5 — met: `project-level/task/skill/read_sources.md:15-18`.
- Settlement row 1 → WAY-118 — the sentence is written and says what the code does; its ways not
  chosen are missing (I2).
- Answers 1–3 — 1 met (before approval stops, after approval prints only; `plan_state.py` keeps
  taking `check()` without h); 2 met (only decisions are measured); 3 met (`plan_check.py`
  untouched).
- Out of scope — kept.
- `foundation_check.py` reports exactly as before — yes: on the tree of the head, and on that tree
  with WAY-118 and WAY-18 edited over every limit (quoted full stops included), the base's and the
  head's `foundation_check.py` and `foundation_text.py` give byte-identical output ("0 errors"; and
  three identical errors with exit 1); 30000 random paragraphs of words, full stops and straight and
  curly quotes give 0 differences between the old and the new `begins_sentence` at every position
  and between the old and the new `excess`.
- One shared code without a copy — the reading, `excess` and the constants yes; the whole-entry
  count and the messages no (I1).
- Approved definitions stay green for `plan_state.py` — yes: `check()` gives h only with
  `before_approval=True`; the five loop2 definitions exit 0 in approved mode.
- The quadratic `QUOTED` regex — Minor 1.

Foundation entries the change writes: WAY-118 (new paragraph, *Verification* `tests:`) says what
the code does (I2 concerns its *Rejected* and *Rationale*); the invariant `project-readiness-check`
(changed sentence; no invariant test changed beyond the new tests citing it) says what the code
does. Neither of the two parts of the new WAY-118 paragraph lacks a test (WAY-419).

The author's own-work check names the right weakest requirement — crafted input at the trust
boundary — but its check of odd headings asserts the quiet pass that I3 reports, so it could not
catch it. The author's judgment that the change alters no running product's behaviour beyond the
output of a command-line check agrees with the change.

Structure: no function or file over a threshold of WAY-385 at the head or at the base
(`test_size_invariant` passes on both); `readiness_check.py` 457 → 529 lines,
`foundation_check.py` 1193 → 1179, `foundation_text.py` 112 → 144. The repeated code of I1 is the
one finding of structure.

## Checks run

- `git diff 389d57f1 75ecc5c8`, `git log --oneline 389d57f1..75ecc5c8`, `git rev-parse HEAD` — read.
- `python -B instruction-files/check_instructions.py` in the reviewed worktree — exit 0,
  "0 error, 0 warn, 5 info".
- `python -B task-cycle/change_file_sizes.py 389d57f1 75ecc5c8` — exit 0 (numbers above).
- `python -B -m unittest test_size_invariant` in `agent-instructions/` of worktrees of the base and
  the head — exit 0 on both.
- `python -B -m unittest test_linter_invariant test_script_invariants` in `agent-instructions/` of
  the head worktree — exit 0, 18 tests, none skipped.
- `python -B gate/run_tests.py project-level` (reviewed worktree, 15:55:19–15:58:21) — exit 0, 324
  tests, OK.
- `python -B gate/run_tests.py elements/common` (reviewed worktree, 15:58:21–16:02:05) — exit 0,
  320 tests, OK (`test_foundation_check.py` unchanged by the range).
- `python -B gate/run_tests.py elements/part-map` (head worktree, 15:59:09–15:59:41) — exit 0, 40
  tests, OK.
- `python -B elements/common/foundation_check.py` in the head worktree with the head's code and with
  the base's `foundation_check.py` and `foundation_text.py` — exit 0 both, identical output; again
  with WAY-118 and WAY-18 edited over the limits — exit 1 both, identical output (`cmp`).
- Equivalence probe of `begins_sentence` and `excess`, old against new, 30000 random paragraphs —
  0 mismatches.
- Probe of crafted headings and layouts in `readiness_check.check` — output under I3 and Minor 2–3;
  CRLF line endings and trailing spaces on the heading are read correctly.
- Time probe of `excess` on unclosed curly quotes — Minor 1.
- `python -B project-level/readiness_check.py <definition>` with and without `--before-approval` on
  the five loop2 project definitions — results under item 1.
- No full gate run, as the handoff gives. No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- The five loop2 project definitions in the author's private notes (`definicja_mvp_loop2.md`,
  `definicja_mvp2_loop2.md`, `definicja_projektu_2_loop2.md`, `definicja_projektu_3_loop2.md`,
  `definicja_projektu_4_loop2.md`), read only by the scripts above, to compare the head's counts with
  the values the task's *Context* gives and to see whether the fix of I3 would touch them.
- `elements/decisions/skill/SKILL.md` and `elements/decisions/skill/projected.md`, whole, to judge
  item 3's routing; `project-level/skill/technology.md:6-9`, `project-level/technology/close.md:5-12`,
  `project-level/lead/skill/SKILL.md:43-50`, `project-level/skill/existing_definition.md:8-15`,
  `project-level/skill/SKILL.md:69-75`, `project-level/task/template.md` (search for *Questions
  carried to cycle*), for the repeated search of the places that state what the check does.
- `installation/README.md` (search) for the command of the check of instruction files.
- `elements/common/foundation_check.py:845-872` and `project-level/plan_check.py`,
  `project-level/plan_state.py` (search for their use of `readiness_check`), for I1 and for the
  approved-mode answer.

## Working copies

All in `.runs/review-whole/` of the reviewed worktree: the index of decisions (`index.md`,
`sections.md`), the worktrees `.runs/review-whole/head` (head `75ecc5c8`) and
`.runs/review-whole/base` (base `389d57f1`), the probes (`probe_quotes.py`, `probe_headings.py`,
`probe_equiv.py`, `probe_loop2_headings.py`, `edit_log.py`) and their outputs. The two worktrees were
removed with `git worktree remove --force` and the directory deleted before returning; the reviewed
worktree, its index and its branch were not changed.

## Unread material

Decisions of the index read whole: 2 (WAY-05, WAY-118). Read in part: WAY-134 (binding sentences,
fields, *Rationale*, most of *Rejected*, not its last lines), WAY-344 (binding sentences, fields,
*Rationale*, the start of *Rejected*), WAY-12 (binding sentences, fields, the start of *Rationale*),
WAY-385 (binding sentences, fields, the start of *Rationale*). The other 15 decisions listed in full
were read in the index; of the 127 listed by heading, none other was opened — the run through their
questions found no other bearing on the change. Guideline files: all read whole
(`guidelines/coding.md`, `coding-check.md`, `coding-shared-module.md`, `testing.md`); the files of
the kinds `command-runner`, `generator`, `measuring-report`, `repository-changer` were not read,
their *When to read* not matching the change. The part map's entries of the four touched parts and
`foundations/invariants.md` were read whole. No glossary entry was read: the change uses no term
whose meaning bears on a finding.

## Searches not found or unclear

- Whether WAY-134's rule on rejected options reaches a row written as a new sentence of an existing
  decision, not as a new decision: its words are "a decision written from a row"; I read a sentence
  written from a row into a decision as such (I2), since the row's own column names the loss of the
  ways not chosen as what the row prevents.
- Whether a decision heading under `### Decisions` is a "field" in WAY-344's sense: the decision's
  examples speak of section headings, row labels, columns and keys; I read the decision heading and
  the subsection heading as section headings the script looks for data by (I3).
