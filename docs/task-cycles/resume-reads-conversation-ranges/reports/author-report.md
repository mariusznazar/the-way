# Author report — resume-reads-conversation-ranges

**Status:** done

## Commits
- `9ce3c007` on `task/resume-reads-conversation-ranges` (base `33adedc8`): one commit with the decisions and the instruction text.

## Files changed (+/- lines)
- `foundations/decisions.md` +74 (WAY-426, WAY-427, at the end of the section "Task refinement and readiness")
- `project-level/lead/conversation_template.md` (resumption paragraph rewritten, new paragraph on what a refiner's turn writes, "Acceptance and cleanup" reads more)
- `project-level/lead/answering.md` (first paragraph, write-in-newest-version sentence, package paragraph, "Read all round questions")
- `project-level/lead/skill/SKILL.md` (step 0 resume point, step 3.3, step 4 deletion point)
- `project-level/task/skill/orchestrated_mode.md` (first paragraph; first bullet gets the one-line rule)
- `project-level/plan/skill/delegated_mode.md` (first paragraph)

## Checks
- `python -B elements/common/foundation_check.py` — exit 0, "0 errors" (run after `git add` of all changed files; WAY-426/427 pass the length limits).
- `python -B -m pytest project-level -q -x` — exit 0, 331 passed, 170 subtests passed, 143 s.
- `python -B agent-instructions/skill_entry_points.py --check` — not valid (the script knows only `--write`; exit 2). Not rerun: no skill name or description changed, so no entry point is affected.
- Full gate: not run (not mine).

## Decisions written
- WAY-426 (row 1): "What does an agent that takes up a project refinement conversation read of it, and how does it find what to read?"
  EN: A resuming agent reads the header, the turns from the last refiner's turn, all `### Human answers`, for each question not written in full in the last refiner turn its newest version and later `### Answers` sections, and an earlier part only where the text points to it; it finds ranges from the list of heading lines (and `Actor:` lines) with line numbers, with no script and no list of turns in the header.
  PL: Agent wznawiający czyta nagłówek, tury od ostatniej tury refinera, wszystkie `### Human answers`, dla pytań nieprzepisanych najnowszą wersję i późniejsze `### Answers`, wcześniejszy fragment tylko gdy tekst go wskazuje; zakresy znajduje po liście nagłówków (i wierszy `Actor:`) z numerami linii, bez skryptu i spisu tur.
  Marked `row 1`. Rejected: the three ways of Q1/Q2 *Not chosen* (header+last turn+pending answers; script; list of turns in header), each with the cost the source keeps.
- WAY-427 (row 2): "What does a refiner's turn write of the questions of a project refinement conversation?"
  EN: A refiner's turn writes in full only new questions and those whose any field changes (Answer review included); every other question gets one line with ID and the turn of its newest version, with no heading; the human package still carries each open question whole, taken from its newest version.
  PL: Tura refinera zapisuje w całości tylko pytania nowe i zmienione; inne wskazuje jednym wierszem z numerem tury najnowszej wersji, bez nagłówka; paczka dla człowieka niesie pełny materiał każdego otwartego pytania z jego najnowszej wersji.
  Marked `row 2`. Rejected: leaving the turns as they are (the one way Q3 keeps that is a product way; `/park` as a separate task is a way of the process and stays out).
- Parts not carried by a row, marked `the cycle's`: the `Actor:` lines added to the heading listing (needed because the last refiner's turn cannot be told from the headings alone; every turn skeleton holds all sections), and the rule that the answering agent writes no answer in a section of its own turn (task point 4 states it; kept in `answering.md`, not in a decision). The `Actor:` addition is in WAY-426's binding sentence; the human sees it at the merge.
- No pair of examples was added beyond *Verification*'s `complies`/`violates` (no test holds the sentences: instruction text, per "test behaviour, not text").

## Own-work check (WAY-164)
Requirement most likely missed: acceptance criterion 1, that from the list of headings alone one can point to each question's newest version and the `### Answers` after it. Check: read `samouczek.md`'s described shape against the rule: `#### Q<n>` headings give the newest version (last heading), `### Answers` headings give the later answers, and the one gap — which turn is the last refiner's — needed `Actor:` lines, so the listing pattern `^(#{1,4} |Actor: )` includes them. I did not run it on `samouczek.md` (a product's file, not for this change to touch; confirmed only that the pattern is grammatically what the template shows). Not machine-verified against a real conversation.

## Reaches beyond the dispatch
- Read `elements/decisions/template.md`, `skill/read.md`, `skill/decide_entry.md` and the section of `foundations/decisions.md` that places the entries (the handoff named the skill; these are the files the skill names).
- Grepped `project-level/lead/skill/technology_run.md`, `project-level/skill/delegated_mode.md` and the glossary for reading rules: none states "all turns".

## Other places that state what changed
Searched the whole repository (git ls-files, `rg -U`, whitespace-tolerant) for `all turns`, `every turn`, `whole conversation`, `read conversation`, `On resumption`, `Edit only answer`, `Read all turns`, `header and all`, `project-refinement`, `conversation_template`. Found exactly the five places the task lists plus nothing else stating the rule; tests name none of the sentences. Changed: all five. Not changed: `project-level/skill/delegated_mode.md` (states the template is read first, no reading range), `project-level/lead/skill/technology_run.md` (no reading range), glossary (no entry on conversation reading).

## Unread material
none (WAY-154/155/150/134/113/256/265 read; WAY-134, 113, 150, 256 read in the part of the entry shown by a 60-line cut where the entry was longer — the parts I read held what the change relies on; the index of decisions was generated and not read in full beyond what the above needed).

## Searches not found or unclear
- `skill_entry_points.py --check` does not exist (the script takes only `--write`); the-way's AGENTS.md describes tests, not that flag.
- Whether a refiner turn can be told from the headings alone: not found in the template (every turn skeleton holds all sections); settled by adding `Actor:` lines to the listing. Flag for the reviewer.

## Choices
- Put the newest-version definition ("last heading of the question") and the one-line pointer in the template paragraph before the resumption paragraph; the resumption paragraph states the guarantees and where each shows.
- Decisions placed in "Task refinement and readiness" as WAY-426/WAY-427 (next free numbers after WAY-425).
- Edits to `answering.md`, `lead/SKILL.md` and `orchestrated_mode.md` use "as the paragraph on resumption ... gives" to keep the reading rule in one place. Cost if wrong: a reader of one file must open the template — which each already reads first.

## Working copies
`.runs/author/` (index and draft of the decisions) was removed before return.
