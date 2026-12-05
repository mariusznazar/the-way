# Findings of the review of the whole change (task cycle `long-check-alarm`)

Reviewed head `30811e6d0455da8b9935ca15000e8bbfa06081ea`; report's first line `PASS 30811e6d0455da8b9935ca15000e8bbfa06081ea`.
Blocking findings: none. The Minor findings within the task, in the reviewer's words, follow.

### Minor

All five lie within the task. None blocks.

1. **`task-cycle/skill/SKILL.md:770-774` (step 12) — the list of reasons for "no result" leaves out
   the case this change adds.** The sentence still reads "A run that gives no result within the 30
   minutes — no check starts, a check stands in a queue, or the host does not answer — is a check
   that did not run … write into *Checks* that CI did not answer and the gate ran on your own
   system". The same step now counts a check that started and is still running when the wait ends
   ("a check still running when you stop waiting counts from its start to that moment"), and
   `long_checks.md:17-18` has item 4 say "had run 18 minutes with no result when the cycle stopped
   waiting". The task's *Context* names this exact sentence as what treats such a check like a
   queue or a host failure. Left unchanged, the description says both "CI did not answer" in
   *Checks* and "had run 18 minutes" in item 4 about the same check. The human reads two accounts of
   one run, and the first one is false: CI answered, and the check is long. It is Minor because item
   4 gives the human the correct facts and the 30-minute wait stays unconditional, so the cycle
   behaves correctly. The fix is one clause in the list: "or a check that started has not ended".
   The author's report lists this sentence under "Left, since what they state still holds". WAY-160's
   binding sentence has the same list, but it covers the local run that replaces CI, which still
   holds, so the decision needs no change.

2. **`foundations/decisions.md:8681-8684` (WAY-421, second paragraph) — no example covers the
   paragraph on groups.** The pair at `foundations/decisions.md:8690-8706` covers each case of the
   first paragraph and the "save" clause ("a measurement an agent stopped after 30 minutes stands
   once, as a check that did not run, with the proposal"). It has no case for where the proposal
   and the line stand: the proposal under *Fix or let through*, the line under *You accept by
   merging*. No test holds the paragraph either, so a later change that moves item 18 or 19 to
   another group cannot be measured against the decision except by reading its sentence. The writer
   added that paragraph itself and marked the entry `the cycle's`. WAY-419 makes this Important only
   where the base or the foundation step gave the part a test or a pair, and neither did, so it is
   Minor. Suggested complies/violates additions: "the proposal stands under *Fix or let through* and
   the line under *You accept by merging*" / "the line that points to an open task stands under *Fix
   or let through* with a question".

3. **`task-cycle/skill/request_template.md:378-381` (item 19) and WAY-421's second paragraph — a
   line that waits for no answer keeps the human's section from reading `none`.** Item 19 points to
   an open task and asks nothing, yet it stands in *For you to decide*. That section's `none` means
   "nothing below waits for a yes" (WAY-287, and WAY-289's rationale). While a product's gate stays
   over 15 minutes and its speed-up task is open, the section of every request holds item 19 and
   never reads `none`. A human who merges on a `none` loses that signal for as long as the task
   stays open, possibly many requests. WAY-287 lets a decision add a kind to a group it names, so
   this is no contradiction. WAY-300 already has the closer pattern: where its backlog line stands,
   a sentence in *How to merge* "points to it and does not urge". The author rejected *How to merge*
   because "that part asks nothing", but item 19 asks nothing either. Placement was a question the
   task carried to the cycle (its first *Question carried to cycle*), so it is the cycle's choice
   for the human to see. I recommend the WAY-300 form for item 19 (a sentence in *How to merge*) and
   keeping item 18 where it is. Cost: two lines of the template and WAY-421's second paragraph.

4. **`task-cycle/skill/long_checks.md:19-21` — the count of other gate runs is given only for local
   gate runs.** *To do* 3 lists, for each long check, "ile innych przebiegów bramki szło obok" (how
   many other gate runs went alongside it). The change gives that count for local gate runs alone. A
   CI check or an agent's check command gets "not counted". The author says so ("This is the point
   of *To do* 3 met only in part", choice 4). For CI the count means nothing, since CI runs on the
   host's runners. For an agent's command — the motivating case of the task, a measurement an
   agent runs for 23 minutes on one core — the human cannot tell whether other gates slowed it. It
   is Minor and not a missed requirement: *To do* 1, which says what the cycle measures, asks for
   the count only for the run `gate_times.py` measures, and question 3, which *To do* 3 cites, asks
   only about gate runs. Since this narrows a *To do* point, the request should show it to the human
   as a choice of the cycle (item 5).

5. **`task-cycle/skill/long_checks.md:10-13` — one test suite can raise up to three items.** By the
   grouping rule, the local gate, the CI check `tests` and the CI check `tests-windows` are three
   checks, though in the-way all three run the same command (WAY-16). A slow suite therefore gets up
   to three items 18 in one request, each proposing a task to speed up the same suite. Once the task
   stands, it gets up to three items 19. Question 5 chose "raz" (once) so that "człowiek dostaje to
   samo pytanie dwa razy" (the human gets the same question twice) does not happen. That case is
   narrower, but its reason applies here. The author chose this on purpose (choice 7). A rule that
   merges the checks running the product's one gate command into one item, with each run's time
   listed, would keep the human's question single.
