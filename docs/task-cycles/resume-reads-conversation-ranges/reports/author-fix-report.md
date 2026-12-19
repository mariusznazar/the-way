# Author fix report 1 — resume-reads-conversation-ranges

**Status:** done
**Commit:** the fix commit on top of `9ce3c007` (see `git log -1`).

## Findings
- I1 fixed: `project-level/plan/skill/delegated_mode.md:5` now reads "read it as the paragraph on resumption of that template gives". Check: `rg 'that paragraph gives'` finds nothing.
- I2 fixed: WAY-426 gets a third binding paragraph: before the conversation is removed at acceptance, the agent that checks the transfer reads, by the same listing, the newest version of every question, every `### Answers` and every `### Human answers`. Part not carried by row 1: marked `the cycle's` (cleanup clause added to WAY-426 rather than a new decision; it is a part of the same reading). Verification pair extended (complies: reads every `### Answers` before removal; violates: deleting after reading only the resumption range). Check: foundation_check exit 0, 0 errors (word and sentence limits hold).
- M1 fixed: complies example now says "its newest version".
- M2 fixed: the `### Questions` part of the fillable file has a placeholder line for the one-line mention.
- M3 fixed: `project-level/lead/skill/SKILL.md` step 3.2 says "answer fields".
- M4 fixed: `project-level/lead/answering.md` package paragraph names `conversation_template.md`.

## Checks
- `python -B elements/common/foundation_check.py` — exit 0, 0 errors (run after `git add`).
- `python -B -m pytest project-level -q -x` — exit 0, 331 passed, 170 subtests passed.

## Other places that state what changed
Searched `answer\s+sections`, `that\s+paragraph`, `all\s+turns`, `Answers` over tracked files: no further place says the old thing.

## Defects left uncorrected
none

## Unread material
none

## Searches not found or unclear
none

## Working copies
none made.
