# Author report: decisions-name-unchecked-parts

## Status

done

## Commits and files

- `ab9938b7` Record in a decision only what no invariant and no test checks
- `7416b83f` Give no mark to an entry that changes only in naming what is unchecked

Lines added and removed against `6f52d5af`:

| File | Added | Removed |
|---|---|---|
| `elements/decisions/template.md` | 35 | 18 |
| `elements/decisions/skill/SKILL.md` | 8 | 7 |
| `foundations/decisions.md` | 84 | 55 |
| `task-cycle/review/SKILL.md` | 14 | 3 |
| `task-cycle/review/whole_change.md` | 5 | 0 |
| `task-cycle/skill/foundation_step.md` | 6 | 1 |
| `task-cycle/skill/request_template.md` | 2 | 1 |
| `task-cycle/skill/return_step.md` | 12 | 3 |

## Foundation entries

- **WAY-12**, `row 1` and `row 2`.
  - EN: A decision names in *Verification* its invariants and, in a few words, the part that no invariant and no test checks, and does not describe its tests; a pair of examples stands only for such a part, and is written where its boundary is unclear or where no invariant and no test holds the decision.
  - PL: Decyzja nazywa w *Verification* swoje niezmienniki i krótko tę część, której nie sprawdza żaden niezmiennik ani test, a testów nie opisuje; para przykładów stoi tylko przy takiej części i powstaje, gdy jej granica jest niejasna albo gdy decyzji nie trzyma żaden niezmiennik ani test.
- **WAY-419**, `the cycle's` (row 3 gives the main sentence; *To do* 2 gives the rewording and moving, the taken invariant and the invariant that replaces a test or a pair).
  - EN: A reviewer grades as Important a written or altered part of a binding sentence with no invariant, no test and no mention that it is unchecked, and a part that lost its test or pair with nothing taking over, even where it is named as unchecked.
  - PL: Recenzent ocenia jako Important napisaną albo zmienioną część zdania wiążącego bez niezmiennika, testu i wzmianki, że jest niesprawdzona, oraz część, która straciła test albo parę i nic jej nie przejęło, także gdy stoi jako niesprawdzona.
- **WAY-03**: only *Verification* changes, to the new form. It takes **no mark**, by the rule this change writes (see "Choices").
  - EN: WAY-03 names as unchecked who may change an invariant test and what a request names.
  - PL: WAY-03 nazywa jako niesprawdzone to, kto może zmienić test niezmiennika i co wymienia prośba o scalenie.

No pair of examples was added: all three entries had one. No invariant, glossary term, environment fact or part-map entry was written. No decision changes its invariants.

Rows of *Settlements to record*: 1 and 2 in WAY-12, 3 in WAY-419, 4 in `return_step.md` and `review/SKILL.md`, 5 and 6 in `elements/decisions/template.md`, 7 in `foundation_step.md`, 8 in `review/SKILL.md` and `whole_change.md`. The search of the foundation found no row already stated elsewhere.

Opening the tests before dropping the old descriptions (WAY-12, WAY-03): each part the two descriptions name has a test in `elements/common/test_foundation_check.py` with a line `decision:`, so no part moved to the unchecked part for that reason.

## Checks

| Command | Exit code | Note |
|---|---|---|
| `python -B elements/common/foundation_check.py` | 0 | `0 errors`, run after the last edit |
| `python -B gate/run_tests.py elements/common` | 0 | 329 tests, on `ab9938b7` |
| `python -B gate/run_tests.py task-cycle` | 0 | 649 tests, 2 skipped, on `7416b83f` |
| `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests, on the uncommitted change before the last small edits of prose |
| `python -B gate/run_tests.py product-guidelines` | 0 | 14 tests, same state |
| search for added lines with a dash | 2 lines | the heading of WAY-419, whose form is imposed, and a sentence of its *Rationale* that was only rewrapped |

Not run: the whole gate (the handoff forbids it). No new test: the change is prose, and no script changes. No command ran longer than 15 minutes.

## Own-work check

Requirement most likely missed: after the change no instruction tells a writer to write `tests:` (second acceptance criterion). Check: a search over all tracked files for the clause in its forms (``clause `tests:` ``, `tests: <`, "by the clause", "names the tests that hold"), with any whitespace between words. It showed one place, `elements/decisions/template.md`, which calls it the earlier form and says when to remove it. For the third criterion, the diff of `foundations/decisions.md` shows the new form in all three entries it changes, and no other *Verification* field touched.

## Walk through the running product

The change alters no behaviour a user sees: it changes instructions and foundation entries, and no script.

## Reaches beyond the handoff

- `elements/decisions/examples.md`: confirms that WAY-03 is the only exemplar.
- `elements/common/test_foundation_check.py`: the tests behind the old descriptions and the quoted sentence starts.
- `elements/common/foundation_check.py` (`held_by_pair`, `check_held`, `VERIFIED`): that a sentence after `invariants:` is not read as an identifier.
- `task-cycle/skill/request_template.md` and `task-cycle/request_check.py`: how the marks of entries are used.
- `task-cycle/skill/SKILL.md`, step 11 and "The end of a code review": how the return step's commits are reviewed.
- Searches of `foundations/decisions.md` for *Verification* and pairs of examples (WAY-33).

## Working copies

`.runs/author/` of the worktree held edit scripts, extracts of the foundation and test output. Removed.

## Other places that state what changed

Searched: the clause `tests:`; "in words"; "pair of examples", "pair is optional", "neither a test nor a pair"; "test holds part"; "names the tests"; *Verification*; the report of the return step; the old heading of WAY-419.

Changed: the places in the eight files above, among them the field table and the section "Decision or invariant" of the template, both *Verification* points of `record-decision`, the sentence of `return_step.md`, and the *Rationale* and examples of WAY-12.

Left as they are: *Rejected* of WAY-419, which says why the pair is no duty of the return step (a *Rejected* records what was weighed). Its *Verification* example "because a pair of examples is optional" stays as a violating reason. `README.md`, `agent-instructions/README.md` and the docstring of `foundation_check.py` state only the script's behaviour, which does not change.

## Unread material

none

## Searches not found or unclear

- The task says naming a part as unchecked does not mark an entry `the cycle's`, but the three marks leave none for an entry that no row carries and that changes only so. `foundation_step.md` and `request_template.md` now say it takes no mark.

## Choices

- **No mark for WAY-03** (and for any such entry). Rejected: marking it `the cycle's` by "no row carries it whole", which puts before the human the very change *To do* 4 keeps from him. Cost if wrong: the human does not see WAY-03 among the decisions to accept; it still stands in the list of entries.
- **WAY-419 marked `the cycle's`.** Rejected: `row 3`, though the row gives only part of the new text. Cost if wrong: one more sentence for the human to read.
- **The quoted sentence starts of WAY-12 are kept**, so no line `decision:` of `test_foundation_check.py` changes. The task expected the quotations to follow a changed start; no quoted start changed.
- **WAY-12 gives the pair its own paragraph**, because the first paragraph is at its limit of three sentences. Rejected: joining sentences.
- **WAY-12 does not repeat two details of *To do* 1** (a test without the line leaves its part unchecked; a pair is not removed only for a clear boundary): they are rules of form and stand in the template. Cost if wrong: a reader of the entry alone misses them.
- **The report lists have names:** **Parts and their checks:** in the report of the return step, **Parts neither checked nor named:** in the report of the review of the whole change. "No new label" in the task concerns the field of a decision.
- **`foundation_step.md` keeps the loss of a test with WAY-419 and the existing item of changed tests**; item 7 of the request template is not edited.
- No changed invariant test and no changed test at all.
