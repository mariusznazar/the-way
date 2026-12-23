# Findings of the review of slice 8 (reviewer's words; fix range starts at 5df5b7a8)

## Important

### 1. The new cache of handoffs keeps every handoff's whole set of names: memory grows with handoffs times names (trust boundary)

- Place: `process-audit/record_reading.py`, `handoff_reader`, the `@cache` on `names`, read by `unseen_corrections` for each handoff that a turn names.
- What is wrong: before this slice each set was freed after `tie_by_handoff` intersected it with the few wanted paths. Now each whole set stays until the cycle is read. A crafted copy can hold thousands of paths `reports/handoff-<i>.md` that point to one blob of up to `MAX_BYTES` (4 MiB), with a `stages.md` that names them all. A cycle with one unnamed file of remarks then reads and keeps them all.
- Why it matters: the records are untrusted input (WAY-48; the comment above `tied_turns` states that no crafted record may make the count grow with the product of the two). A `MemoryError` is not caught, so one record ends the whole audit, not one cycle.
- Evidence: the probe calls `handoff_reader` with one 1.07 MB blob under many paths. It retains 56 MB for 10 handoffs and 223 MB for 40 (about 5.6 MB each). By extrapolation, not measured: about 22 MB each at 4 MiB, so about 22 GB for 1000 handoffs.
- Direction: keep no whole set, for example drop the cache, or cache only what is asked for (the names intersected with the wanted paths).

### 2. A cost is marked although `stages.md` does not give all the files a turn was given (list cut at 20)

- Place: `process-audit/record_reading.py`, `unseen_corrections`.
- What is wrong: `task-cycle/stage_transcripts.py` `files_named` keeps at most 20 files of a message in *Files named*, and the stage report then warns "the rest are left out of *Files named*". A file of remarks named 21st or later, and in no readable handoff, gives a mark.
- Why it matters: WAY-337, written by this task, says "nothing is marked where that report does not give the files that the turns were given", and its *violates* list names exactly that mark. The new text in `audit_count.py` ("Nothing is marked where the files the turns were given are not all known") is also false for this case. To do 5 asks the same.
- Evidence: the probe's `test_probe_truncated_cell` (20 other files, then the remarks, cut by the real `files_named`) gives `0.009000 (incomplete)`. No stage report in the history of the-way or loop2 holds the warning today (`git log --all -G"name more than 20 files"` over `docs/task-cycles/*/stages.md`: nothing), so the case has not happened yet.
- Direction: treat a cell of 20 files, or a report with that warning, as not giving all the files. Add a test.
