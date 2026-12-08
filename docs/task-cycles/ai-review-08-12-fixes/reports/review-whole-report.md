PASS f4eb26b12b99459ec816b48f312462581b0fc3c6

# Review of the whole change: ai-review-08-12-fixes

Range `06d828db98251f6433149fa2faf33df354b0a15a..f4eb26b1`, one commit, `f4eb26b1` "Search prose
phrases across line breaks and name plan rows of Foundation entries one way". `git rev-parse HEAD`
in the worktree is `f4eb26b12b99459ec816b48f312462581b0fc3c6`, the head given. One-author change
with no plan, so no slices; each finding below comes from that one commit.

Counts: blocking 0, Minor 3 (all within the task), out of scope 0.

## Findings

### Critical

none

### Important

none

### Minor

1. `task-cycle/change/SKILL.md:42-45`, `task-cycle/plan/SKILL.md:185-190`,
   `elements/glossary/skill/decide_entry.md:10-13` — within the task. The command
   `git ls-files -z -- ':!.the-way' | xargs -0 rg -U` searches the whole repository only when it is
   run from the repository's root: `git ls-files` run in a subdirectory lists only that subdirectory,
   and `rg` then reports nothing found elsewhere, exit 0. None of the three sentences says to run it
   from the root, though the task's *Context* states it ("Szukanie z punktów 1–3 *To do* biegnie od
   korzenia repozytorium: uruchomione w podkatalogu `git ls-files` wypisuje tylko ten podkatalog.").
   That is the same false "no other places" that the task removes, by a different path. It is Minor
   because the cycle's handoffs tell each agent to work from the worktree's root. Evidence: probe 1
   in `reports/review-whole-probe.sh`. From `docs/` of a product, the command found only
   `docs/d.md` and missed `note.md` at the root, which holds the wrapped phrase. A fix: add "from the
   repository's root" to each of the three sentences.

2. Same three places — within the task. A search that finds nothing ends with exit code 123, not 1,
   because `xargs` maps the exit 1 of `rg` to 123. When the file list is longer than one command line
   can hold, `xargs` runs `rg` in several batches. Then a phrase that is present also ends with 123,
   whenever any one batch has no match. A plan's *Check* that "proves a sentence of prose ... present"
   by its exit code would then report a failure while it prints the match. In this Git Bash, one
   command line holds 19058 bytes, which the-way's 354 tracked files fit (13164 bytes) and a larger
   product's list may not. The printed matches stay complete, so the WAY-420 search, which reads the
   output, is not affected. Evidence: probe 2 in `reports/review-whole-probe.sh`. With no match, the
   exit was 123. With a match and `-n 50` to force batches, the two files printed and the exit was 123.
   A fix: tell the reader that the printed matches decide and the exit code does not, or give a form
   without `xargs`.

3. Same three places — within the task. The prescribed pipe needs a POSIX shell with `xargs`. In
   Windows PowerShell 5.1 on the author's machine, `Get-Command xargs` finds nothing, while `rg` is
   on the PATH (`WinGet\Links\rg.exe`). The task's *Context* says the pipe "działa także poza Bashem
   Claude Code"; that holds for `rg` but not for `xargs` in PowerShell. An agent in a PowerShell
   session (Codex on Windows, or the PowerShell tool) gets a loud error rather than a silent miss, so
   the effect is a wasted turn. Before this change the base sentence named no pipe ("`rg -U` ...
   over the files `git ls-files` lists"). Evidence: probe 3 in `reports/review-whole-probe.sh`.

## Coverage of the task

- *To do* 1: met at `task-cycle/change/SKILL.md:42-45`. The sentence stands right after the WAY-420
  sentence and keeps the draft's sense: any whitespace including line breaks, `rg -U` with `\s+`,
  over the files git lists, not `git grep`, with its reason. The pinned `.the-way` is left out by the
  pathspec.
- *To do* 2: met at `elements/glossary/skill/decide_entry.md:10-13`. `git grep -i -w` is gone, and the
  `rg -U -i -w` route with `\s+` and the same exclusion is the only one left.
- *To do* 3: met at `task-cycle/plan/SKILL.md:185-190`, with the same command.
- *To do* 4: met at `task-cycle/plan/SKILL.md:158-165`:
  - the form `Foundation entries, row <n>`, with the table's name before the number;
  - every field of the section, *Goal*, *Read* and *Depends on* named (question 3 a);
  - `Foundation entries, rows <n> and <m>` or a range (question 5 a);
  - no bare `row` or `rows`;
  - the quotation takes the entry's sentence.

  I checked the forms against `task-cycle/handoff_rows_check.py:20-34`. The script reads "rows 9 and
  40" and ranges written with no space after the table's name, and its test covers "Foundation
  entries, rows 9 and 40" (`task-cycle/test_handoff_rows_check.py:498`).
- Acceptance criterion: met. In probe 1, a product with `.the-way` as a submodule (mode 160000), run
  from the root, the command matched the wrapped phrase in the product's `note.md` and nothing in
  `.the-way`. The control without the pathspec also matched `.the-way\planted.md`.
- *Settlements to record* row 1: met. The rule stands at the WAY-420 search, `elements/common/way_of_working.md`
  is untouched (checked in the diff), and the same command stands in the glossary rule and at the
  plan's *Checks*.
- *Settlements to record* row 2: met. `task-cycle/handoff_rows_check.py` and its tests are unchanged
  (no file under `task-cycle/` besides the two skills is in the diff), and its tests pass.
- *Out of scope*: respected. There is no change to the script, and no *Verification* rule (AIR-819).
- Against the foundation: WAY-420 ("In a product the search leaves out the pinned the-way") agrees
  with the pathspec. WAY-148 ("a number names a row of a table of the plan only where its word `row`
  or `rows` stands right after the table's name") agrees with the plan's new form. WAY-99 and WAY-97
  ("the English text of the files git tracks") agree with the glossary rule, since in a product
  `.the-way` is a gitlink whose files the product does not track. WAY-12 agrees with the quotation
  that takes the entry's sentence. The change writes and changes no foundation entry, and changes no
  invariant test.
- A reserved choice: none. `rg` and `xargs` are tools that agents run, not a language, framework,
  library, store of data, way of logging in or place to run. Read against
  `project-level/technology/reserved_choices.md`.
- The author's own-work check names the acceptance criterion, which is where the change is weakest.
  Its probe would catch an unmet criterion, and my own probe 1 repeats its result. The weakness it did
  not look at is the run from a subdirectory (Minor 1).
- The author's walk says no user-visible behaviour of a running product changes, only instruction
  text. That agrees with the diff.
- Other places (WAY-420): I searched again across line breaks for `git\s+grep`, `rg\s+-U`,
  `one\s+line\s+at\s+a\s+time`, `any\s+whitespace`, `line\s+breaks`, `WAY-420`,
  `other\s+places\s+that\s+state`, `named\s+by\s+its\s+row` and the row forms followed by
  `Foundation\s+entries`. No other tracked file states the old `git grep` rule or another form of
  naming a row of *Foundation entries*. The hits in `task-cycle/test_handoff_rows_check.py` already
  use the new form. `task-cycle/change/fix.md:14-16` and `task-cycle/skill/return_step.md:10-15`
  point to section 1 of `task-cycle/change/SKILL.md`, so they get the new sentence. The agent of a
  plan's *Foundation entries* also reads it, because `task-cycle/change/SKILL.md:53` names it.
- The structure of the code: there is no code in the range. `change_file_sizes.py` reports
  decide_entry.md 17→18, change/SKILL.md 244→248 and plan/SKILL.md 264→271, all Markdown. The
  invariant `function-and-file-size` covers scripts, so its test does not apply.

## Declined to judge

- In `task-cycle/plan/SKILL.md:163-164`, "the word `row` or `rows` never without that table's name
  right before it" could be read as covering every bare `row` in a slice's section, including a row of
  *Settlements to record*. I set this aside: the wording follows the task's *To do* 4 word for word in
  sense, and under the script either reading gives the right result. "Settlements to record, row 2"
  still counts as that row, since it is not a table of the plan.
- The bare `<n>` and `<m>` in prose at `task-cycle/plan/SKILL.md:159,162` may be dropped as tags when
  GitHub renders the file. I set this aside: agents read the raw text, and the-way already writes bare
  `<n>` in prose elsewhere (`product-guidelines/audit_end.md:149`, `project-level/plan/template.md:181`).

## Checks run

- `git rev-parse HEAD` — f4eb26b1…, matches the given head.
- `git log` / `git diff 06d828db..f4eb26b1` — one commit, three files.
- `python -B instruction-files/check_instructions.py` (in the reviewed worktree, as
  `installation/README.md:82` gives) — exit 0, "0 error, 0 warn, 5 info".
- `python -B task-cycle/change_file_sizes.py 06d828db98251f6433149fa2faf33df354b0a15a f4eb26b1` —
  exit 0.
- `python -B task-cycle/test_handoff_rows_check.py` — exit 0, OK.
- `python -B agent-instructions/test_skill_entry_points.py` — exit 0, OK.
- `python -B elements/common/test_elements_pending_marker.py` — exit 0, OK.
- `python -B task-cycle/test_private_paths_check.py` — exit 0, OK.
- Probe 1, the product with a pinned `.the-way` (`reports/review-whole-probe.sh`): exit 0. It matched
  in the product only; the control matched `.the-way` too; the run from a subdirectory missed the
  root.
- Probe 2, the exit codes of the pipe in the-way: 123 with no match, 0 in one batch, 123 in batches
  with a match.
- Probe 3, PowerShell `Get-Command xargs` / `rg`: xargs not found, rg found.
- The searches across line breaks listed under "Other places" — exit 0 each.
- Positive control for the search: `rg -U 'any\s+whitespace\s+between\s+them'` found
  `task-cycle/plan/SKILL.md:186-187`. `git grep 'any whitespace between them'` found nothing (exit 1),
  which confirms the defect the change addresses.
- Not run: `gate/run_tests.py` (the handoff forbids it without a directory; the cycle runs the full
  suite). Not run: the size invariant's test on base and head (there is no code in the range).
- No command ran longer than 15 minutes.

## Reach beyond the dispatch

- `task-cycle/handoff_rows_check.py:1-80` (its docstring and constants), to check that the plan's new
  forms are read as rows of the plan's table.
- `task-cycle/skill/return_step.md:8-18`, `task-cycle/skill/foundation_step.md:1-40`,
  `task-cycle/skill/planning.md:60-80` and `task-cycle/review/fix.md:20-32`, to check who reaches the
  new sentence and whether another place states the search.
- `task-cycle/change/SKILL.md:1-70`, for the context of the new sentence.
- `project-level/technology/reserved_choices.md` whole, as section 2 of the method gives.

## Working copies

- `.runs/review-whole/` held the decision index
  (`index.md`, `sections.md`) and the probe repositories (`probe/lib`, `probe/product`). All were
  removed, and so was the directory itself. The probe commands and their results are kept at
  `.runs/task-cycles/ai-review-08-12-fixes/reports/review-whole-probe.sh`.
  No worktree was made.

## My selection of the foundation and guidelines

- Parts touched: `glossary` (`elements/glossary/skill/decide_entry.md`) and `task-cycle`.
- Index: `elements/common/decision_index.py` with `--section` "The work of a cycle's agents",
  "The course of a task cycle" and "Glossary", `--part task-cycle --part glossary`, and
  `--decision 420 148 12 99`. It listed 28 decisions in full and 115 by heading. I ran through the
  headings, and none outside the full list pointed to a bearing on the change.
- Invariants read: those whose *Part* is `every`, `glossary` or `task-cycle` that a change of
  Markdown in these files could reach: `outbound-link-reach`, `tracked-file-private-paths`,
  `skill-rule-source`, `elements-pending-marker`, `skill-entry-points`, `test-method-citation`,
  `map-reference-target`, `own-foundation-check-report`, `repository-file-location` and
  `derived-file-content`.
- Part map: the whole file (it is short).
- Glossary: the headings checked. No term the change uses ("slice", "foundation step") needed its
  entry read for this judgment.
- Guidelines: none apply. `guidelines/coding.md` and `guidelines/testing.md` apply "before any
  change of the code of the-way: a script, a module ..., or a test", and the change holds no code
  and no test. I read their headers to establish this.

## Unread material

- Decisions read whole: 4 of the index (WAY-420, WAY-148, WAY-12, WAY-99). No decision that bears on
  the change stayed unread. Guideline files: none selected, so none unread.

## Searches not found or unclear

- The task's *Context* (task.md, the AIR-818 note on `rg` in `PATH`) says that
  `git ls-files -z | xargs -0 rg …` works outside Claude Code's Bash too. In Windows PowerShell 5.1
  on the same machine, `xargs` is not found (Minor 3).
