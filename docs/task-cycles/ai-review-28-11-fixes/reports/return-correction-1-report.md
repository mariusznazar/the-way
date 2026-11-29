# Report — the return step of correction 1

**Status:** done

Range compared: `16f4bb0d..4672bacf` (commits `5a433cb4`, `4672bacf`), head `4672bacf`.

Commits: none. Files changed: none.

## Return step

- **Foundation compared with code:**
  - WAY-148 (`foundations/decisions.md:6539-6669`), read whole. Its second paragraph says the block holds
    one line for each number with the words of its row, and that the script ends with an error where a
    number has no such line, prints the lines missing, writes them with `--fix` and does not check the
    identifier. It says nothing of where the block ends or of indentation, so `block_end` now reading an
    indented `- ` line as a line of the block (`task-cycle/handoff_rows_check.py:147-153`) and the
    script's description ("neither a list item, indented or not, nor blank", lines 25-29) are a detail of
    the script below the decision, against no sentence of it. The *Verification* clause `tests:` ("ends
    with an error where a number ... has no line with the words of its row, prints the lines missing,
    writes them into the block with its switch `--fix` and takes the identifier for no part of the
    check") covers the three new tests: an indented line counts as the row's line (no error, nothing
    printed), `--fix` writes only the missing line and no row twice, and an indented list line after
    text is no line of the block, so the row is printed as missing. The clause names the tests in words,
    with no path or name, as WAY-12 gives; nothing to change. The `decision:` lines: 11 quote
    `"Before the orchestrator sends such a handoff it runs on it"`, the start of the second sentence of
    the second paragraph (`decisions.md:6557-6558`), and 2 (the two tests of several sections) quote
    `"Where the section of the plan that a slice's handoff carries"`, the start of the first sentence
    (`decisions.md:6554`); both are binding sentences and both quotations match word for word; the
    foundation check confirms the lines (0 errors). No mismatch.
  - WAY-337 (`decisions.md:8885-8948`), read whole. Its binding sentence: "A turn of an agent serves a
    fix round when the message that dispatches or resumes it names the round's findings file by its
    path in the cycle's `reports/`, which only the messages of that fix and of the review of that fix
    do, and the cycle's record names each round by that path." It now reads true of a correction.
    `task-cycle/record_template.md:65-70` counts a correction after the human's remarks among the fix
    rounds of the first form, its sub-item opening ``findings `reports/correction-<n>-remarks.md` ``, so
    the remarks file is that round's findings file; and since `4672bacf` the messages of the correction
    and of its review name that path (`task-cycle/skill/correction.md:44-49`,
    `task-cycle/skill/SKILL.md:246-251`), and no other message does. Before `4672bacf` the sentence was
    false of a correction round: SKILL.md had no message name the remarks file, so the share stayed
    unknown for every cycle with a correction. The audit reads any path in a `findings` sub-item as a
    round's file (`process-audit/audit_count.py:88-98`), so it ties those turns with no change of code.
    One reading point, not a mismatch: the sentence's definition "a fix round being the fix of a
    review's findings and the review of that fix" takes the human's remarks on the request as the
    findings of a review, which is the reading the record template gives; the task names WAY-337
    unchanged, so I changed no sentence of it. The *Rationale* ("a findings file named there ties a
    turn to its round with no guess from names"; "the item holds three forms") still reads true: the
    correction uses the first form, so the count of forms stays three. *Verification* ("violates: the
    message that resumes the agent of a fix names its findings file only inside its handoff") agrees
    with the new sentence of `correction.md`. No mismatch.
  - WAY-404 (`decisions.md:9154-9224`), read whole. A correction's sub-item carries the mark
    `contradiction <yes | no>` given by the reviewer of the correction, as the record template gives;
    the change leaves this alone. No mismatch.
  - WAY-12 (`decisions.md:766-837`), read whole. Each `decision:` line names WAY-148 and quotes the start
    of a binding sentence; WAY-148 names its tests in a `tests:` clause with no path or name, and keeps
    its *Rationale* and *Rejected* whole. No mismatch.
  - Part map, `task-cycle` (`foundations/part_map.md:105-118`): files `task-cycle/**`; the change adds no
    file, dependency or trust-boundary file. No mismatch.
  - My own search of the foundation (`foundations/*.md`) by the words the change adds: `remarks` gave
    56 hits; the ones about a correction are WAY-160 (`decisions.md:3005`) and WAY-162
    (`decisions.md:7663`, entry read whole), and neither says which message names which file, so they
    do not bear on the change. `correction-<n>-remarks` (also searched as `correction-.*-remarks`),
    `indented` and `block_end`: no hits. A positive control on the same command found `block_end` and
    `indented` in `task-cycle/handoff_rows_check.py`. A search of `foundations/*.md` for
    `handoff_rows`, `list item` and `list line`: no hits.
- **Decisions written or changed:** none.
- **Invariants written or changed:** none. No rule set by the task, a decision or the human calls for one.
- **Environment facts:** none. The change rests on no source outside the product.
- **Glossary terms:** none. The change uses no word in a meaning for which WAY-95 gives an entry, and no
  term against its entry ("binding sentence" above is used as its entry gives).
- **Part-map changes:** none.
- **Projected entries written whole or in part:** none.
- **Rows of *Settlements to record* written:** none. The correction carries no row.

## Checks

| Command | Exit code |
|---|---|
| `python -B elements/common/foundation_check.py` (output `0 errors`; run once, since no correction was made) | 0 |

I ran no gate and no tests: the handoff says I write no code of the change and run no gate.

## Reach beyond the dispatch

- `task-cycle/record_template.md:55-72, 223-245` (the *Review rounds* item and the *Return step*
  fields): to check whether the record counts a correction as a fix round, for the WAY-337 sentence, and
  to give this report the record's fields.
- `process-audit/audit_count.py:84-109`: to check that the audit takes the remarks file of a `findings`
  sub-item as a round's file.
- `foundations/decisions.md:7659-7736` (WAY-162), found by the search of `remarks`.
- `git grep` of the repository for `no other message` and `names the findings file`: to check that no
  other instruction file still says only the messages of a fix name a round's file. Hits:
  `task-cycle/skill/spec_review.md:11` and `task-cycle/spec/SKILL.md:21`, both about the spec's findings
  file, which do not conflict.

## Observations

- Five tests of `task-cycle/test_handoff_rows_check.py` (lines 99-122: a range, commas and `and`,
  `or` and a middle dot, a number that is no row of the table, a number outside the copied section) carry
  no `decision:` line. They come before this correction's range and the correction did not touch them.
  They check how the script reads "names a row ... by its number" (WAY-148's first sentence) and "a
  number that the section names after the word `row`" in its `tests:` clause. Whether they hold that
  sentence (and so need a line, as WAY-12 gives) or only test how the script reads it is unclear to me;
  I did not change them, since the code of the change is not mine to write.

## Unread material

none

## Searches not found or unclear

- Whether the five tests named under *Observations* hold a sentence of WAY-148 and so need a
  `decision:` line, or only check the script's reading of the copied section: unclear.

## Working copies

I made no copy in `.runs/return-correction-1/` and did not create that directory. I wrote the foundation
check's output once to `.runs/fc.txt`, directly under
`.runs/` and outside my named directory, and removed it by its full path right after the run. Nothing
remains.
