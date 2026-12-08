# Author report: ai-review-08-12-fixes

**Status:** done

## Commits and files

- `f4eb26b1` — Search prose phrases across line breaks and name plan rows of Foundation entries one way

| File | Added | Removed |
|---|---|---|
| `elements/glossary/skill/decide_entry.md` | 3 | 2 |
| `task-cycle/change/SKILL.md` | 4 | 0 |
| `task-cycle/plan/SKILL.md` | 12 | 5 |

## What changed

1. `task-cycle/change/SKILL.md`, section 1 "Read": after the WAY-420 search sentence, a sentence that a phrase of prose is searched with `\s+` between its words, line breaks included, with `git ls-files -z -- ':!.the-way' | xargs -0 rg -U`, not `git grep` (To do point 1).
2. `elements/glossary/skill/decide_entry.md`, "List the word's uses": `git grep -i -w` removed; the command is `git ls-files -z -- ':!.the-way' | xargs -0 rg -U -i -w` with `\s+` between words, leaving out the pinned the-way (To do point 2).
3. `task-cycle/plan/SKILL.md`, *Checks* bullet: the same command as point 2, with the pinned the-way left out (To do point 3).
4. `task-cycle/plan/SKILL.md`, *Read* bullet on entries the plan writes: the form `Foundation entries, row <n>` wherever a slice's section names such a row (*Goal*, *Read*, *Depends on*, every other field); `Foundation entries, rows <n> and <m>` or a range for several rows; the words `row`/`rows` never without the table's name right before them; a quotation brought to an entry's new words takes the entry's sentence (To do point 4, with answers to questions 3 and 5).

`task-cycle/handoff_rows_check.py` and its tests are unchanged, as the questions specify.

## Choices

- **Exclusion as a pathspec in the command.** The three places state `git ls-files -z -- ':!.the-way' | xargs -0 rg -U ...`. Rejected: a sentence that only says the pinned the-way is left out, with the bare `git ls-files` command. Cost if wrong: a product search would match the submodule's files, which is the case the acceptance criterion names. The exclusion is harmless in the-way itself, where `.the-way` does not exist.
- **Scope of the row form in the plan.** The rule sits in the *Read* bullet, as the to-do draft places it, but its wording covers every field of the slice's section. Rejected: a separate paragraph for the whole section. Cost if wrong: an agent may read the rule as limited to the *Read* bullet; the wording "in *Goal*, *Read*, *Depends on* and every other field" is there to prevent that.
- **Wording of the *Checks* and decide_entry commands.** Each keeps the wording of its sentence; the exclusion is added in each. The rule in change/SKILL.md is a new sentence, not a change of the WAY-420 sentence.

## Checks

- Acceptance probe, in a product that pins the-way as the submodule `.the-way` (built in `.runs/author/probe/product`): `git ls-files --stage` lists `.the-way` as one path (mode 160000). `git ls-files -z -- ':!.the-way' | xargs -0 rg -U 'above\s+the\s+carrying'` printed the match in the product's own `note.md` only, exit 0. The control without the exclusion also printed a match in `.the-way\planted.md`, exit 0. The probe finds the phrase across two lines in both cases.
- In the-way: `git ls-files -z -- ':!.the-way' | xargs -0 rg -U -i -w 'the\s+way' --count-matches`, exit 0 (sanity run; no `.the-way` in the-way).
- `python -B elements/common/test_elements_pending_marker.py`, exit 0 (OK).
- `python -B task-cycle/test_private_paths_check.py`, exit 0 (OK).
- `python -B agent-instructions/test_skill_entry_points.py`, exit 0 (OK). No frontmatter or description changed, so no `skill_entry_points.py --write` was needed.
- `python -B task-cycle/test_handoff_rows_check.py`, exit 0 (OK), run as a check that the script's tests still pass unchanged.
- Test-first: none written. The changes are instruction prose; no test holds these sentences, and the probe above is the own-work check of the search command. The invariant `outbound-link-reach` is a review method and no link was added.
- Not run: `gate/run_tests.py` (not run, per the handoff), the foundation check (no decision line or quoted decision sentence changed).

## Own-work check (section 3)

- Requirement most likely unmet: the task's acceptance criterion — the search command, run in a product that pins the-way as `.the-way`, must not search the pinned the-way (`git ls-files` lists the submodule as one path, and `rg` would search all of it).
- Check: a product probe built in `.runs/author/probe/product` with the-way pinned as the submodule `.the-way`, a planted match inside `.the-way`, and the command `git ls-files -z -- ':!.the-way' | xargs -0 rg -U 'above\s+the\s+carrying'`.
- Result: exit 0. The match printed was `note.md:above the` / `note.md:carrying` (the product's own file, across two lines); nothing from `.the-way\planted.md`. The earlier control without the exclusion matched `.the-way\planted.md` too, so the exclusion is what keeps the submodule out. The probe directory was removed afterwards.

## Walk (section 6)

The change alters no behaviour a user sees in the running product: it changes only instruction text that the cycle's agents read while they search for other places and write plans, and it shows no screen, API answer, command output or product data.

## Other places that state what changed

Search of section 1 over the whole repository (`git ls-files -z | xargs -0 rg -U -i -l`, so the phrase matches across line breaks with any whitespace between words):

- `git\s+grep` — found only in `task-cycle/change/SKILL.md`, in the new sentence that says the search is not `git grep`; no other tracked file states the old `git grep -i -w` rule any more.
- `line\s+breaks\s+read\s+as\s+spaces` — found in `elements/glossary/skill/decide_entry.md` (the rule, changed).
- `rg\s+-U` — found in `elements/glossary/skill/decide_entry.md`, `task-cycle/change/SKILL.md` and `task-cycle/plan/SKILL.md` (the three places that state the command, all changed).
- `any\s+whitespace\s+between` — found in `task-cycle/change/SKILL.md` and `task-cycle/plan/SKILL.md` (the new sentence and the *Checks* sentence).
- `ls-files\s+-z` — the same three files as `rg\s+-U`.
- `named\s+by\s+its\s+row` and `Foundation\s+entries,\s+rows?\s+<n>` — found only in `task-cycle/plan/SKILL.md` (the changed *Read* sentence).

Changed: `elements/glossary/skill/decide_entry.md` (point 2), `task-cycle/change/SKILL.md` (point 1), `task-cycle/plan/SKILL.md` (points 3 and 4).
- Found, not changed: `task-cycle/change/SKILL.md` already had the WAY-420 search sentence; the new sentence is its addition. `task-cycle/change/fix.md` and `task-cycle/skill/return_step.md` are named in the task's Context (task.md, line 81) as pointing to section 1 of `change/SKILL.md`; I did not open them, and my grep for the command text found no copy of it in them.
- `task-cycle/handoff_rows_check.py` documents the row form; left unchanged per the question 2 answer.
- Foundation entries: none written. Both rows of *Settlements to record* go to skill or instruction files.

## Working copies

- `.runs/author/probe/` (product with a pinned the-way submodule, for the acceptance probe): removed with `rm -rf` by its full path. `.runs/author/` is empty.

## Reach beyond the dispatch

- Read `task-cycle/plan/SKILL.md` whole and `elements/glossary/skill/decide_entry.md` whole, as the files I changed.
- The whole-repository search for the search-rule and row-form text is in "Other places that state what changed" above; its hits were read as lines, not as whole files. No file read whole beyond the dispatch.

## Unread material

- none. The dispatch's foundation entries were read whole: `foundations/decisions.md` WAY-420 (7602-7703), WAY-148 (6551-6698), WAY-12 (767-838), WAY-99 (2532-2578); `foundations/part_map.md` *glossary* (46-55) and *task-cycle* (105-117); `foundations/invariants.md` `outbound-link-reach`, `tracked-file-private-paths`, `elements-pending-marker` and `skill-entry-points` (76-114, 284-292). The method files `task-cycle/change/SKILL.md` and `task-cycle/skill/foundation_step.md` were read whole.

## Searches not found or unclear

- none

## Problems observed

- The shell guard blocked a `rm -rf "$P"` that used a shell variable; the probe directory was removed with its literal path instead. No effect on the work.
