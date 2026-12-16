PASS a774f2bfd98104164181bc54887dbf212e390b1d

# Reading of WAY-02, WAY-13 and WAY-392 against the change 58f27efd..a774f2bf

`git rev-parse HEAD` in the reviewed worktree gives `a774f2bfd98104164181bc54887dbf212e390b1d`; the
worktree is clean. The range holds the three commits of the change, the fix `0267145c` and
`a774f2bf`, which rewraps a *Rejected* of WAY-420, adds to the rationales of WAY-420 and WAY-423 where
their measurements come from, and rewords one sentence of WAY-235 ("lists as a problem a boundary
that loses the only copy with no decision on the refused data"). I read `git diff 0267145c..a774f2bf`
whole; the earlier commits I had reviewed (reports `review-whole-report.md` and
`review-fix-report.md` beside this one).

## What I read

Each entry whole, from its heading to the next heading:

- WAY-02 (`foundations/decisions.md:459-504`);
- WAY-13 (`foundations/decisions.md:6318-6360`);
- WAY-392 (`foundations/decisions.md:12193-12222`).

## What I judged

**WAY-02 — not gone against.** Everything the change writes refers to an entry by its identifier
alone: the new entries WAY-423 and WAY-424, the changed WAY-420, WAY-235 and WAY-360, the guidelines
(`guidelines/coding.md`, `guidelines/testing.md`), the skills and templates, and the comments and
descriptions of the trimmed scripts. A search of the added lines for a fingerprint or a version
beside an identifier (`WAY-nnn@`, `WAY-nnn/n`, `WAY-nnn vN`) finds nothing, and
`elements/common/foundation_check.py`, which checks that each reference names an entry the foundation
holds, reports 0 errors at the head. The change touches no test, so no line `decision:` was added or
needed rewording; no test's `decision:` line quotes a sentence of WAY-235, WAY-360 or WAY-420, the
entries whose sentences the change rewords. The new rule of comments ("the identifier of a decision
stands beside the explanation, never in its place") keeps the form of reference WAY-02 gives and
adds only that an explanation goes beside it, as the task's *Decisions in play* says.

**WAY-13 — not gone against.** The change holds no operation that cannot be undone; the cycle
answered the two questions at its start (trust boundary yes, for `task-cycle/cycle_measures.py` and
`task-cycle/gate_times.py`; irreversible operation no) and both reviews were aimed at that risk. The
change does not widen or narrow WAY-13: the *Rejected* of WAY-235 keeps "widening the check of an
operation that cannot be undone to the paths of the running product" as a way not taken, as the
task's settlement row 4 gives. One observation, no finding: the merge rule the change adds to WAY-420
can take a change into files outside the task, and so into a trust boundary's files that the answer
at the cycle's start did not foresee; WAY-13 still holds there, since the review of the whole change
reads the whole diff and WAY-48 aims a review at any change that touches a boundary's files, and the
same holds today for the other places WAY-420 already sends a change to.

**WAY-392 — not gone against.** The change brings the template's new sentences on refused data to
the-way's own tests through the rule `### Trust boundaries` of `guidelines/testing.md`, which names
its decisions (`WAY-392 · WAY-350`), as WAY-392's complying example asks of a rule that executes a
choice. No part gains its first test, so *Scope* needs no new part, and the change makes no new
departure from the testing template.

## Unread material

none — the three entries were read whole; WAY-350, WAY-375 and WAY-394 were read whole for the review
of the fix.

## Searches not found or unclear

none
