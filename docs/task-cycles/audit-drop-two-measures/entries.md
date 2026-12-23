### WAY-337 — How is the cost of a cycle measured?

A cycle's cost is two numbers, neither divided by a measure of the size of the task: its cost at
constant prices, computed from a price list of models that carries a date, and the share of that
cost spent in fix rounds, a fix round being the fix of a review's findings and the review of that
fix. A turn of an agent serves a fix round when the message that dispatches or resumes it names the
round's findings file by its path in the cycle's `reports/`, which only the messages of that fix
and of the review of that fix do, and the cycle's record names each round by that path. The share
is `0.0%` only where the record says the cycle had no fix round, and unknown wherever the record and
the stages cannot tie each round to the turns that served it.

The record's item *Review rounds* also takes a sub-item for a review that passed with no fix, in a form
of its own that opens with the word `review` and holds the result `PASS` and the path of the review's
report in `reports/`, with no findings file. Such a sub-item is no fix round for the cost of a cycle
and for its share, and the audit of the process reads it as a round with no contradiction with the
settlements (WAY-404).

- **Scope:** process-audit, task-cycle
- **Based on:** none
- **Relations:** none
- **Verification:** tests: that a sub-item of the item *Review rounds* that opens with the word
  `review` and holds the result `PASS` is no fix round of the cost and of the share, and that a
  record whose item holds such sub-items alone says the cycle had no fix
  round. For the rest, an agent
  compares a change with the decision:
  - complies: the cost of a cycle is shown as an amount at the prices of one dated list and as the
    share of the fix rounds in it; the share counts once each turn whose message named a findings
    file of a round the record names; a record that tells its rounds in prose, without their
    findings files, leaves the share unknown;
  - violates: the cost is a sum of tokens of every kind and model; the cost is divided by the lines a
    cycle changed; a turn is put in a fix round by the words in the name of a report or of an agent;
    a record that names a fix round in any form gets a share of `0.0%`; the message that resumes the
    agent of a fix names its findings file only inside its handoff.
- **Origin:** none

*Rationale:* at constant prices a cycle's cost changes when its work changes, not when the price of a
model does, and the share of the fix rounds shows how much of the cost went to work that a review
sent back. A divisor taken from the task would turn both into a ratio whose changes could come from
the task as well as from the process, and the measure of size would have to be chosen. The message
that sets an agent working is the one text that holds, at the moment the work starts, what the
work is for; a findings file named there ties a turn to its round with no guess from names, which
differ from one cycle to the next. A share given where the tie fails is a figure that looks
measured; unknown says the measure is missing. A review that passed with no fix has no findings
file and serves no fix round, so it takes a form of its own in the record: a fix round stays tied
to its findings file, and a cycle that sums up such reviews has a place for them that costs its
record no unknown. The price: the item holds three forms, the third being that of the round of a
spec's review (WAY-404), and a reader of it tells the sub-items of the fix rounds from those of the
reviews that passed by their first word.
*Rejected:* a cost divided by a measure of the size of the task — the human settled that cost is
measured by the two numbers alone, and the source keeps no reason beside it; a turn put in a fix
round by the words `fix` and `review` in the names of reports and of stages — records name their
fix reports in other words, and a cycle that had a fix round got a share of zero; a turn tied to a
round by its time against the times of the record — the record and the report of a cycle's stages
write times in different forms and zones; the share given only as zero or unknown until the report
of a cycle's stages carries the tie — the measure stays empty in every cycle that has a fix round;
the item *Review rounds* forbidding the sub-item of a review that passed
with no fix, which leaves its
trace in the table of events — the cycle's leader wants those reviews summed up somewhere, so
without another place they would be written there all the same, and each such record would give
unknown; the count skipping with no word each sub-item not opened with
`findings` — a fix round written
with a slip in its opening would vanish without a trace, giving a false `no` for Q1 and a share of the
fix rounds that is too low.

### WAY-339 — When do the measures of the audit stop being comparable?

A new series of the cost of cycles, the two numbers of WAY-337, starts only with a new price list or
with a change of the script that measures the cost, `task-cycle/cycle_stages.py` with the module
`task-cycle/stage_transcripts.py` that it imports; a new series of the count of remarks starts
wherever a series of the cost starts and also with a change of the form of a stage report, of the
list of classes or of the instructions of the reviewer. The measures of how a cycle's agents use
context and the prompt cache and the times of the gate form series of their own: a new series of
those starts only with a change of the script that counts them or of the script that records them,
and, for the times of the gate, also with a change of the test runner of the process; no change of
the instructions of the cycle, the reviewer's and the author's included, starts one.

The audit compares each measure only within a series of its own kind, and judges a version of the
process by the cycles that ran on it, never one week against another; and where a cycle's own change
changes a tool that measures — the script that measures the cost, the script that counts the
measures of context and cache use, the script that records the gate times or the test runner of the
process — the audit gives the measures of that tool for that cycle as unknown, with the reason that
the cycle changed the tool that wrote them, and its other measures as they stand under the version
it ran on. The count gives each series as an image of all its cycles - what its
kind carries, the answer Q3 and the fall standing only where two groups meet (WAY-417) - and,
inside it, as a comparison before and after a change: the cycles on the versions that hold the
change against those on the versions that lack it, both groups of that series, the version a cycle
ran on, never its date, deciding its group; for the times of the gate both take only the runs that
WAY-350 compares. That comparison is made for each fixed issue of the register of problems with a
fix commit, and for no other change.

Only the cost, the total time of a gate run and the context and cache measures stand apart for each
repository wherever shown, so no median or fall of them joins two products' cycles.

The measures of how a cycle's agents use the context and the prompt cache of the model — the number
of model calls, the size of each call's context, the tokens written to the cache and the tokens
written to it again, and, for each agent of the cycle, the bytes of the decision log and of the
index of decisions that entered its context and how many times each entered it — are counted by a
script of their own into a file of their own in the cycle's record, and are never columns of the
stage report of the cycle's stages, the table of its tokens by model. The one exception is that this
report holds, for each stage and model, the tokens written to the cache at each lifetime, as an
input of the cost (WAY-337) and not as a measure of cache use: the script that measures the cost
counts them, the script of the other measures counts the same tokens for its own file, and neither
takes its figures from the file of the other.

- **Scope:** process-audit, task-cycle, gate
- **Based on:** none
- **Relations:** none
- **Verification:** invariants: audit-series-script-paths. tests: that the audit compares the cost
  and the count of remarks each only inside a series of its own kind, and that a series of the cost
  ends only at a new price list or a change of the script that measures the cost, and a series of
  the count of remarks also at a date of the list of classes and a change of the files that give the
  form of a stage report or of the type of agent the reviewer receives its instructions as; that
  none of these splits the series of the measures of context and cache use or of the gate times,
  and that a change of the script that counts the first, of the script that records the second or of
  the test runner of the process splits only the series of its own measures; that a cycle whose own
  change changes a tool that measures gives the measures of that tool, the times, the cost and the
  share of the cost in fix rounds for the script that measures the cost, as unknown with the reason
  that the cycle changed the tool, and its other measures as they stand under the version it ran on;
  that the stage report holds, for each stage and model, the tokens written to the cache at each
  lifetime, and that the script that measures the cost and the script of the other measures count
  the same tokens from the transcripts; that the count gives each series as an image of all its
  cycles that carries what its kind carries and neither the answer Q3 nor a fall, and, for each fixed
  issue of the register with a fix commit that has cycles of the series on both sides of it, as a
  comparison before and after the fix of the cycles on the versions that hold it against those on
  the versions that lack it, the version a cycle ran on and never its date deciding its side, a
  cycle whose version git cannot place standing on neither side, the times of the gate on both sides
  taking only the runs that WAY-350 compares, that the cost, the total time of a run of the gate
  and the measures of context and cache use stand apart for each repository in the image of a
  series, in its comparison before and after a fix and in its rows per version, a fall and the
  answer Q3 being set against the same repository, so that no median of any of them joins two
  products' cycles, and that an issue that is open or dropped, one whose
  fix is no commit, one whose fix the checkout of the-way lacks, and a change with no fixed issue in
  the register give no comparison. For the rest, an agent compares a change with the decision:
  - complies: the cycles of one version of the process are compared with the cycles of another
    version inside a series; a later change that adds one more measure of context or cache use adds
    it to the script and the file of those measures, and the stage report keeps the columns it has;
    the file of those measures gives for the reviewer of the whole change the bytes of the decision
    log that entered its context and in how many reads, and the bytes and reads of the index of
    decisions it wrote, beside its other figures;
  - violates: the cost or the number of remarks of one week is set against that of the week before;
    a change adds to the stage report a column of a measure of context or cache use other than the
    tokens written to the cache by lifetime that the cost is priced from; the script of those
    measures writes its numbers into the stage report; the script that measures the cost takes the
    tokens written to the cache from the file of the measures, or the script of the measures takes
    them from the stage report; the bytes of the decision log are counted once for the whole cycle
    and not for each agent, or the reads of the index of decisions are left out of them.
- **Origin:** none

*Rationale:* a change of the form of a stage report changes how many remarks a cycle yields, as the
rise of remarks after WAY-260 shows, a change of the price list changes the cost of the same work,
and a change of the list of classes or of the instructions of the reviewer changes what is counted
and what is found. A number from before such a change says something about the change as well as
about the process. The cost and the count of remarks are split apart because only a new price list
and a change of the script that measures the cost change what the cost says of the same work: the
audit exists to say whether the process got dearer, and a change of the reviewer's instructions is a
change of the process, so a series of the cost that such a change ended would never hold the two
sides to compare, as WAY-339 holds for the measures of context and cache use and the gate times. The
price taken: after a change of the reviewer's instructions the audit cannot tell "the reviewer found
more" from "the process got dearer", since a rise of the cost in the series of the cost may be
either, while the count of remarks, which does change meaning with the reviewer, has the series that
ends there. The measures of context and cache use and the gate times are the numbers by which a
change to the instructions of the cycle is judged, so a series that such a change started would
never hold the two sides to compare; what changes their meaning is a change of the script that
measures them, or of the test runner whose output the times of the directories are read from, and
those are the changes that start their series. The test runner is part of the measurement of the
gate times: a change of how it runs the directories changes what the time of each one measures, and
its output is what those times are read from. A cycle that changes a tool that measures is measured
by two versions of that tool, the one it ran on and the one it left, and its figure of what the tool
measures belongs to neither alone; unknown says the measure is missing where a figure would look
measured, and the cycle's other measures stay as they are. The price: such a cycle gives no figure
of the tool it changed. A column of the stage report for the measures of context and cache use would
be a change of the script that measures the cost and would end the comparison of the cost of cycles
across it, while a file of its own changes no form of the report. The columns of the tokens written
to the cache by lifetime that the stage report does hold have this price, taken on purpose: the cost
needs them for each stage and model, and the file of the measures, whose figures are for each agent
with no model and no stage row, cannot give that. The price of the columns: the tokens written to
the cache are counted by two scripts, and the series of the cost ends at the change that brings the
columns. The bytes of the decision log and of the index of decisions in each agent's context show
what the rule of reading the foundation (WAY-150) costs each agent and whether a change of that rule
lowered the cost, so they are counted with the other measures of context use, in every cycle, where
the cycles on the two sides of such a change can be compared. The price: a second file in each
cycle's record, and a second reading of the record for the audit. The cycles of two products whose
costs differ several times over give a median that lies between the two groups and moves with one
cycle, so that a fix can look dearer while the cycles of each product grew cheaper; the total time
of a run of the gate joins runs that check other directories in each product; and the calls of a
cycle, the context of each call and the share of the context in large calls differ between the
products too, so that their joint median lies between them and moves with every cycle. All three
stand apart for each repository, while the count of remarks and the time of each directory stay
common: a series of the count of remarks often holds one cycle, and the time of a directory already
belongs to one repository by its name. The price: each side of a comparison holds fewer cycles, a
product with few cycles in a series gives more rows per version with no known value and falls that
rest on one or two cycles, and the size of the tasks still moves the median.
*Rejected:* the changes that start the series of the cost, with the script that counts the measures
of context and cache use added to them — the comparisons would almost never occur, since nearly
every change made to improve the process touches those instructions, and adding the script to that
list would end the series of the cost as well. For the gate times, a mark on each run of how many
directories ran at once, which would split the runs by that mark and not by a change of a script —
it changes the test runner, the script that records the times, the tables of the gate times and of
WAY-350 and the reading of the audit, it leaves the runs made between the move to parallel
directories and this decision mixed with the earlier ones, and the old records would need a reading
for the runs that carry no mark. And no split of the gate times at all, which leaves the times of
the two ways of running the gate mixed for weeks, so that whoever reads the audit must remember it
until the new runs outnumber the old. New columns of context and cache use in the stage report — a
column would change the script that measures the cost and end the series of the cost; a sentence
added to the first paragraph saying that adding columns starts no series — a file of its own avoids
the dispute with no change to that paragraph. For the series of the cost, the rule left as it was,
every change of the form of a stage report, of the list of classes and of the instructions of the
reviewer ending it, with only the file of the reviewer's type added to the changes that split — the
audit still answers unknown for most versions of the process. The rule narrowed by taking the forms
of the reports of the stages out into files of their own, so that a change of them would not touch
the files of the methods of the stages — at most 14 of the 34 splits that 134 merges of the first
parent of the main line gave would go, at the price of rebuilding four files of those methods. For a
cycle that changes a tool that measures, the measures of that tool counted in a new series and the
rest under the version the cycle ran on — one cycle stands in two versions, and the grouping and the
tests of the count grow more complicated. For the tokens written to the cache at each lifetime, the
file of the measures as their carrier into the cost — its figures are for each agent and carry no
model and no stage row, while the share of the cost spent in fix rounds needs the cost of each turn,
and a subagent that the author resumes has several turns, so the file would have to carry turns,
with the windows and the owners of the nested subagents that the script of the stages computes: a
second copy of the logic of the stages, or a file of measures that reads the stage report; it also
makes a second script that measures the cost, so that a change of the script of the measures would
end the comparison of the cost, which this decision forbids, and, were it wrong, the cost of a turn
would be wrong or unknown for the cycles that matter and the series of the cost would split at the
wrong changes. For the same tokens, a second table or section of the stage report keyed by stage and
model — the audit would join two tables by a key, a row in one and not in the other becomes a new
refusal, the heading, the table and its columns are three more fields of a reading that WAY-344
checks, and nothing is gained over columns in the table whose rows already are the stage and the
model; were it wrong, a cycle whose two tables disagree would cost unknown and the join would be a
place for a wrong figure. For the bytes of the decision log and of the index of decisions, a measure
made once by a separate agent outside the cycle, before a change of the rule of reading and again a
few cycles after it — the second half needs a task of its own with a reminder, and nothing of it
stays in the process. For the cycles of two products, every series split by repository, the count of
remarks included — many series of the count of remarks hold one cycle, and a split adds nothing to
them; the measures of context and cache use left common to the products — their joint median lies
between the two and moves with every cycle; a run of the count of its own for each product, each
with a file of locations of its own — the problems of the register that come from the other product
would stand as cycles not read, and two more runs would come each night.

### WAY-350 — Which runs of the gate does the audit compare between versions of the process?

The script that runs the gate records, at each run, how many other gate runs by the script were going
at the same time on the machine, from a registry that the script keeps in the user's own directory,
outside every repository: an empty file for each run, made when the run starts and marked as ended
when it ends, a run that has not ended counting for at most six hours, an ended one kept for a day
and a file whose times cannot be, such as an end in the far future, deleted and counted for
nothing. The audit compares the times of the gate between versions of the process — the median of each
version and whether it falls against the previous version of the same series — only over the runs
that passed and during which no other such run was going, and shows the other runs apart.

- **Scope:** process-audit, task-cycle
- **Based on:** none
- **Relations:** none
- **Verification:** an agent compares a change with the decision:
  - complies: the median of a version is taken over its runs that passed with no other run
    alongside, and the runs with company, the runs that failed and the runs whose exit code is
    unknown are listed apart; a version in which every run had company or failed gets no median and
    no comparison, and its runs are listed apart;
  - violates: the median is taken over all runs; the shortest run of each version stands for it; the
    count of other runs is taken for the load of the machine as a whole; a run that failed enters
    the median.
- **Origin:** none

*Rationale:* the same run of a product's gate has lasted 15 to 16 minutes on a free machine and 23
to 40 minutes beside several sessions, so a median over all runs says mostly how loaded the machine
was; the durations are this product's own measurement, and their record is not open to a reader of
this repository. A run that failed says how soon it failed, not how long the gate takes, and one
such run alone on the machine would pull a median down and make a version look faster than it is.
The count of other runs shows only the runs by the script: a load of another kind is not seen, and a
version in which every gate had company or failed gets no comparison.
*Rejected:* the runs that failed taken into the median — a run that stops early has a short time
and makes the version look faster; the shortest run of each version — a version with more cycles has
more chances of a fast run and looks better, and one lucky run sets the result; the median of all
runs, as for the other measures — at today's spread the comparison says mostly how loaded the
machine was.

### WAY-404 — Who marks a contradiction with the settlements, and where does the audit of the process read it from?

A reviewer of a code review marks each blocking finding as a contradiction with the settlements or
as none, and the mark is the reviewer's own. A finding is a contradiction where it says that the
change does something against an entry of the foundation, one the change itself writes included, or
against a settlement of the task document — an answer under its *Questions to settle*, a row of its
*Settlements to record* or a decision of its *Decisions in play* — and a point of *To do* left undone
is none. The cycle writes the mark into the sub-item of the round in the
record's item *Review rounds*,
and the audit of the process takes from that mark, with the marker of a discarded attempt (WAY-405),
and never from the text of a reviewer's remarks, whether a contradiction with the settlements came
out only after the code was written.

The round of the review of a spec — the fix of a spec whose review failed and the review of that
fix — stands in the item *Review rounds* as a sub-item that opens with the word `spec` and names the
findings file of that review, with no mark of a contradiction with the settlements. Among the
rounds, the audit of the process reads for its answer whether a contradiction with the settlements
came out only after the code was written those held after the code alone, so that the round of a
spec stays out of that answer.

- **Scope:** process-audit, task-cycle
- **Based on:** none
- **Relations:** derives from WAY-135 · derives from WAY-339
- **Verification:** tests: that the count answers whether a contradiction with the settlements came
  out only after the code was written from the mark of the sub-items of the item *Review rounds* and the
  marker of the item *Discarded attempt*: yes where a sub-item of the item
  *Review rounds* carries the
  mark of a contradiction, that item being held once and in its form (no
  sub-item in none of its forms, no
  findings file named twice, nothing beside its colon), or the record holds the item *Discarded
  attempt* once and it gives the marker `open design choice`, so that each yes stands over the
  unknown that the other item gives and over that of an unmarked round, while a *Review rounds*
  that is not read gives no yes, nor does a doubled *Discarded attempt*, no where every sub-item of
  a code review's round carries the mark of none and the item reads `none` or gives only the markers
  `reserved choice` and `size`, unknown where a sub-item of a code review's round carries no mark, or
  an item is missing, doubled or not read, and no yes stands, and from no text of a record, and that
  a sub-item that opens with the word `spec` and names a findings file, with no mark, is a fix round
  whose file is counted and stays out of the answer, and that one that carries a mark is in no form.
- **Origin:** none

*Rationale:* the reviewer has read the entries of the foundation and the task document to find the
finding, so the mark costs it a line, while the leader of the cycle would have to reach the sources
to judge it at second hand, at the dearest place of the cycle. The answer to the question exists to
say whether a spec written before the code would have caught the contradiction (WAY-135): a spec
designs entries and settles what the task leaves open, so a mismatch with an entry or with a
settlement of the task is its business, and a point of *To do* that the executor left undone is
unfinished work that no spec would have caught, which would turn a yes into a measure of something
other than the spec. The price: the mark is a judgment, and the judgments of reviewers differ from one
cycle to the next; a round written before the mark gives the audit nothing to read; a change of the
instructions of the reviewer begins a new series of the count of remarks (WAY-339). The round of a
spec is a fix round of the cost of a cycle (WAY-337), so it stands in the item with the findings
file that the messages of its fix and of its review name; it holds no mark, since what it finds came
out before the code, and a mark that read none there would mean "not after the code" while in every
other round it means "no contradiction".
*Rejected:* the round of a spec kept out of the item *Review rounds*, the cost of fix rounds counted
over the rounds of code reviews alone — the audit would not see the cost of fixing a spec and would
not even say that it does not measure it; the round of a spec written as the round of a code review,
always with the mark of none — one field with two meanings, "not after the code" in that round and
"no contradiction" in the others; a form of its own for each round, naming the report of its fix —
the agent of a fix writes that report and is not given it, so the share of the cost in fix rounds
stays unknown, and the round of a spec written in it would falsify the answer;
the leader of the cycle marking the round when it writes the
sub-item — it judges at second
hand, with no reading of the foundation like the reviewer's, and a remark that a task's answer is not
kept makes it reach for the sources, which adds context at the dearest place of the cycle; only an
entry of the foundation counting as a contradiction — the answer would miss the mismatches with the
settlements of the task, which a spec before the code would also have caught; every blocking finding
of an unmet requirement counting, a point of *To do* left undone included — the answer would count
the unfinished work of the executor, which no spec would have caught, and a yes would say nothing of
the spec.

### WAY-405 — How does the audit of the process read the reason of a discarded attempt?

The reason of a discarded attempt stands at the start of the record's item *Discarded attempt* as
`reason: ` and one of three markers in backticks — `open design choice`, `reserved choice` or `size`
— or, where the cycle discarded more than one attempt, at the start of each sub-item under the item,
one sub-item for each attempt; the item reads `none` where no attempt was discarded. The audit of
the process takes from this item, for its answer whether a contradiction with the settlements came
out only after the code was written, the markers alone and never the text of the item, so that an
item that reads neither `none` nor a marker, written in any earlier form, gives the answer unknown.

Where the lines under the item are not sub-items at one indent alone — the first line a sub-item at
that indent and no plain line at that indent or less — or text stands beside the colon, the whole is
read as the text of one attempt, and gives the answer unknown unless it reads `none` or opens with
`reason: ` and one marker and holds no second `reason: ` followed by a backtick (WAY-404); its later
lines are details of that attempt, read for such a second `reason: ` alone, whatever word stands
after the backtick, so that a second attempt written in them with no backtick after the `reason: `
or with its reason in other words is not read. Where the lines are sub-items at one indent alone and
nothing stands beside the colon, a sub-item that opens with no marker gives the answer unknown
unless another sub-item gives yes, and only the first line of each sub-item is read, so that a
marker in a line deeper than the sub-item, or in a sub-item under it, is a detail and is not read.
The item reads down to the next line at the left margin: a line written there, a continuation of a
sub-item included, is no part of the item and is not read.

- **Scope:** process-audit, task-cycle
- **Based on:** none
- **Relations:** derives from WAY-135 · derives from WAY-404
- **Verification:** tests: that the count reads the reason of a discarded attempt from the marker at
  the start of the item, or of each sub-item under it, and from nothing else:
  a text that names an open
  design choice, a reserved choice or a size in other words, or denies one, gives unknown, and an
  item of several sub-items gives yes where any of them has the marker `open design choice`; and that an
  item whose lines under it are not sub-items at one indent alone, or with text beside its colon, is
  read as the text of one attempt, which gives no attempt where it reads `none`, unknown where it
  holds a second `reason: ` followed by a backtick, a word that is no marker included, or opens with
  no marker, and gives its reason where it opens with one marker and holds no such second one, its
  later lines possibly a list of details, read for that second `reason: ` alone; that
  in a list of sub-items a sub-item with no marker gives unknown and only the
  first line of each sub-item
  is read; and that a line at the left margin ends the item.
- **Origin:** none

*Rationale:* a reading of the words of free text can never list every way to deny or to name a
choice, so each unforeseen wording gives a yes the reading cannot tell from a true one, and the
answer to the question is the one on which the human weighs whether a cycle needed a spec; a marker
the agent that discards the attempt writes in a fixed place leaves nothing to infer. The price: the
leader of the cycle writes one more phrase, and a record written before the markers has an item the
audit reads as unknown.
*Rejected:* a wider detection of denials, with the denial after the phrase, farther than four words
or governing a list after commas giving unknown — it changes only the script, but the next
unforeseen wording gives a false yes again, and the answer stays an inference from text that the
rounds are not read by; leaving the reading as it is and adding a test that keeps the present
behaviour as a known limit — the cheapest way, but the first discarded cycle described by such a
sentence gives the false yes on which the human weighs whether the cycle needed a spec.

### WAY-416 — What does the command that counts the audit do when a file it reads lacks a field it needs?

For the command that counts the audit this decision prevails over WAY-344 in the cases that its
sentences give, and in every other case WAY-344 binds that command. The command that counts the
audit, in a file of a cycle's record that it reads from git history, gives the values that need a
missing field as unknown, writes its result and ends with exit code 1 and a line `Error:` that names
the file and the field — a field that an earlier form of the file never had being no missing field
where the command reads the file as that form, which it does for a stage report that has no heading
of its detailed section and holds a table of tokens by model, for one that has neither of its two
time lines, and for one whose detailed section has no column *Files named*, and which gives the
values that need that field as unknown, with no line `Error:` and no change of the exit code; a file
of a tool that the cycle's own change changed is not read for that cycle (WAY-339), so none of its
fields is missing and it gives no line `Error:`. The command that counts the audit, where a table of
weights or a table of the costs of an occurrence in the register of problems lacks one of its
levels, writes its result, gives the values that depend on the table as unknown and ends with exit
code 1 and a line `Error:` that names the missing level.

Where a stage report has neither of the two columns of the cache writes in its detailed section,
that command reads the report as an earlier form too, with no line `Error:`, giving the cost with
the writes standing inside *Input* and priced as input, an approximation, and no value unknown for
the missing columns, while a stage report that has one of the two columns and not the other has a
missing field, with the line `Error:`. Where the command that counts the audit reads a cycle's
record that lacks a line or an item it reads of it — the line `Process pin` or `Target branch and
base`, or the item `Process remarks on the-way`, `Discarded attempt`, `Review rounds`, `Plan` or
`Slices returned too large` — the record is of an earlier form and no field is missing: the command
gives the values that need it as unknown, with a reason that names the line or the item, no line
`Error:` and no change of the exit code. Where the locations file has no key `repository` under
`the-way`, no field is missing and that command takes the checkout in which its script lies.

The command that counts the audit reads a `gate_times.md` of zero bytes, as a run of the gate
stopped before it wrote a row leaves it, as it reads a copy of a record with no such file: the
values of the runs of the gate are unknown, with a reason that says the file is empty, no field is
missing, and the command gives no line `Error:` and no change of the exit code. A `gate_times.md`
that holds any byte, white space alone included, is no empty file, and one with no table in it has a
missing field.

- **Scope:** process-audit, task-cycle
- **Based on:** none
- **Relations:** narrows WAY-344
- **Verification:** tests: that the command that counts the audit, at a field missing in the file of
  the measures, the file of the gate times or a stage report, gives the values that need it as
  unknown, writes its result and ends with exit code 1 and a line `Error:` that names the file and
  the field; that it reads a stage report of an earlier form, one with no heading of its detailed
  section, with neither time line, with no column *Files named* or with neither column of the cache
  writes, with no line `Error:` and gives the values that need what that form never had as unknown,
  and the cost of a form with no columns of the cache writes with the writes priced as input; that
  it reads a report that has one time line or one of the two cache write columns and not the other
  as a missing field; that it reads a cycle's record that lacks the line `Process pin` or `Target
  branch and base` or an item it reads of it, with no line `Error:` and no change of the exit code,
  and gives the values that need it as unknown with a reason that names the line or the item; that a
  table of weights or of the costs of an occurrence which lacks a level gives the result, unknown
  values and the line `Error:` that names the level; that a locations file with no key `repository`
  under `the-way` gives the checkout in which the script lies and no line `Error:`; that it reads a
  file of the gate times of zero bytes with no line `Error:` and no change of the exit code, and
  gives the values of its runs as unknown with a reason that says the file is empty, while it reads
  one that holds white space or a byte order mark alone as a missing field; and that the file of a
  tool the cycle's own change changed is not read.
- **Origin:** none

*Rationale:* the cases of the command that counts the audit grow with each change to that command,
so they stand in a decision of their own: a change to one of them then changes this entry and leaves
the general rule of WAY-344 as it is. Exit code 2 says the file was not read, apart from the count
of the audit, whose file in the history of git no later change can mend and whose run, at night with
no human present, would otherwise leave the session of the audit with no result at all, the figures
of the register of problems included; the count writes what it could read, leaves unknown what the
file does not give and ends with the error that names the field, so that the error is seen and the
rest of the result is not lost. A field that an earlier form of a file never had is no loss of the
file but the way that form was written, and the count of the audit reads the files of cycles of
every form; read as missing, it would end every count in exit code 1 for as long as such files are
counted, and an exit code that every run gives carries no signal. The record of a cycle is such a
file: a record lacks an item that the template gained after it was written, and it carries no sign
that names its form, so every line and item the count reads of it is read as one an earlier form may
lack. The price: a stage report that has lost its two time lines, its detailed section while a table
of tokens by model remains, the column *Files named* of that section, or the two columns of its
cache writes, is read as the earlier form and gives unknown, or for the cache writes the cost as the
approximation, where the rule alone would give an error. A table of the register of problems that
lacks one of its levels leaves the rest of the register readable, so the count writes what it can
read, gives unknown the values that depend on the table and names the missing level, and one
misspelt level costs the session of the audit those values and not the whole result; a heading or a
table that the register lacks leaves what depends on it unreadable and stays exit code 2. The key
`repository` under `the-way` is the one key of the locations file that the count can do without: the
checkout in which its script lies is the-way's own, so the lack of the key is a choice to read from
it and no field lost. The exception is written for that key alone, since a rule that let a script
read any field that has a default as optional would let the next author call any field optional. A
stage report with neither column of the cache writes was written before the columns existed, and its
cost is the approximation it has always been, so the count reads it as that; a report with one of
the two columns has lost the other, which is the case the rule is for. A run of the gate stopped
before it writes a row can leave a file of the gate times of zero bytes in the record, which no
later change can mend in the history; read as a missing field, it would end every count in exit code
1 for as long as its cycle is counted and drown the errors that name a real loss. A file of white
space alone is no such trace and comes of an edit by hand or of damage, where a loud error is better
than an unknown that nobody looks into. The price: a file of the gate times emptied by damage reads
as one a stopped run left and gives unknown with no error.
*Rejected:* exit code 2 with no result for the count of the audit — the count runs at night with no
human present, so the session of the audit has no result, the numbers of the register of problems
included, until someone mends the script; the exception for the stage report alone, the file of
measures and the file of gate times keeping exit code 2 — a file of either kind from any old cycle
that fits no form stops the whole weekly result; for a table of the register of problems that lacks
a level, exit code 2 with the level named and no result — one misspelt level leaves the session of
the audit without a result until the register is mended; for the key `repository` under `the-way`,
exit code 2 — whoever has no key gets no result of the audit in the morning, and the intended return
to the own checkout is gone; for the same key, a general exception for a field whose absence the
description of a script allows with a default — a door by which the next author can call any field
optional; the cases of the command that counts the audit kept in WAY-344 and divided into paragraphs
only — the entry goes on collecting the cases of that command, and two of its paragraphs would stand
at the limit, so the next change that adds a case rebuilds the entry all the same; a decision for
each case of the command that counts the audit — the cost of the division would be several times as
large, and the cases do not change independently enough of one another to justify it; for an empty
file of the gate times, the script of the gate making the file only after the tests ran as well —
each change of that script begins a new series of the gate times (WAY-339), and a removal of the
file at the end of the run does not happen where the run is stopped; the empty file left a missing
field — the count ends every week in the same exit code 1, which drowns the real errors of reading;
and a file of white space alone read as empty too — no script writes one, so it would come only of
an edit by hand or of damage and would give a silent unknown in place of an error.

### WAY-417 — How are the answers Q1 to Q3 of the audit of the process given for a group of many cycles?

The answer Q1 of the audit, whether a contradiction with the settlements came out only after the
code was written (WAY-404), is given for each group of cycles — the cycles of one version of the
process, the cycles of a whole series, the cycles on one side of a comparison before and after a
change (WAY-339) — as the number of its cycles that answer yes, the number that answer no and the
number that answer unknown, never as one word taken from them. The answer Q2 of such a group is the
answer that the sum of the slices planned and the sum of the slices returned too large over its
cycles whose plans are read give, and the image of a series and each side of a comparison show the
two sums beside it.

The answer Q3, whether the median cost of a group is lower than that of the group it is set against,
and the fall of a mechanism measure or of a gate time, a median lower than that of the group it is
set against, stand only where two groups meet: a version against the previous version of its series,
the cycles after a fix against the cycles before it. The image of a series, which sets no two groups
against each other, gives a measure as its median and the number of its cycles with a known value.

- **Scope:** process-audit
- **Based on:** none
- **Relations:** derives from WAY-339 · derives from WAY-404
- **Verification:** tests: that the answer Q1 of a group of cycles — a version, a whole series, one
  side of a comparison before and after a fix — is the number of its cycles that answer yes, the
  number that answer no and the number that answer unknown, in the row of each version as in the
  image of a series and on each side of a comparison, and no word taken from them; that the answer
  Q2 of a group is the answer that the sums of the slices planned and returned too large over its
  cycles whose plans are read give, with the two sums shown beside it in the image of a series and
  on each side of a comparison; that the answer Q3 and the fall of a mechanism measure or of a gate
  time stand in the row that sets a version against the previous version of its series and in the
  comparison before and after a fix, and that the image of a series carries neither and gives a
  measure as its median and the number of its cycles with a known value.
- **Origin:** none

*Rationale:* a word taken from many cycles reads `yes` as soon as one of them says yes, so in a long
series it reads `yes` almost always and says nothing of the rest; the numbers show the state as it
is, with the cycles that did not answer counted apart and not read as no. A fall and the answer Q3
are a judgment of one group against another, and a group that stands alone has nothing to be judged
against. One form of the answer in every row keeps a result from holding two forms of one answer.
The price: a reader meets three numbers where a word stood, and no verdict at a glance for a group
whose cycles disagree.
*Rejected:* the rules that give an answer for a version applied to the whole group — the answer Q1
of any longer series comes out `yes` almost always, since one cycle is enough, and the answer Q3 of
one group has nothing to be compared with; numbers for the image of a series and for the
comparisons before and after a change alone, with the answer Q1 of the rows of the versions as a
word — two forms of the same answer in one result.

### WAY-421 — What does a task cycle do about a check before the merge that runs long?

Where a run of the gate, a check of CI that has started or a check command of the cycle lasts longer
than 15 minutes, one slowed by other runs beside it included, or is stopped unfinished after 30
minutes, the description of the request shows it to the human with a proposal of a task that speeds
it up, which says which check is long and whether it can run in parallel, or with one line that
points to an open task of the backlog that already speeds it up. The cycle watches this itself, and
the testing guidelines of a product hold no rule of it.

The proposal stands in the section for the human's decisions as an item of *Fix or let through*, and
the line that points to an open task stands in *How to merge* and asks nothing, save where the
section for the human's decisions already puts the check before the human as one that did not run,
whose item then carries the proposal or the line.

A line of the backlog, open as the rules of the task place say, counts as a task that already speeds
a check up where what it sets out to do is shorten the time of that check, judged from its name and,
where the name leaves it open, from the description it links, with no fixed mark asked of its name.
Where the cycle cannot tell, the request proposes the task and names the line as one that may already
cover the check.

- **Scope:** task-cycle, product-guidelines
- **Based on:** github-check-run-times
- **Relations:** derives from WAY-107 · derives from WAY-160 · derives from WAY-255 · derives from
  WAY-287
- **Verification:** an agent compares a change, the cycle and its request with the decision:
  - complies: a request whose CI run holds a check that ran 22 minutes after it started proposes,
    under *Fix or let through*, a task that names the check and says whether it can run in parallel;
    a run of the gate of 19 minutes beside two other runs of it is shown all the same, with the two
    runs given; a check that waited 25 minutes in a queue and then ran 5 raises nothing; a
    measurement an agent stopped after 30 minutes stands once, as a check that did not run, with the
    proposal; where an open task of the backlog already shortens the check, one line in *How to
    merge* points to it, asks nothing and no task is proposed; where the backlog cannot be read, the
    request proposes the task and says that the backlog was not checked; a line that sets out to run
    a measurement on several cores, written in the human's own words, is taken for the open task
    that speeds that measurement up; where the cycle cannot tell whether a line covers a check, the
    request proposes the task and names the line;
  - violates: a request says nothing of a check of 20 minutes because other runs slowed it; the time
    a check spent in a queue counts toward its 15 minutes; the request proposes a new task while an
    open one speeds the check up; the line that points to an open task stands under *Fix or let
    through* with a question; a stopped command stands both as a check that did not run and as an
    item of its own; the template of the testing guidelines gets a field for how long a check may
    last before a merge; a line counts as the open task only where its name holds a fixed phrase;
    the request points to a task that makes the check longer in place of proposing one.
- **Origin:** none

*Rationale:* every request waits for the checks before its merge, and a check that grows long does
so with nothing that shows it, so a product learns of it late, often only when a change is to
lengthen it or when it is cut off and counts as a check that did not run. Watching at every cycle
finds it in every product and asks no product to fill in a rule, where a rule written once is often
written before anything has grown long. The alarm comes at half the time after which a command of an
agent is stopped, so that the human learns of the check well before its result is lost. A run slowed
by other runs counts, since that is the time the human waits, and the single line where a task
already stands holds the repetition down. That line asks nothing, so it stands with how to merge,
and the section for the human's decisions can still say that nothing waits for a yes. The time in a
queue or while the host of CI fails is no property of the check, so only the time after a check
starts counts. The proposal says whether the check can run in parallel, since that is where a
shorter wait is first looked for. A task is known from what its line sets out to do, so that one a
human wrote in their own words counts, and doubt goes to a proposal, since a second proposal costs
the human a glance while a wrong pointer silences the alarm. The price: a check that is long only on
a loaded machine is shown at request after request until a task stands for it, and whether an open
task speeds a check up rests on the judgment of the agent that reads the backlog.
*Rejected:* changing nothing — it costs nothing now, but each product finds the problem on its own,
and a check longer than 30 minutes drops out as unchecked, so the problem goes on growing unseen; a
rule in the template of the testing guidelines about the gate alone, how long a full run may last
and what runs in parallel, with the review of the guidelines asking for it — one more rule in every
product, and it does not reach a check outside the gate, such as a measurement a decision asks for
before a merge; a rule in that template about every long check required before a merge, with a
ceiling under 30 minutes and the way to run it in parallel — each product fills in the rule also
where it has no long check, a tool that is no test lands in the testing guidelines, and the rule is
written once, often before anything grows long; counting only a run with no other run beside it, as
the audit compares the runs of the gate (WAY-350) — fewer alarms, but it misses the case in which
the human waits longest; no alarm for a check of CI that has no result, which then stands only as
one that did not run — it misses the very check that runs long; a stopped command shown twice, as a
check that did not run and as an alarm — the human gets the same question twice.

### WAY-435 — Which activities of the task cycle does the audit of the process propose to remove?

At each run the audit of the process proposes to the human at most three activities of the task cycle
for removal, an activity being one thing that the-way tells agents to do in every cycle or in every
one where its condition holds. It proposes only an activity that itself leaves a result in the
cycle's record, and only where the return of the error that the activity guards against would show
elsewhere.

The audit reads what an activity gave from the records of cycles and from the register of problems.
The cycle records nothing new for this, and the script that counts the audit does not count it.

- **Scope:** process-audit, task-cycle
- **Based on:** none
- **Relations:** derives from WAY-330
- **Verification:** an agent compares a change with the decision:
  - complies: the session of the audit proposes to remove a check that found nothing in its last
    runs and whose error the review of the change would show, and names the cycles it read this from;
    the session proposes nothing, since no activity fits;
  - violates: the session proposes to remove a safeguard whose error would return with no sign; a
    change adds to the cycle's record a field that only says what an activity gave, or adds to the
    count of the audit a table of activities.
- **Origin:** none

*Rationale:* each activity entered the cycle for a reason, and agents pay for its description and its
steps in every task. A process that only adds activities grows until a large project cuts it. A long
time without a find does not prove that an activity is needless, since it may be what keeps the error
away. An activity whose error would show elsewhere can be removed and the mistake noticed. The price:
an agent counts from free text and can count wrongly, and an activity whose error would return
silently stays even where it never found anything.
*Rejected:* a proposal for every activity with no result, with only its risk described - the human
gets questions that the data cannot settle; a table of activities in the script that counts the
audit - new code and tests, and many values would come out unknown, since the fields hold free text;
it comes back if counting from the text proves unreliable; the result of each activity written by
the cycle in a fixed form - it adds an activity to every cycle, the thing the proposals are to
reduce.

### WAY-436 — Which series and comparisons of the count does the session of the audit show?

The session of the audit shows each series that holds a cycle or a comparison before and after a fix
which the count of the earlier audit lacks, and each such comparison. It names the other series in
one sentence.

- **Scope:** process-audit
- **Based on:** none
- **Relations:** derives from WAY-339
- **Verification:** an agent compares a change with the decision:
  - complies: the count gives every series, and the session shows the two that hold a cycle the
    earlier count lacks and names the rest in one sentence; an issue was fixed before the earlier
    audit, its comparison first stands in the new count, and the session shows it;
  - violates: the session goes through every series of the count, those with nothing new included; the
    count leaves out a series because it holds nothing new; the session passes over a new comparison
    because its issue was fixed before the earlier audit or its series got no cycle.
- **Origin:** none

*Rationale:* the series grow in number with each change that begins one, and the session cannot read
them all. A comparison stands in the count only once cycles stand on both sides of the fix, which can
be long after the fix. A session that passed over it would give no sign of that, so one measure of
what is new holds for cycles and comparisons. The price: the session searches the comparisons of
every series, and one that the earlier count already held is not shown again when later cycles change
its figures.
*Rejected:* the comparison only for an issue fixed since the earlier audit - one that first appears
later is passed over with no sign, and that it is rare does not excuse it; reading the count by its sections with every series still shown - the matter of the
versions would still take too much of the count to read; a smaller result of the count - a change of
code and tests of its own, while the size does no harm to a session that reads selectively.

