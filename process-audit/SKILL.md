---
name: audit-process
description: Use when the weekly audit of the process has to be led with the human - the weekly task of the backlog starts it, or the human asks for it - reading the latest result of the counting command and the records of the cycles, putting before the human what came back after a fix, what still waits, what is new in the versions of the process and which activities of the cycle could be removed, and writing the audit's result into the user's place outside every repository.
---

# Audit the process

Leads the weekly audit of the process with a human, in one session of its own, apart from any
weekly review. A session of its own keeps the audit from sharing the time and the subject of the
weekly review, and a count made on the night before leaves its result ready when the session begins.
It reads the latest result of the counting command, `audit_count.py` beside this file, and the
records of the cycles. It puts before the human the matters to weigh, among them the activities of
the cycle that could be removed. It writes down what the human decided to weigh, what the human
decided to change and what the human set aside. It changes nothing in any repository; in the
register of problems it changes nothing but the list of classes, which it widens on the human's yes
(step 3). A matter the human takes into work becomes a task through the human's own backlog, not
through this session.

This skill lives in `process-audit/` of the-way. In the-way itself, the-way is the checkout or
worktree the session works in, the directory `git rev-parse --show-toplevel` prints in the session's
working directory; in a product, it is the product's pinned `.the-way`. Every path below that starts
with `process-audit/` starts at that root, and the command runs from there.

## What the audit rests on

- **The register of problems.** The user's own tool fills it, from the template
  `process-audit/problem_register.md`, which the user copies to a place of their own and adapts to
  their needs. The audit gives no problem a class, a weight or a cost of an occurrence itself and
  reads the register that a key of the locations file names (WAY-330).
- **The counting.** `python -B process-audit/audit_count.py` asks nothing and reads nothing from
  stdin, so a system scheduler can start it with no one present. It runs on the night from Friday to
  Saturday, and the session finds its result ready.
- **The weekly task.** A task the human keeps in the backlog, once a week, starts the session.
- Setting up the scheduler and adding the weekly task are human actions (WAY-140). Where either is
  missing, say so to the human and do neither.

## Rules of working

These hold at every step.

- **How often an issue comes back is material, never a priority**. An issue is the one
  matter that like problems of several cycles make. Give no issue a priority, an order of urgency or
  a recommended rank from how often it returned or how long it has waited, and list issues in the
  order the count gives, which is the register's. The human weighs what a return costs and what its
  fix costs.
- **The cost of an occurrence is material, never a priority**. It is the level,
  on the five of the register's table *Costs of an occurrence*, that one occurrence of a problem
  cost: `nothing`, `steps`, `stage`, `round` or `human`, each dearer than the one before. It is no
  cost of a cycle, which *Cost* gives in money, and no weight, which says how far a problem
  endangered the change. Show it beside an issue and leave it to the human to set it against what
  the issue's returns number and what its fix costs. Give no issue a priority, an order or a rank
  from it, and add the levels into no score.
- **Measures are compared inside a series only** (WAY-339). The versions of the process are cut into
  two kinds of series. A series of the cost, which holds the median cost and the answer Q3, begins
  at a new price list or at a change of `task-cycle/cycle_stages.py` or of the module
  `task-cycle/stage_transcripts.py` that it imports, the two files of the script that measures the
  cost, and at no other change. A series of the count of remarks, which holds the answers Q1 and Q2,
  begins wherever a series of the cost begins, and also at a date of *Added* or *Withdrawn* in the
  register's list of classes, and at any change of the files of the-way under `task-cycle/change`,
  `task-cycle/plan`, `task-cycle/review` and `task-cycle/spec`, and of
  `task-cycle/agent-types/the-way-stage.md`, whose text the reviewer receives as its instruction,
  whatever the change, so that it compares less and never across a change WAY-339 names. The
  comparison before and after a fix (step 3, point 4) lies inside one series, so for the count of
  remarks, whose series begins anew at every change of those files and at every such date, it
  works only for a fix outside those files and dates, while for the cost it works widely, since its
  series begins only at a new price list or a change of the script that measures the cost. The
  mechanism measures (the numbers of how each cycle's agents use context and the prompt cache, from
  the cycle's `mechanism_measures.md`) and the gate times (the time of each run of the product's
  gate, from `gate_times.md`) have series of their own (WAY-350): a new series of the mechanism
  measures begins only at a change of `task-cycle/cycle_measures.py`, and a new series of the gate
  times only at a change of `task-cycle/gate_times.py` or of `gate/run_tests.py`, the test runner
  whose output gives the time of each directory (WAY-339). The reason of a new series names the
  file or files that changed. A change of the instructions of the cycle, of the reviewer or of the
  author starts none of the mechanism measures or the gate times, and neither does a new price list.
  Set no number of one series beside a number of another, no number of the cost beside a number of
  the count of remarks, no number of the measures or the gate times beside a number of the cost, and
  no week's count beside the week before; a version of the process is judged by the cycles that ran
  on it.
- **No frozen earlier tasks are replayed on an old and a new version**. Where the human asks for
  such a comparison, say that the audit holds no such set and judges a version by its own cycles.
  Cycles run on every version in any case and each record names its version, so the audit has
  material about every version without a cycle made only to measure, and a replay would cost a
  cycle for each task and each version.
- **Whether a fix works is read from the version, never from the date**: the count sets the
  problems of the cycles whose version of the-way holds the fix apart from those of the cycles whose
  version lacks it. Do not set problems before a fix's date against problems after it. A cycle's
  record names the version of the-way the cycle ran on, so a cycle made after the date of a fix can
  still run on a version without it.
- **`unknown` stays `unknown`, and `at least n` stays `at least n`.** Do not read either as zero or
  as `n`, and do not fill a value from another source. A `—` in *Days waiting* means the issue has no
  problem yet.
- **The results lie outside every repository**. Write the audit's result nowhere else, and
  write no path a key of the locations file holds, nor its content, into a file of a repository
  or a report: name the key (WAY-320). The repository of the-way is public, and the results carry
  the names of products and the content of remarks from their cycles, which the history of a
  repository keeps after a later change removes them.

## 1. Find the places

Read `project-level/backlog_place.md`, the section "Resolve a key of the locations file", and
resolve in `~/.the-way/locations.json` the keys the counting needs:

- under `the-way`: `problem_register`, the file of the register, and `audit_results`, the directory
  where the results lie;
- under the key of each product whose cycles the audit reads: `repository`, the path of that
  product's checkout. Under `the-way` the key `repository` is the checkout of the-way, which holds
  the-way's own cycles and the history the process versions are read from.

Where the file, a key or the path a key holds is missing, ask the human where the place
is, in one question of decision, as "How a skill asks" gives it (WAY-113). The ways are usually to
name the place, to create it, or, for the register, to copy the template to a place the human names.
Offer to add the key to the file, create the file or the repository key where
they are missing, and write
only on the human's yes.

## 2. Get the latest count

List the `audit_results` directory. It holds `count-<YYYY-MM-DD>.md`, one for each run, the day being
the day of the run in UTC; `count-latest.md`, a copy of the newest; and the notes
`audit-<YYYY-MM-DD>.md` of earlier sessions.

A newest count dated before the Friday of the last night from Friday to Saturday means no scheduler
started the counting (a run of that night is dated that Friday or the Saturday, as the clock of the
scheduler and UTC fall). Tell the human, and offer to run it now. The command writes the two count files into the
`audit_results` directory, replacing those of the same day, so run it on the human's yes:

```
python -B process-audit/audit_count.py [--locations FILE] [--repository KEY ...] [--prices FILE] [--today YYYY-MM-DD]
```

Without options it reads `~/.the-way/locations.json` and every repository key that holds a key
`repository`; `--repository KEY`, repeated, names the repositories to read; `--prices` names another
price list than `process-audit/price_list.md`; `--today` is the day of the run, which the days of
waiting count to. Its exit code says:

- `0`: the result is written;
- `1`: the result is written, but a repository could not be read, a table of the register is
  refused as a whole, or a cycle's copy lacks a field its files need. The `Error:` lines on stderr
  and the result's sections *Repositories* and *Unknown values* name which. A copy's missing field
  gives one `Error:` line that names the repository, the cycle's folder, the file of the copy
  (`stages.md`, `mechanism_measures.md` or `gate_times.md`) and the field it lacks; *Unknown values*
  names the same file and field beside the values it leaves unknown. Put it before the human at
  step 3 as the first matter. A `gate_times.md` of zero bytes, as a run of the gate stopped before
  it wrote a row leaves it, lacks no field: it gives no `Error:` line and does not make the exit
  code `1`, and *Unknown values* says beside the runs of its gate that the file is empty; one that
  holds any byte, white space alone included, and no table is a missing field;
- `2`: an `Error:` line on stderr and nothing written; the line names the file, key or
  argument that is missing or wrong, never a path. A register that lacks a heading, a table or a
  column the count needs, such as a register kept in an earlier form of the template, ends here with
  the line naming each field missing: it is for the user's own tool to bring the register to the
  template's form, and the session changes nothing in it but a class on the human's yes. Ask the
  human as in step 1, or what to correct, and run again once it is.

Then list the headings of `count-latest.md`. For each matter of step 3 read only the sections that
its point names.

A cycle, or a comparison before and after a fix, is new where the earlier count lacks it. The earlier
count is the one that the newest note of an earlier day rests on. Look for a cycle by its *Record*.
Look for a comparison by its *Issue* and its *Fix* in the series of the same kind that begins at the
same version, and by its *Repository* too where the tables of both counts have that column. Where
there is no earlier note, every cycle and every comparison is new.

## 3. Put the matters before the human

The count has the sections *Repositories*, *Cycles*, *Cost*, *Mechanism measures*, *Gate runs*,
*Process versions*, *Measure versions*, *Problems by cycle*, *Fixed issues*, *Open issues*, *Dropped
issues*, *Cost of an occurrence by issue* and *Unknown values*. *Mechanism measures* gives each
cycle's values of how its agents use context and the prompt cache, and *Gate runs* each run of the
product's gate with its times; both are read from the cycles' records. *Measure versions* gives
their medians per version of the process and whether each falls against the version before, series
by series. Read the newest earlier note `audit-<YYYY-MM-DD>.md`, if there is one, to see which
matters the human weighed, decided on a step or set aside. Say so beside a matter that comes again.
Point 5 reads every earlier note.

Take the matters one at a time, in this order, and wait for the human's word on each before the
next. Show each matter of points 1-4 as the rows of the count quoted word for word with the header
row of their table, then what follows from them and what does not, then the question that the rows
shown answer. Point 5 says how to show an activity. In points 1-4, before the question, name from
the rows what they show as broken or out of date and a step can change - a repository on an old
version of the process, a count that did not succeed, an issue with no task - and put each such
thing as a question of decision, as "How a skill asks" gives it (WAY-113). When every matter that
will carry a recommendation is prepared, and before you show the first, send them all to one fresh
critic in the background, as `critique` gives it for a set. Give the critic each recommended step
with the rows or the lines of the records it rests on, and this skill's rules on what a
recommendation rests on. Do not give it the task a step may join. Check at the source each claim of
the critic that would change a recommendation, give each recommendation as it stands after that, and
say beside it in one sentence what the critique changed. A recommendation takes no reason from the
critic that this skill forbids it to rest on. In points 1-4 the recommendation rests on what the
rows show as broken, never on how often the issue came back, how long it has waited or the level of
the cost of an occurrence; the rules of working on those two stand as they are. In point 5 it rests
on the runs of the activity that gave nothing or a false alarm. Where the rows of points 1-4 show
nothing to change, say so in one sentence; the question that the rows answer is then a question of
assessment, open and with no recommendation. A matter ends in one of three outcomes: the human
weighs it further, decides on a step, or sets it aside.

1. **What the count could not read.** The *Repositories* table: any repository read `no`, a shallow
   clone whose history may lack cycles, a repository the human expected that is missing. Then the
   kinds of `unknown` in *Unknown values* and how many cycles each touches, and any *Refused rows*.
   *Unknown values* gives every value the count did not establish as one line for each field and
   reason, with how many values the pair has and its first three examples, and no option of the
   count lists the rest. The full list of a pair's values stands where they are read: the register's
   own values (its refused rows and the problems of a cycle it names) in the register, the cycles'
   values in the copies of their records in git history. The values about an issue or a version
   are made by the count from the register and from those copies, and have no list of their own.
   A row refused for its class is one such line, with the reason `the class is not in the list of
   classes` and its row of *Problems* among the first examples: it is the matter of a class the list
   lacks, below. The user's own tool corrects any other refused row in the register. An archive of
   earlier cycles gives `unknown` often: a record with no item *Process remarks on the-way* gives no
   remarks, and a record that lacks another line or item the count reads of it (the line `Process pin`
   or `Target branch and base`, the item *Discarded attempt*, *Review rounds*, *Plan* or *Slices
   returned too large*) gives `unknown` for the values that need it, with a reason that names it and
   no `Error:` line (WAY-416); a `stages.md` with neither of its two time lines gives no times, and no error, as an
   earlier form does; a `stages.md` with neither the section of tokens by model nor the earlier
   form's table of tokens by model gives no cost, and an earlier form with that table gives the cost
   from it. The forms of `stages.md` the count reads, each with what it lacks (WAY-416):
   (a) the older table of tokens by model, with no detailed section: its cost is given, its cache
   writes priced as input (an approximation), and the share of the cost in fix rounds `unknown`,
   since that table gives no turns;
   (b) the detailed section without the two time lines: the times `unknown`, no error;
   (c) the detailed section without the column *Files named*: the share of the cost in fix rounds
   `unknown`, no error;
   (d) the detailed section without the two columns of the cache writes: its cost is given, the
   writes priced as input (an approximation), and no value `unknown` for that reason;
   (e) the newer form, with all of them.
   A file with one of the two time lines and not the other, or with one of the two columns of the
   cache writes and not the other, is not a form but a missing field: the run ends with exit 1 and
   an `Error:` line that names the field. The share of the cost in fix rounds is `unknown` where the
   record's *Review rounds* is not in the form `task-cycle/record_template.md` gives (the round of a
   spec's review, a sub-item opening with `spec`, is in that form and its findings file counts in the
   share as any fix round's does, WAY-404), and in forms
   (a) and (c), which have no column *Files named*. A copy with no `mechanism_measures.md` or
   `gate_times.md` is an earlier cycle or one whose measuring script failed, and a copy with no
   `gate_times.md` is also a cycle whose final gate ran in CI, which no script of the cycle timed;
   the record's *Verification* says which. A `gate_times.md` of zero bytes is read as a copy with
   none, with the reason that the file is empty: a run of the gate stopped before it wrote a row.
   That is the state of those records, and no defect of the count. The gate times compare only the
   runs on the cycle's own system, which a cycle with its final gate in CI has fewer of or none.
2. **What came back after a fix.** Each issue of *Fixed issues*: its problems in the cycles whose
   *Process pin* holds the fix, apart from those in the cycles whose pin lacks it, and the columns for
   a pin that is unknown or a cycle that is not read. Beside each, quote its row of *Cost of an
   occurrence by issue* with the header row of that table: how many of its problems stand on each
   level of the cost of an occurrence.
3. **What still waits, and for how long.** Each issue of *Open issues*: the cycles its problems came
   back in (the first cycle where a problem stood does not count, so `0` is a problem seen once),
   its problems and its *Days waiting*. Add the issues of *Dropped issues* once,
   as the count gives them, with no waiting. Beside each issue, open or dropped, quote its row of
   *Cost of an occurrence by issue* with the header row of that table.
4. **What each version of the process shows.** Read and show only the series of *Process versions*
   and *Measure versions* that hold a new cycle or a new comparison. A series holds a cycle where it
   has a row for the version that is the cycle's *Process pin*. Find the comparisons of every series
   by a search of both counts for the rows whose *Side* is `before`. Name the other series in one
   sentence (WAY-436). Take the series of *Process versions* one at a time, with the line that says
   why it begins where it does. Read and show three parts of each, in this order: the image of the
   series, its new comparisons, and the rows of the versions that the new cycles ran on. In the count
   these parts stand as follows (WAY-339, WAY-417):
   - *The image* of a series is what its kind carries over all the cycles of the series. A series
     of the cost gives, in a row for each repository that has cycles in the series, the
     repository's cycles, those with a known cost and their median cost at constant prices: the
     audit shows the cost apart for each repository, since the cycles of two products cost so
     differently that a median over both lies between them and moves with one cycle (WAY-339). A
     series of the count of remarks gives, in one row, its cycles, Q1, *Plans read*, the slices
     planned and returned too large and Q2. An image sets no two groups against each other, so it
     holds no Q3 and no fall.
   - *The comparison before and after a fix* stands under the image, for each issue of *Fixed
     issues* that has a fix commit and has cycles on both sides of its fix inside the series, as a
     pair of rows, the issues in the order of the register: the cycles on the versions that lack
     the fix (the side *before*) against the cycles on the versions that hold it (the side
     *after*). The version a cycle ran on decides its side, never its date, and a cycle whose
     version git cannot place stands on neither side; *Unknown values* gives the reason. Each side
     gives what the image gives, and the answer Q3 of a series of the cost stands beside the side
     after alone. A series of the cost gives, for each issue, a pair of rows for each repository
     that has cycles on both sides of the fix inside the series, each side the repository's own
     cycles and Q3 set against that repository's side before, and no pair for a repository with
     cycles on one side only. A series of the count of remarks gives the two sides and no answer of
     its own. A change of the process with no fixed issue in the register gets no comparison, and
     the audit holds none for it.
   - *The rows per version* come last: a series of the cost shows, for each version, a row for
     each repository that has cycles on it, with its median cost at constant prices and its answer
     Q3, set against the row of the same repository of the previous version of its series, and
     `unknown`, with its reason in *Unknown values*, where that version has no cycle of the
     repository or a median is not known; a series of the count of remarks shows Q1 and Q2 of each
     version. The three tables of a series of the cost start with the column *Repository*.

   A number of one kind of series is never set beside a number of the other. The answers are these
   (WAY-417). Q1 of a group of cycles — a version, a whole series, one side of a comparison — is
   the number of its cycles that answer `yes`, the number that answer `no` and the number that
   answer `unknown`, as `yes n · no n · unknown n`; a cycle that did not answer is counted as
   `unknown` and never read as `no`, and no word is taken from the three numbers. Q2 of a group is
   the answer, `yes`, `no` or `unknown`, that the sum of the slices planned and the sum of the
   slices returned too large over the cycles whose plans are read give; the image of a series and
   each side of a comparison show the two sums beside it, and the row of a version shows the
   number of plans read with the answer. Q3 is `yes`, `no` or `unknown` and, with the fall of a
   mechanism measure or of a gate time, stands only where two groups meet: a version against the
   previous version of its series, the cycles after a fix against the cycles before it. Q1 asks whether a contradiction with the settlements came out only
   after the code was written, and the count reads each cycle's own answer from two marks of the
   cycle's record, never from the text of a reviewer's remarks: `yes` where a sub-item of *Review
   rounds*, held once and in its form, says `contradiction yes` or *Discarded attempt*, held once,
   gives the reason `open design choice` (in any of its sub-items, where it holds one for each
   discarded attempt); each `yes` stands over the `unknown` that the other item gives, but a *Review
   rounds* that is not read (doubled, with a sub-item in none of its forms, with a findings file
   named twice or with text beside its colon) gives no `yes` of its own, nor does a doubled
   *Discarded attempt*;
   `no` where every sub-item of *Review rounds* says `contradiction no`, is
   a review that passed with
   no fix, or is the round of a spec's review, which has no mark and is left out of Q1 (WAY-404),
   and *Discarded attempt* reads `none` or gives only the reasons `reserved choice` and
   `size`; `unknown` otherwise: where a sub-item of a code review's round carries no
   mark, where *Review rounds* is
   missing, doubled or in none of its forms, or where *Discarded attempt* is missing, doubled or gives no
   reason (a text or a sub-item with no reason at its start, or a text of one attempt that holds a
   second `reason: ` followed by a backtick), which a record written before those marks stood in the
   template does wherever it holds such a sub-item or such a text. Quote
   the cycles of a version from *Cost*, with their share of the cost in fix rounds, where the human
   wants them. Name together, in one matter, the shown series whose rows give nothing but `unknown`
   (for Q1, a series whose every version reads `yes 0 · no 0 · unknown n`), and the cycles in *No
   version*, with the reasons *Unknown values* gives.
   The shown series of *Measure versions* follow in the same matter, the mechanism
   measures and the gate times each apart, one series at a time, each with the line that says why it
   begins where it does. Each opens with an image, as above: for the mechanism measures, in rows for
   each repository that has cycles in the series, the number of the repository's cycles that give a
   value of each measure and their median, since the audit shows these measures apart for each
   repository as it shows the cost (WAY-339); and for the gate times the runs compared and the runs
   not compared, each with its number and median, for the total of each repository whose runs the
   series holds, named
   `Total time of the run (<repository>)`, and for each directory any run has: the audit shows the
   total apart for each repository, since the runs of two products check other directories and no
   median joins them (WAY-339). The totals stand first, in the order of the repositories' keys, and
   the directories after them, each directory keeping its one row. An image of the gate times of a
   series that holds no run has no row, only the header, and the rows per version, with the reason
   in *Unknown values*, say that no run gave a time. Under it stands,
   where the series has one, the comparison before and after a fix, a pair of rows for each measure
   with *Falls* beside the side after, `yes` where its median is lower than that of the side
   before; for the mechanism measures a repository has its pairs, each side its own cycles, where
   it has cycles on both sides of the fix and a cycle of either side gives a value of any measure,
   and none where it has cycles on one side only; for the gate times the comparison stands where
   runs compared stand on both sides of the total of at least one repository, each side taking
   only the runs compared for its fall; the fall of a repository's total is set against the same
   repository's total of the side before, and is `unknown`, with its reason in *Unknown values*,
   where that side has no run compared. In the rows per version the mechanism measures stand for
   each repository that has cycles on the version, a repository's fall set against its own row of
   the previous version of the series, and `unknown`, with its reason, where that version has no
   cycle of the repository or no value of the measure; the fall of a repository's total of the gate
   is set against the same repository's total of the previous version of the series, and is
   `unknown`, with its reason, where that version has none. The image holds no *Falls*. The three
   tables of a series of the mechanism measures start with the column *Repository*. For each
   series shown, quote the three parts named at the start of this point, each with its table's header
   row, in that order. Say then what follows from them and what does not. Ask then one open question
   that the rows answer, with a recommendation only where the rows show something broken that a step
   can change, as above. The gate times of runs not compared
   (those with another gate beside them or an unknown count, those that failed and those whose exit
   code is unknown) are shown apart as the count shows them, in the image and in the rows alike,
   and are never compared (WAY-350). A repository none of whose cycles on a version gives a value
   of the mechanism measures, and a version no run of which gives a time, has one row with `—` for
   the measure; name such rows together, with the reason *Unknown values* gives, and quote none of
   them one by one. A measure is material and never a priority, as the rules of working say of the
   other numbers.
5. **Which activities of the cycle could be removed.** An activity is one thing that the-way tells
   agents to do in every task cycle, or in every one where its condition holds. Its description in
   the instructions belongs to it, and so does its script where it has one. Propose at most three
   activities for removal (WAY-435). "None" is a full result and asks the human nothing.
   - *What an activity gave.* Read it from the records of the cycles in git history: the file
     `docs/task-cycles/<Folder>/cycle.md` at the last copy that *Cycles* names. Read only the fields
     where the activity leaves its result, such as *Strongest class*, *Review rounds*, *Slices*,
     *Verification*, *Return step* and *Process remarks on the-way*. A run whose result the record
     does not give is not counted. A false alarm is a report of the activity that the record or the
     register of problems shows to be unfounded. Name beside each number the cycles it comes from.
     Give the remarks you read no class, weight or cost of an occurrence (WAY-330).
   - *Which activity to propose.* A candidate is an activity that ran in the new cycles and gave
     nothing or mostly false alarms there. Read then its window, the last 30 runs, in earlier cycles
     too where their version of the-way had the activity. The number 30 is a starting value, assumed
     and not measured. Propose the candidate only where each of these holds:
     - The activity itself leaves its result in the cycle's record.
     - The window is full, and in it the activity gave nothing or mostly false alarms. An older find
       does not rule the candidate out.
     - The return of the error that the activity guards against would show elsewhere: in another
       check, in a review, in the register or to the human. An activity proposed at the same audit is
       no such place, nor is one whose removal the human has accepted. Take the error from the
       decision or from the history of the change that added the activity. An error that would return
       silently, or that you cannot establish, rules the candidate out.
     - The human has neither accepted its removal nor kept it at an earlier audit. One that the human
       kept comes back only where it has changed since, has begun to give false alarms, or the human's
       reason no longer holds.

     Where more than three candidates pass, propose those with the largest description in the
     instructions. Of the rest say only "n more fit".
   - *What came of earlier answers.* Before the proposals, read every earlier note for the activities
     that the human kept or accepted for removal. For each accepted one, check in the instructions
     whether it is gone. Check in the register whether its error came back in the cycles whose version
     of the-way lacks the activity. Tell the human both.
   - *How to show an activity.* Give each an item of its own, and call it an activity, never a
     mechanism. Say how many times it ran and what came of it, once for the new cycles and once for
     the window, and name any older find. Quote the lines of the records that show this. Quote a
     repeated line once, with its cycles. Give the size of the description in KB and of the script in
     lines. Name the error, the place where it would show and what it would cost there, and the
     decision that requires the activity, where one does. End with a question of decision, to remove
     or to keep, that "yes" or "no" answers (WAY-113).
   - *What the audit cannot judge.* End the matter with one sentence that names the activities that
     gave nothing and still dropped out. The reason is that their error would return silently, that it
     cannot be established, or that their window is not full. The sentence is information, neither a
     proposal nor a question.

**A class the list lacks.** Where a row refused for its class, or the human's own reading of a
problem, shows a problem that no class of the register's *Classes* fits, the list widens; the
problem is never given the nearest class instead. Read that row of the register, and put
before the human a new class: its name, lower-case letters, digits and hyphens, the refused row's
class where it is one; what it means; and the day of the session as the date it is added. On the
human's yes, add the row `| <name> | <meaning> | <YYYY-MM-DD> | none |` to *Classes* in the register
that the key `problem_register` names, which lies in the user's place and never in a repository,
and change nothing else of it. Adding a class gives no problem a class (WAY-330): a problem's class
in *Problems* stays the user's tool's to write. The date starts a new series of the count of remarks,
and of neither the cost nor any mechanism measure or gate time (WAY-339), and the next count reads
the class; offer to run the count
again as step 2 gives. Where the human says no, or names a class the list already holds, the
problem's row is a correction for the user's tool.

Where the register itself seems wrong to the human otherwise, such as a problem under another class
or an issue whose fate has changed, the correction is the user's own tool's to make: note it in the
result.

## 4. Write the result

Write the result as `audit-<YYYY-MM-DD>.md`, the day of the session, in the `audit_results`
directory beside the counts. Where a note of that day exists, read it and go on from the matters it
holds. Show the human its text first, and write it on the human's yes. It holds:

- the count it rests on, by its file name, and the repositories it read;
- *Weighed*: each matter the human weighs further - the issue's name, the series and the version's
  commit, or the activity - with the rows or lines quoted as they were shown and the human's words
  about it;
- *Decided*: each matter at which the human decided on a step — the question of decision as it was
  put, the way the human chose and the human's words about it; the step is the human's to take,
  through the backlog, as a matter taken into work is;
- for an activity the human decided to remove, also the file that describes it and the error it
  guarded against;
- *Set aside*: each matter the human set aside, an activity the human keeps included, with the
  human's reason as said, where the human gave one;
- *Not reached*: the matters not yet put before the human, where the session ended early;
- *Classes added*: each class the session added to the register, with its name, meaning and date;
- the corrections of the register the human named.

Where the human ends the session early, write the note with what was decided and the rest under
*Not reached*.
