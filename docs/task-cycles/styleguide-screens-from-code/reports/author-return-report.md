# Return step report

**Status:** done

Commit `71980912` on `task/styleguide-screens-from-code`, range `2efea09d..71980912`. Not pushed.

| File | + | - |
|---|---|---|
| `elements/decisions/template.md` | 2 | 1 |
| `foundations/decisions.md` | 6 | 4 |

## What no longer matched, and the correction

1. **WAY-05 collided with WAY-114 with no precedence recorded** (found by the search of the foundation). A kept row written as a split-off decision is shown in the request's section for the human's decisions (WAY-05, `request_template.md` item 6), while WAY-114 has an entry written whole from an accepted row accepted with the task document, and its *Verification* calls listing such entries in that section a breach. WAY-05 now says it prevails over WAY-134 and over WAY-114 in that area, *Relations* reads `narrows WAY-134 · narrows WAY-114`, its *Rationale* gives the reason and its *complies* example shows it (WAY-25).
   - Passage of what the human accepted that gives the outcome, quoted from the task document, *Questions to settle*, "Czy ta odpowiedź obejmuje też wiersz tabeli ustaleń…": "tak — cykl zapisuje taki wiersz jako nową decyzję wydzieloną według WAY-19, oznaczoną `the cycle's`, a człowiek widzi ją przy scaleniu; WAY-134 dostaje ten wyjątek od zatrzymania cyklu pytaniem."
   - This is a change of a binding sentence and of *Relations* made after the review of the whole change.
2. **The template's sentence that the reasons move with a split-off part gave no reason** (WAY-293). One clause added to `elements/decisions/template.md`.

## Entry to report

WAY-05 stays `the cycle's`. The request names the precedence over WAY-114 with the passage above.

- EN: A sentence that does not fit a decision within its limits is met by moving a part that can change on its own into a new decision, without cutting meaning or hiding binding sentences, asking only where nothing can be split off; a task's row written so is shown to the human at the merge.
- PL: Gdy zdanie nie mieści się w decyzji w limitach, agent wydziela część, która zmienia się sama, do nowej decyzji, nie ścina sensu i nie chowa zdań wiążących, a pyta tylko, gdy nie ma czego wydzielić; wiersz zadania tak zapisany człowiek widzi przy scaleniu.
- Its added pair now reads, word for word:

```
  For a sentence that does not fit, an agent compares the change with the decision:
  - complies: a cycle's writer finds that a new sentence would take a decision past its limit of
    words, moves the part of the decision that can change on its own into a new decision marked `the
    cycle's` with every meaning kept, and does the same for a row of a task whose named decision
    cannot hold it, the request putting that decision before the human;
  - violates: the writer rewords the other sentences so that a condition or a list falls away; puts
    binding sentences into *Verification* or a guidelines file; stops the cycle with a question
    although a part could be split off.
```

The pairs of WAY-19 and WAY-422 are as the author and fix reports give them (WAY-422 in the fix report's wording).

## Where each settlement went

| Row or choice | Place |
|---|---|
| Row 1 | WAY-422 (new), with `product-guidelines/styleguide/template.md` and `starting_rules.md` |
| Row 2 | WAY-19, second paragraph, with `elements/decisions/template.md` |
| Row 3 | WAY-05, third paragraph (`narrows WAY-134`, `narrows WAY-114`), with `elements/decisions/template.md`, `task-cycle/skill/foundation_step.md` and `request_template.md` |
| Choice: the rule of a screen's sections is a required rule of the styleguide form (fix of I2) | `product-guidelines/styleguide/template.md`, with its reason; no entry, as a rule of one template (WAY-293) |
| Choice: reasons and rejected ways move with a split-off part (fix of M3) | `elements/decisions/template.md`, with its reason; no entry, the same ground |

No environment fact, glossary entry, invariant or part of the map is written: the change rests on no outside source the foundation lacks (finding M4 of the review stays contested), uses no word in a meaning that WAY-95 gives an entry, sets no rule a test or a check of its own holds beyond the decisions above, and adds no file or dependency between parts.

## Compared

WAY-05, WAY-19, WAY-422 with the changed files; WAY-134 and WAY-114 with WAY-05 and `request_template.md`; the part map entries `decisions`, `product-guidelines` and `task-cycle`; the glossary's "foundation step", "guidelines" and "user interface". Search over the tracked files by the names and words the change adds: `split off`, `Sections of screens`, `screen's section`, `does not fit`, `rejected ways`; and over the other decisions for `required rule`, `the cycle's` and a styleguide's screens (WAY-174, WAY-213, WAY-215 matched and are unaffected).

## Checks

| Command | Exit | Result |
|---|---|---|
| `python -B elements/common/foundation_check.py` (on `71980912`) | 0 | 0 errors |
| `git diff --check 2efea09d HEAD` | 0 | no whitespace errors |
| `python -B task-cycle/private_paths_check.py foundations/decisions.md` | 0 | 0 listed |
| `python -B task-cycle/private_paths_check.py elements/decisions/template.md` | 0 | 0 listed |

Not run: the gate and the test directories; the two files changed here are Markdown that the earlier runs of the changed parts' tests do not read differently (a judgment, not a run).

## Other places that state what changed

Searched: `narrows WAY-134` and the words above. `task-cycle/skill/request_template.md` item 6 already states the showing at the merge. Nothing else changed.

## Reaches beyond the dispatch

`foundations/part_map.md` (three entries) and `foundations/glossary.md` (the entries named above), for the comparison the step asks.

## Working copies

`.runs/author/` held two edit scripts. Removed.

## Unread material

none

## Searches not found or unclear

none
