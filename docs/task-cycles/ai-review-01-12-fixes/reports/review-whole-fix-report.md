PASS 8d733437aa72433b4299e51e70c515eefa059ef8

# Review of the fix of the findings of the review of the whole change — task cycle `ai-review-01-12-fixes`

Range `6ccbb12e..8d733437`, one commit (`8d733437`). `git rev-parse HEAD` in the worktree gave
`8d733437aa72433b4299e51e70c515eefa059ef8`, the head of the dispatch. The findings file
(`reports/review-whole-findings.md`) bounds this review, as `task-cycle/review/fix.md` gives.

## Each finding of the findings file

- **I1 (Important) — fixed.** `foundations/decisions.md:7311-7312` now reads "only where the
  running product does not show its change before that later slice is made". "That later slice"
  refers back to "a later slice" earlier in the same sentence, the slice that takes the walk over.
  The rule now says what `task-cycle/plan/SKILL.md:204-206` ("before that later slice is made") and
  `task-cycle/skill/planning.md:18-20` ("before the later one is made") say. In the case of the
  finding (slice 1 adds data, slice 3 shows it, slice 5 adds another screen), leaving slice 1's walk
  to slice 5 now breaks the sentence of the entry as well as the skill. `git grep` for "before a
  later slice" on `8d733437` outside `docs/` finds no line. Not contested.
- **M1 (Minor) — fixed.** `decisions.md:7585-7586`: "In this area this decision prevails over
  WAY-229: the orchestrator sets the class of a slice it adds at the end of the plan, by the measure
  of that decision." The area is unchanged, and it now names the branch of the paragraph before it
  ("adds a slice at the end of the plan") in its own words. *Relations* still reads `narrows
  WAY-229`, as WAY-25 asks.
- **M2 (Minor) — fixed.** `decisions.md:7330-7331`: the *Verification* of WAY-406 now names "the
  plan" among what an agent compares, so the two violating examples that only a plan shows can be
  checked against the material it names.
- **M3 (Minor) — fixed.** `task-cycle/change/SKILL.md:132-133`: "data the product shows — or a
  slice whose section leaves a walk …"; the dash closes the aside and the sentence reads as one.

Nothing in the fix's diff breaks anything else: it changes five lines of two entries and one line of
a skill, and touches no pair of examples and no code.

## Findings

### Critical

none

### Important

none

### Minor

- **N1 — `foundations/decisions.md:7343-7350`** (WAY-406, the violating examples of its pair),
  within the task, blocks nothing. The fix narrows the second paragraph of the binding sentences to
  "before that later slice is made". The pair still has no violating example for the case the
  narrowing excludes: a slice leaving its walk to a slice after the one where the running product
  first shows its change. The nearest example, "the executor of a slice whose change the running
  product already shows leaves its walk to the executor of a later slice", is about the leaving
  slice's own change being visible right after it, not about a later slice that shows it. The
  sentence itself holds the rule, so no reader misreads it. Without an example, though, an agent who
  compares a plan with the pair alone does not see that case as a violation. A violating example
  such as "a slice that adds data leaves its walk to a slice after the one whose screen first shows
  that data" would close it. The fix's report records this as a choice the findings did not ask for
  ("no new example in the pair"). WAY-419 does not reach it, since neither the base nor the
  foundation step gave this part an example, so it is Minor.

## Declined to judge

none

## Checks run

| Command | Where | Exit | What it showed |
|---|---|---|---|
| `git rev-parse HEAD` | reviewed worktree | 0 | `8d733437…`, the dispatch's head |
| `git log --oneline 6ccbb12e..8d733437`, `git diff 6ccbb12e..8d733437` | reviewed worktree | 0 | one commit, 2 files, 6 lines changed |
| `python -B elements/common/foundation_check.py` | reviewed worktree, head | 0 | 0 errors |
| `python -B instruction-files/check_instructions.py` | reviewed worktree, head | 0 | 0 error, 0 warn, 5 info |
| `git grep -n -E "before a later slice\|adds so\|data the product shows —," 8d733437 -- . ':!docs'` | reviewed worktree | 0 | no line of the old wordings; the only hits are "adds something" in unrelated files, matched by "adds so" |
| reading of `decisions.md` line 7312 | reviewed worktree | — | 99 characters, within the log's width |

I did not run the test directories again. The fix changes no script and no test, no test quotes a
sentence of WAY-406 or WAY-420, and the fix's report gives exit 0 for `task-cycle`,
`elements/common`, `agent-instructions` and `product-guidelines` on `8d733437`. The full gate is
the cycle's run (CI on the request).

## Reach beyond the dispatch

- `foundations/decisions.md` lines 7299-7351 and 7564-7590 (WAY-406 and WAY-420 around the changed
  lines), to read each changed sentence in its entry.

## Working copies

none made; no worktree, clone or file was created for this review.

## Unread material

WAY-294 is now read whole (its binding sentences and *Verification* in the earlier review, its
*Rationale* and *Rejected* in this one), as the handoff asked. It does not bear on the fix. The
rest of the earlier selection holds: 11 decisions of its index are now read whole (the 10 named in
`reports/review-whole-report.md` and WAY-294), and `guidelines/coding.md` and
`guidelines/testing.md` were read whole. Otherwise none.

## Searches not found or unclear

none
