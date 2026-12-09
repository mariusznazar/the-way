# Findings for the fix — Minor findings within the task of the review of the whole change

From `reports/review-whole-report.md` (review of `1c4e3df4..b347b850`, first line `PASS b347b850…`), cut word for word. No blocking finding; the two Minor findings below are within the task and are fixed once (WAY-161). The out-of-scope finding O1 is not fixed.

### Minor

**M1 — `task-cycle/change/SKILL.md:47` and `task-cycle/review/SKILL.md:44-46`: the two new passages
name the kinds of change that are not a rule differently, and the review sentence credits section 1
of the change skill with "by the old value alone", which section 1 does not say.** Within the task.

- The change skill's sentence reads: "Where what changed is a rule or a principle and not a name or
  a count, other places state it in other words: …". The sentence before it in the same paragraph
  (line 40) and the review skill's new sentence both name four kinds: "a count, a name, a list, a
  path" and "by the old value alone where a name, a count, a list or a path changed, by the
  distinctive words of the rule where a rule or a principle changed".
- The review sentence says the reviewer repeats the search "as section 1 of
  `task-cycle/change/SKILL.md` gives it — by the old value alone where a name, a count, a list or a
  path changed". Section 1 of the change skill gives the search for those kinds as a search for "the
  other places that state it, so that none is left saying the old thing", with phrase search by
  `rg -U` and `\s+`; it never says "the old value alone". The words come from the task's answer to
  question 3 ("po samej starej wartości"), which settles the reviewer's search, so the content is
  right; only the attribution to section 1 is not.
- Why it matters: the handoff and the task (*Questions to settle*, question 4, "dwa skille mają
  mówić o liście tak samo") ask the two skills to speak of the search the same way. No reader acts
  wrongly through either difference — a list or a path is plainly no rule, and the reviewer still
  searches by the old value — so this is polish. A wording that would close both: in the change
  skill, "and not a count, a name, a list or a path"; in the review skill, keep the dash clause but
  let "as section 1 … gives it" govern only "repeat the search" (for example: "repeat the search, as
  section 1 of `task-cycle/change/SKILL.md` gives it, before you rely on it: by the old value alone
  …").
- Evidence: the diff of the range; `task-cycle/change/SKILL.md:40-51` read in the head.
- The change skill's wording "not a name or a count" is word for word the task's accepted draft of
  *To do* 1 and its *Settlements to record* row 1 ("a nie nazwa czy liczba"); the task marks the
  draft as "accepted as to meaning", so the cycle may set the final words.

**M2 — `.runs/task-cycles/ai-review-09-12-fixes/reports/author-report.md` (no line; the item is
missing): the author's report does not state whether the change alters behaviour a user sees in the
running product.** Within the task.

- `task-cycle/change/SKILL.md:216-221` requires of the one author, "where the change alters no such
  behaviour, that it alters none, with one sentence why" (WAY-406: the author "judges whether its
  change is one and says so in its report"). The author's report has no such line; section 2 of the
  review skill has the reviewer check that judgment against the change, and there is none to check.
- My own judgment: the change alters no behaviour a user sees in a running product — it adds two
  passages of prose to two skill files that agents read; no script, test or output of the-way
  changes. So the omission hides nothing; its only effect is that the request's description has no
  sentence of the author to carry for the walk.
- Evidence: the author's report, read whole (sections: Files changed, The sentences, Checks,
  Own-work check, Other places, Reaches, Unread material, Searches not found, Choices, Working
  copies, Problems observed — no walk item).
- The commits hold nothing to change for it; the remedy is one sentence in the report of the agent
  that takes this finding.
