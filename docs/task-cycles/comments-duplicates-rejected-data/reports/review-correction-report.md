PASS 3c6da58399ab4618b2de52cf3250ee73a9694588

# Review of correction 1 — comments-duplicates-rejected-data

Range `a29d8507..3c6da583` (commits `b54aa5eb`, `3c6da583`). `git rev-parse HEAD` in the reviewed
worktree gives `3c6da58399ab4618b2de52cf3250ee73a9694588`, the head of the dispatch; the worktree is
clean. Method: `task-cycle/review/SKILL.md` with `task-cycle/review/fix.md` for a correction, the
remarks in place of a findings file.

Counts: 0 blocking, 2 Minor (in the correction's diff, within the remarks' scope), 0 out of scope.

## The remarks

| Remark | Made? | Evidence |
|---|---|---|
| Fix or let through, 1 — an exemplar a task designates is brought to the comment rule in that task, also on the route of one kind (`kinds.md`) | made | `product-guidelines/coding/kinds.md:24-25`: "Where the product's coding guidelines hold the rule `### Comments` or the task settles it, *To do* gains bringing each exemplar the task designates to it, on the route of one kind too (WAY-423)." It stands under **Kinds**, the step that leads the designation of an exemplar, and covers both a product that already adopted the rule and a task that settles it. It also closes N-1 of my review of the fix. |
| Fix or let through, 2 — merge `cell` of `cycle_measures.py` and `gate_times.py` into one place, both exemplars calling it | made | `task-cycle/markdown_cell.py` holds `cell` with its body unchanged byte for byte; both scripts drop their copy and `unicodedata`, and import it (`from markdown_cell import cell`). Both descriptions say "Standard library only, with `markdown_cell.py` beside it". |
| Minor findings, 2 — let through | not made, as the remarks give | — |

## The correction's diff

**Trust boundaries (start answer yes; code changed).** The text both scripts write into a table from
untrusted input goes through the same function as before. Checked:

- a mutation run in a worktree of the head (`cell` made to return its input): `test_gate_times` and
  `test_cycle_measures` fail in one test each —
  `RowsTest.test_directory_cell_is_one_line_with_each_bar_replaced` and
  `EdgeReadingTest.test_a_bar_and_a_control_character_in_an_agent_name_do_not_break_the_table` — so
  the moved function is still held by tests through both scripts;
- a crafted-output probe: `gate_times.py`, run by its absolute path from a directory outside the
  repository (as a product runs `.the-way/task-cycle/gate_times.py`), on a command printing
  `== a|b<BEL>c<ESC>[31m<U+2028>d<NUL>e`, exits 0 and writes the cell `a/b c [31m d e`: bar replaced,
  every control and separator character made a space, one line; the import resolves from any
  current directory, since the interpreter puts the script's own directory first on its path;
  `cycle_measures.py --help` starts the same way;
- under `python -I` the import fails (`ModuleNotFoundError`), as the author reports; no instruction
  of the-way runs these scripts so (searched), and `cycle_stages.py` already imports
  `stage_transcripts.py` the same way.

**Part map.** `task-cycle/markdown_cell.py` is added to the *Trust boundary* of `task-cycle`
(`foundations/part_map.md:118`). The module takes in text the product does not control, so WAY-48
fits it, and a later change of it now gets a review aimed at crafted input, as the function did
while it stood in the two boundary files. It has no refusal invariant of its own, as
`stage_transcripts.py` beside it has none; the tests above hold its behaviour.

**Changed tests (judged as a change of an existing test).** `test_cycle_measures.py:1904-1917` and
`test_gate_times.py:1042-1052` are renamed and now allow, beside the standard library, exactly the
module `markdown_cell`; the check that `gate_times.py` starts no other program is unchanged. The
cause is on the side of the requirement — the human's remark asks both scripts to call one function,
which no code can do without one repository module — and each comment points to it ("The one
function it shares with ... stands in `markdown_cell` (WAY-420)"). The loosening is the narrowest
that meets the remark: any other module still fails. Not a masked defect.

**Audit series.** WAY-339 starts a series of the mechanism measures or of the gate times at a change
of `cycle_measures.py` or `gate_times.py`; `process-audit/version_analysis.py` lists those paths and
not `markdown_cell.py`. A change of `markdown_cell.py` alone changes the text of a cell and no figure,
so by WAY-339's rationale ("what changes their meaning is a change of the script that measures them")
it rightly starts no series; unlike `stage_transcripts.py`, which computes the cost and is named in
WAY-339. No finding.

### Minor

**C-1. `task-cycle/markdown_cell.py:4` — within the remarks' scope.** The description says "Imported
by `gate_times.py` and `cycle_measures.py`, never run." The list of callers is a state of the code that
goes stale with the next script that imports the module — which the remark expects, a new script of
the kind calling it — and it says what, not why, against the rule `### Comments` this change writes.
"Imported by scripts of the task cycle; it runs nothing" would keep the contract without the list.

**C-2. `task-cycle/test_gate_times.py:1042-1052` — within the remarks' scope.** The test still says the
script "starts no other program", but it reads only the AST of `gate_times.py`; code that now runs
inside the script from `markdown_cell.py` is not read, and the invariant
`shared-module-import-runs-nothing` is tested only on `relation-model/fingerprint.py`. Today the module
starts nothing (read whole); a later change to it that did would pass this test. Reading
`markdown_cell.py` in the same walk would keep the promise of the test's name.

## Declined to judge

- The other repeats the author named (`cycle_stages.py`'s different `cell`, `display` in five files,
  the two `Parser` classes) — not added by this change, and the remarks name only `cell` of the two
  exemplars.
- No row for `markdown_cell.py` in the table of `guidelines/coding-shared-module.md` — the table today
  lists only the exemplar while other shared modules exist (`stage_transcripts.py`,
  `remarks_check.py` as imported by `process-audit/version_analysis.py`), so this is the state of the
  guidelines, not a choice of the correction.

## Checks run

| Command or method | Exit / result |
|---|---|
| `git rev-parse HEAD`, `git log` / `git diff a29d8507..3c6da583` (whole diff read) | 0 |
| mutation probe in a worktree of `3c6da583` under `.runs/review-correction/head`: `markdown_cell.cell` made to return its input, then `python -B -m unittest test_gate_times test_cycle_measures` from `task-cycle/` | 1; 143 tests, 2 failures (the two tests named above) |
| crafted-output probe from `.runs/review-correction/probe`: `python -B <worktree>/task-cycle/gate_times.py --output gt.md --registry ./reg -- python -c "<writes '== a\|b\x07c\x1b[31m\u2028d\x00e' and a Ran line as UTF-8>"` | 0; cell `a/b c [31m d e` |
| `python -B <worktree>/task-cycle/cycle_measures.py --help` from outside the repository | 0 |
| `python -B -I <worktree>/task-cycle/gate_times.py --help` | 1; `ModuleNotFoundError: No module named 'markdown_cell'` |
| search of the-way's files for a run of these scripts with `-I` or `-P` | no hit |
| `python -B instruction-files/check_instructions.py` | 0; 0 error, 0 warn |
| `python -B elements/common/foundation_check.py` | 0; 0 errors |
| `git diff --check a29d8507..3c6da583` | 0 |
| `python -B gate/run_tests.py agent-instructions` | 0; 53 tests (script-imports, linter, formatter, size invariants among them) |
| `python -B gate/run_tests.py elements/part-map` | 0; 40 tests |
| `python -B gate/run_tests.py product-guidelines` | 0; 14 tests |
| `python -B gate/run_tests.py task-cycle` | 0; 642 tests, 2 skipped |

The four test runs ran one after another from 22:32:35 to 22:35:37; no command ran longer than 15
minutes. Not run: `process-audit` — no file of it changed, and it does not import or run the two
scripts (its tests use the paths with placeholder contents); the whole gate, as the handoff gives.

## Reaches beyond the dispatch

- WAY-339, whole, and `process-audit/version_analysis.py:75-120` — whether the module should start a
  series of the audit.
- The invariants `audit-series-script-paths`, `cycle-stages-refuses-crafted-names`,
  `cycle-measures-refuses-nested-line` (sentences) — the precedent of `stage_transcripts.py`.
- `product-guidelines/coding/kinds.md` whole, `product-guidelines/coding/template.md:271-277` — remark 1
  and the table of a kind's files.

## Working copies

`.runs/review-correction/` in the reviewed worktree held a detached worktree of `3c6da583`
(`.runs/review-correction/head`, removed with `git worktree remove --force` and `git worktree prune`),
the probe directory (`.runs/review-correction/probe`, removed) and the test logs; the directory was
removed by its full path before returning. The probes' commands stand above; nothing else is kept in
`reports/`.

## Unread material

none

## Searches not found or unclear

none
