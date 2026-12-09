# Author report — ai-review-09-12-fixes

**Status:** done

## Files changed and commits

- `task-cycle/change/SKILL.md` — +5 −1 (section "1. Read": three sentences added after "…otherwise passed over.", in the paragraph of WAY-420; the "-1" is the changed line that ends with "passed over.")
- `task-cycle/review/SKILL.md` — +5 −1 (section "1. Read", item "The author's report.": one sentence added after "…never lowers a finding's grade.")
- Commit: `b347b850` "Search the distinctive words of a changed rule and have the reviewer repeat the author's search" (on `task/ai-review-09-12-fixes`, by path).

## The sentences

change/SKILL.md: "Where what changed is a rule or a principle and not a name or a count, other places state it in other words: search by each of its distinctive words alone — the words that carry the rule, not those every entry uses — in each language the repository writes, and read the hits, rather than by the phrases you guess it takes. A list of such places that the task, the spec or the plan gives is where the search starts, not its result."

review/SKILL.md: "So are the author's search for the other places that state what changed and a list of such places in the task, the spec or the plan: repeat the search before you rely on it, as section 1 of `task-cycle/change/SKILL.md` gives it — by the old value alone where a name, a count, a list or a path changed, by the distinctive words of the rule where a rule or a principle changed."

## Checks

- `python -B instruction-files/check_instructions.py .` — exit 0, "0 error, 0 warn, 5 info". The two files are not among the files it measures by `size`; it confirms the repository's instruction files and paths are intact.
- Search for tests or other files quoting the sentences next to which the new ones stand ("otherwise passed over", "never lowers a finding's grade"): only the two edited files. No test cites them; none edited.
- No gate, no full suite (not mine, per the handoff). No test written: the change is prose (method section 2, "prose for people gets no test"; the text that instructs agents is not tested by text).

## Own-work check (WAY-164)

- Requirement most likely unmet: the two sentences agree, so that the reviewer's repeated search is the author's search. Check: `rg -U` over both files for the shared terms. Result: "distinctive words" stands in both; "other places that state" stands in both; the reviewer's sentence points to section 1 of the change skill for the way of searching, so the `rg -U` / `\s+` method is not restated. Reviewer's list wording ("a list of such places in the task, the spec or the plan") matches the author's ("the task, the spec or the plan"); reviewer's "by the old value alone" covers name/count/list/path as the task's Answer 3 gives it. Held.
- Second: the new sentences do not replace or contradict the `rg -U` sentence or WAY-420. Both are untouched; the new text follows the `rg -U` sentence in the same paragraph and WAY-420's "a count, a name, a list, a path" stays the trigger for the search, the new text only says how to search when the change is a rule.

## Other places that state what changed

Searched the repository (git-listed files, `rg -U`, `\s+` between words) for: "other places" / "search the whole repository" / the WAY-420 wording; "xargs", "any whitespace", "WAY-420"; "distinctive". The change adds a way of searching; it alters no count, name, list or path a file states. Found, no place stating the old thing:

- `foundations/decisions.md` WAY-420 (line 7602 on) — the decision's sentence, out of scope as the task says; not changed.
- `task-cycle/change/fix.md` lines 14–16 and `task-cycle/skill/return_step.md` lines 10–15 send to section "1. Read" of `task-cycle/change/SKILL.md` and say "as section 1 gives"; they repeat nothing the new sentences replace. Checked, as the handoff asks: still hold, no edit needed.
- `elements/glossary/skill/decide_entry.md` lines 13–15 and `task-cycle/plan/SKILL.md` lines 186–190 carry the `rg -U` search for a phrase of prose for their own steps; they state no search for a changed rule's other places. Named only, no edit.
- `task-cycle/review/fix.md` line 27 (a place left saying the old value is a finding in the fix) agrees with the new reviewer sentence; no edit.

Result: none changed beyond the two files of the task.

## Reaches beyond the dispatch

- `foundations/decisions.md`: WAY-420 read whole (named by the handoff); WAY-33 not read (the handoff gives it via the task and the part map, and the change adds no foundation entry).
- `instruction-files/kind_skill.md` (not named in the handoff's list but named by `instruction-files/SKILL.md` section 2 for a skill's `SKILL.md`): read whole, to place the sentences; both stand in section "1. Read" of the skills where the search and the check are made.
- `task-cycle/review/SKILL.md`: read lines 1–80 (section 1 and the start of 2), the part that holds the change.

## Unread material

- `task-cycle/review/SKILL.md` lines 81 on; `task-cycle/change/fix.md`, `return_step.md` read only in the lines found by search (14–16, 8–17). `instruction-files/changing.md`, `judging.md`, `placing.md`, `writing.md`, `tool_loading.md`: not read (not a mode of this work; the handoff says to read the files `SKILL.md` names only where its steps name them, and the rules cited come from `SKILL.md` and `kind_skill.md`).

## Searches not found or unclear

none

## Choices

- The three-sentence form in change/SKILL.md follows the task's accepted draft, with "a rule or a principle" for the case and "distinctive words … alone" as Answer 1 gives; I added "and read the hits" kept from the task text. Rejected: a pointer to the new rule from the sentence on `rg -U` (the new sentences follow it in the same paragraph, one place).
- The reviewer's sentence points to section 1 of the change skill for the how of the search, instead of restating `rg -U`, so the method has one place (instruction-files: "a rule has one place"). Cost if wrong: the reviewer reads one more section of another skill; the review skill had no such pointer before. Rejected: restating the command in the review skill.
- Dropped from the task's draft the words "each of its key words" (rejected in Answer 1) and did not name the source case or its screens (a rule names a kind of situation, not the incident).

## Working copies

none made; none to remove.

## Problems observed

none.
