PASS fd0fc7cc10f0e930011c496489f3c3595c34506c

# Review of fix 1 — readiness-check-length-limits

Range: `75ecc5c8..fd0fc7cc` (one commit, `fd0fc7cc`). `git rev-parse HEAD` in the reviewed worktree
is `fd0fc7cc10f0e930011c496489f3c3595c34506c`, the head given. Bounded by
`reports/fix-1-findings.md` (I1–I3, Minor 1–6), as `task-cycle/review/fix.md` gives.

Counts: blocking 0; Minor 3 (Minor 1 of the findings file remains in part, and two new Minor
findings in the fix); outside the task's scope 0.

## The findings file, one by one

- **I1 — fixed.** `measures(paragraphs)` in `elements/common/foundation_text.py:139-153` holds the
  paragraph count, the count of all the words against `ENTRY_LIMIT` and both messages;
  `foundation_check.py:854` and `readiness_check.py:412` call it and import neither `ENTRY_LIMIT`
  nor `excess`. A search of the `.py` files for `words in all`, `ENTRY_LIMIT` and `excess(` finds the
  code once, in `foundation_text.py`, with the other hits in docstrings and tests. New tests
  `elements/common/test_foundation_text.py`, class `Measures`.
- **I2 — fixed.** WAY-118's *Rejected* (`foundations/decisions.md:3959-3963`) now holds way a,
  "stopping a definition already approved … no cost to the product known", as WAY-134 gives for a
  way whose only cost is of the process. It also holds way b, tied to the existing rejection of the
  checklist that only warns. *Rationale* (`:3951-3953`) gains the reason for the printed line after
  approval. The binding sentences are unchanged.
- **I3 — fixed** for what the finding named. Under `--before-approval` a heading under
  `### Decisions` with a hyphen, an en dash, a no-break space, `(New)` or `D-40 (changed)` is now an
  h finding that names the heading and the form expected. So is a `###` subsection that is none of
  the template's five, `### Decision` or `### decisions` among them. In an approved definition each
  is a `listed:` line (probe below; tests
  `test_a_heading_under_decisions_that_is_no_decision_heading_is_a_finding_that_names_it` and
  `test_a_subsection_that_is_none_of_the_templates_is_a_finding_that_names_it`, which cite WAY-344).
  The two tests that held the quiet pass are replaced. With `readiness_check.py` of `75ecc5c8` put
  back, `test_readiness_check` fails 13 times, so the new tests do fail on the old code. A narrower
  residue of the same kind is new Minor 2 below.
- **Minor 1 — remains in part.** `quoted_spans` (`elements/common/foundation_text.py:93-105`)
  switches to the straight-quote pattern only once the search position has passed the last `”`. It
  is linear when every unclosed opener stands after the last `”`. It stays quadratic when a `”`
  stands before the unclosed openers and no opener comes before that `”`. The call
  `QUOTED.search(paragraph, 0)` then finds no match and tries every opener to the end. Measured at
  the head (`.runs/review-whole-2/probe_spans.py`, removed):
  - "” " followed by 200000 times "Word „. " took 262.5 s;
  - the case the fix covers, 200000 openers with no `”`, took 0.15 s.

  So the docstring's claim that an unclosed opener "is not scanned to the end of the paragraph again
  for each of its fellows" is false for that input. The new test
  `test_many_curly_openers_that_no_mark_closes_are_measured_quickly` holds only the no-closer case.
  The result is still correct: 60000 random paragraphs gave 0 differences from
  `QUOTED.finditer`. No real definition comes near this input, so it is still Minor and blocks
  nothing. To make it linear in every case, search with the curly alternative only up to the next
  `”` after each opener; for example, scan once for the position of the next `”` from each index
  and match the straight passages with `STRAIGHT`.
- **Minor 2 — fixed.** A meaning line (`>`) is now left out of the body instead of ending it. A
  decision whose meaning line stands above its binding sentences is measured (probe case "meaning
  first": h=1; test `test_a_meaning_sentence_above_the_binding_sentences_leaves_them_measured`).
- **Minor 3 — fixed.** `read_decisions` tracks fences as `split` does, so a fenced example is not
  read (probe case "fenced example": h=0; test `test_a_fenced_example_holds_no_heading`). This now
  departs from `foundation_check.py`, which tracks none. The author's report names that, and it
  changes no count of a real entry.
- **Minor 4 — fixed.** The lines named are wrapped. The only added lines over 100 characters in the
  fix are the two `# decision: WAY-344 "…"` comments, which by convention quote a whole start of a
  sentence.
- **Minor 5 — fixed.** `project-level/lead/skill/SKILL.md:49` and
  `project-level/skill/existing_definition.md:10-11` say that a line beginning `listed:` is no
  finding.
- **Minor 6 — fixed.** `Command.test_a_decision_over_a_limit_in_an_approved_definition_is_printed_with_exit_zero`
  asserts a line `^listed: h — line N: …4 sentences (at most 3)` and no `fail:`.

## New findings in the fix

No Critical or Important finding.

`foundation_check.py` reports exactly as before. In a worktree of `fd0fc7cc` I ran the base's
(`389d57f1`) `foundation_check.py` and `foundation_text.py` against the fix's, on the same tree, and
compared the output with `cmp`:
- on the tree as it is: both exit 0 with the same output, "0 errors";
- with WAY-18 edited past every limit, and WAY-118 edited past every limit with a straight quote, a
  closed curly quote and an unclosed curly opener: both exit 1 with the same output (3 errors).

The approved loop2 definitions stay green. All five exit 0 without `--before-approval`, with the
same `listed:` lines as at `75ecc5c8`: MVP2 D-280, D-96 and D-246; MVP "What pays, and what takes
from the chest?". With `--before-approval` they give the same findings as before and no new heading
finding.

### Minor findings

1. Within the task — Minor 1 of the findings file, remaining in part (see above):
   `elements/common/foundation_text.py:93-105`.
2. Within the task, new in the fix. `project-level/readiness_check.py:388-398` (`read_decisions`):
   only a `###` heading and a `####` heading followed by a space are judged. Under `### Decisions`
   three headings still hide a decision without any finding: a level-five heading
   `##### (new) — Q?`, a heading `####(new) — Q?` with no space, and a level-one line `# Title`
   inside an entry, which ends its body. The probe (`.runs/review-whole-2/probe_headings.py`,
   removed) gives h=0 for each with a four-sentence decision. The new test
   `test_a_deeper_heading_is_no_decision_and_no_finding` holds the level-five quiet pass. This is
   Minor, not Important as I3 was: the decision skill writes `####` with a space, and a heading
   level off by one or a missing space is a much rarer slip than the dash or the case I3 named. A fix
   is to judge every line beginning with `#` under `### Decisions` that is no decision heading, as
   the `####` ones are now.
3. Within the task, new in the fix (a place stating what the fix altered, left unchanged). After the
   fix, a `listed:` line can also name a heading the check cannot read, but two places still describe
   only the length case:
   - `project-level/task/skill/read_sources.md:15-18` says a line beginning `listed:` "names a
     projected decision over the limits of WAY-05" and asks for "the line's heading and measure";
   - the status row `awaiting approval` of `project-level/definition_template.md:82` names only "no
     projected decision runs past the limits of its binding sentences".

   No current definition has such a heading (the five loop2 definitions give none), so an agent
   following the text meets the case only in a future definition. One clause in each closes it.

## Declined to judge

- A projected decision placed under `### Invariants` or another subsection under a `####` heading of
  the decision form: whether a `####` heading there is a decision cannot be told from the heading
  alone, and neither the findings file nor the task asks for it.
- The test `decision: WAY-344` lines not being named in WAY-344's *Verification* clause: other tests
  of the-way cite WAY-344 the same way (8 test files), so this is no matter of this fix.

## Checks run

- `git diff 75ecc5c8 fd0fc7cc`, `git log --oneline 75ecc5c8..HEAD`, `git rev-parse HEAD` — read.
- `python -B gate/run_tests.py project-level` (reviewed worktree, 16:10:32–16:13:39) — exit 0, 330
  tests, OK.
- `python -B gate/run_tests.py elements/common` (reviewed worktree, 16:13:39–16:17:23) — exit 0,
  328 tests, OK.
- `python -B gate/run_tests.py elements/part-map` (head worktree, 16:15:47–16:16:23) — exit 0, 40
  tests, OK.
- `python -B -m unittest test_size_invariant test_linter_invariant test_script_invariants` in
  `agent-instructions/` of the head worktree — exit 0, 22 tests, OK.
- `python -B instruction-files/check_instructions.py` (head worktree, same tree as the reviewed
  one) — exit 0, "0 error, 0 warn, 5 info".
- `python -B task-cycle/change_file_sizes.py 75ecc5c8 fd0fc7cc`:
  - `readiness_check.py` 529 → 543 lines;
  - `foundation_text.py` 144 → 172;
  - `foundation_check.py` 1179 → 1169;
  - no threshold of WAY-385 crossed (the size test passes).
- `python -B elements/common/foundation_check.py`, base code against fix code on the same tree,
  plain and with the log edited past the limits — identical output (`cmp`), exit 0 and exit 1
  respectively.
- Equivalence of `quoted_spans` with `QUOTED.finditer` on 60000 random paragraphs of straight and
  curly marks, full stops and words — 0 mismatches.
- Time of `excess` on eight adversarial paragraphs (200000 openers or pairs each): every case under
  0.3 s except the stray `”` before unclosed `„` openers, 262.5 s (Minor 1).
- Probe of 16 crafted headings and layouts through `readiness_check.check(text, True)` and
  `listed_lines`. The output is cited under I3 and new Minor 2. A fence inside a decision's body and
  a second `### Decisions` subsection are read correctly.
- `python -B -m unittest test_readiness_check` with `readiness_check.py` of `75ecc5c8` put back in
  the head worktree — exit 1, `FAILED (failures=13)`; restored afterwards.
- `readiness_check.py` with and without `--before-approval` on the five loop2 definitions — the
  results are given above.
- No check ran longer than 15 minutes. The full gate was not run.

## Reaches beyond the dispatch

- The five loop2 project definitions in the author's private notes, read only by the readiness check
  and to repeat the approved-mode result.
- `foundations/decisions.md` WAY-118 (as changed), for I2.

## Working copies

All under `.runs/review-whole-2/` of the reviewed worktree:
- the worktree `.runs/review-whole-2/head` (`fd0fc7cc`);
- the probes (`probe_spans.py`, `probe_headings.py`, `edit_log.py`) and the outputs of the runs.

I removed the worktree with `git worktree remove --force` and deleted the directory before
returning. The reviewed worktree, its index and its branch were not changed.

## Unread material

Decisions read whole for this review: 1 (WAY-118 as the fix leaves it). The selection and its counts
for the whole change stand in `reports/review-whole-report.md`. This review read what the findings
file and the fix diff reach: the findings file and the author's fix report, whole. No guideline file
was read anew: `guidelines/coding.md`, `coding-check.md`, `coding-shared-module.md` and
`testing.md` were read whole in the review of the whole change, and the fix touches no part outside
them.

## Searches not found or unclear

none
