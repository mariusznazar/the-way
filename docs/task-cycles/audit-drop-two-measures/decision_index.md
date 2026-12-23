# decision_index.py: index of the decisions of the log

Log: foundations/decisions.md
Listed in full: 40. Listed by heading alone: 0.

## Listed in full

### WAY-09 — What may enter the process repository?

On the main branch, this repository holds `foundations/` with the entries of the-way itself, a directory for each part of the process other than `repository`, which the part map of the-way names with its files, the files that configure the whole repository, which its part map gives to the `repository` part, the root agent instruction files, the project skill entry points under `.claude/skills/` and `.agents/skills/`, the copies of the cycle's agent type definitions under `.claude/agents/`, the CI configuration under `.github/workflows/` and the directory `guidelines/` with the guidelines of the-way's own code, tests and prose, which the map gives to `agent-instructions` (WAY-44, WAY-167), a `README.md` that describes the repository and a `LICENSE` that gives the terms on which others may use the-way. A directory reaches the main branch only once it holds what its part requires: an element its template and rules, examples or a pointer to entries of the-way that serve as its examples, and a skill that writes its entries; any other directory what the sentence of its part in the part map names. The entries in `foundations/` are checked by `elements/common/foundation_check.py`.

- **Scope:** decisions, invariants, glossary, part-map, environment-facts, elements-common, relation-model, gate, installation, agent-instructions, instruction-files, repository, project-level, product-guidelines, foundation-review, process-audit, task-cycle

### WAY-113 — How does an agent of the-way ask a human decision?

An agent asks in plain conversation text, with no separate question panel: a question of assessment stays open, and a decision question gives the available ways, the cost of each, a recommendation and the weak point of the way recommended. The cost of a way includes the cost of undoing it later, written as one word where it is nil; the weak point is the strongest argument against the way recommended, anchored in the material where the material gives one, and for a shortcut, where another way would be right were cost no matter, it names that way and says why it is not recommended. After a human choice enters an entry's binding part, the agent asks one question against that choice anchored in the human's words or supplied material, unless the choice ends with the work, or the human took one of the ways offered and the decision question named, anchored in the material, the weak point of that way.

While a project definition or a task document is refined, the technology step included, that question is asked only where the choice contradicts a sentence the human said earlier, which the question quotes, and that holds as well for the entries written during that refinement; in a task's cycle and where an entry is written outside such a refinement it is asked as above, the looser rule holding only before the cycle starts (WAY-315). In the whole refinement of a project definition, its rounds and its step of projected foundation changes, a question may also follow an answer where it takes the move of implication, "you wrote X; from X follows Y — does Y hold?", anchored in a sentence of the human, or asks the reason of a decision that is costly to reverse, where neither the human's words nor the material give it; the refinement of a task keeps the rule above.

The way recommended gives no less than the goal the material sets to the work — a task's goal in a plan, the need in a task document, the goal and the measure of success of a project definition — and where the goal compares the result with a model, no less than the model gives, feature by feature. A way that gives less stands among the ways, with what it lacks of the goal on its own line, and is never recommended; where no way reaches the goal, the question recommends none and says so. An agent that holds the goal not worth its cost asks that as a question of decision of its own — whether to change the goal, also where no way reaches it — settled where the goal stands: a plan with its owner, a project definition by the approval of its readiness (WAY-118), the goal of an independent task with the human in the same refinement, or in its cycle through a blocked draft request (WAY-227).

- **Scope:** decisions, invariants, glossary, part-map, environment-facts, elements-common, project-level, task-cycle, foundation-review, process-audit, product-guidelines

### WAY-120 — How does the-way critique an agent's proposal?

An agent may invoke critique for any proposal without waiting for the human to express doubt; a completed set for collective human review goes through it, and the diff of a change to an invariant test or to the foundation does not (WAY-10). An independent critique gives one fresh agent the full proposal or set, its sources and applicable rules without the author's defense; the author checks each observation and gives one explicit verdict. For a collectively reviewed set the critic checks form, fidelity to source and contradictions across entries before presentation.

The recommendations that the audit of the process puts before the human are a completed set for collective human review, though the human sees them one at a time: once every matter that will carry a recommendation is prepared, one critic reads them all, before the first is shown.

- **Scope:** decisions, invariants, glossary, part-map, environment-facts, elements-common, project-level, product-guidelines, process-audit

### WAY-38 — In what are the scripts of the-way written?

Every script of the-way runs on the version of Python the repository declares, with its standard library alone, and installs nothing. It calls git, the Python interpreter running it, and the commands a product declares in its own repository, reading their output through an adapter for the format. Where a product declares no such command, the script reports what it could not check, never agreement.

A test of a standing check runs the tool that the check pins from the environment that the repository declares.

- **Scope:** elements-common, relation-model, gate, installation, agent-instructions, instruction-files, project-level, task-cycle, process-audit

### WAY-89 — Which version of Python do the scripts of the-way run on, and when does it move?

The scripts of the-way run on Python 3.14, which the repository declares in `.python-version`, and the declared version moves when the version in use leaves bugfix support, never because a newer version comes out.

- **Scope:** elements-common, relation-model, gate, installation, agent-instructions, instruction-files, project-level, task-cycle, repository, process-audit

### WAY-344 — What does a script of the-way do when a file it reads lacks a field it needs?

A script of the-way that reads a file an agent or a human writes checks that the file holds each field the script needs — a field being any named thing the script looks for data by in the file: a section heading, a row label, a table column or a JSON key — and where a field is missing or stands under another name the script ends with an error that names it, never guessing and never reading the absence as an empty value. The rule binds a script that a change adds and, in a script that a change changes, the whole reading of each file whose way of reading the change reworks — every field of that file, no other file and no other part of the script — and a missing field ends the script with exit code 2 and a message that names the file and the field, except that a script whose purpose is to check the form of a file reports a missing field whose presence it checks as a finding of its list, with exit code 1, and except that the command that counts the audit is bound by WAY-416 in the cases that decision gives, where it prevails over this decision.

Where a script whose purpose is to check the form of a file reads a copy of the file from the commit the branch left the main branch from, a field it needs for a comparison and finds missing from that copy is listed by a line `listed:` that names the entry and the field, with no error and no change of the exit code. Each reading of a file that the rule covers has one test that gives the file without one of the fields it needs and asserts the failure that names that field, the review of the change answering for the other fields; the *Scope* names every part of the-way's part map, and a change that adds a part to the part map adds it to this *Scope*.

- **Scope:** decisions, part-map, relation-model, invariants, glossary, environment-facts, elements-common, project-level, task-cycle, foundation-review, gate, repository, agent-instructions, instruction-files, installation, product-guidelines, process-audit

### WAY-355 — Which task fixes a defect found after a merge?

A task fixes a defect found after a merge when it removes a defect against what the task of an earlier merged change, or the foundation, required when that change was merged, or a regression, which is the breaking of something that worked and that the earlier change's task did not tell it to change. A new need, a change of mind, a gap of the earlier task, a thing it did not foresee, and maintenance such as updating a dependency are no such defect.

- **Scope:** project-level, task-cycle, process-audit

### WAY-421 — What does a task cycle do about a check before the merge that runs long?

Where a run of the gate, a check of CI that has started or a check command of the cycle lasts longer than 15 minutes, one slowed by other runs beside it included, or is stopped unfinished after 30 minutes, the description of the request shows it to the human with a proposal of a task that speeds it up, which says which check is long and whether it can run in parallel, or with one line that points to an open task of the backlog that already speeds it up. The cycle watches this itself, and the testing guidelines of a product hold no rule of it.

The proposal stands in the section for the human's decisions as an item of *Fix or let through*, and the line that points to an open task stands in *How to merge* and asks nothing, save where the section for the human's decisions already puts the check before the human as one that did not run, whose item then carries the proposal or the line.

A line of the backlog, open as the rules of the task place say, counts as a task that already speeds a check up where what it sets out to do is shorten the time of that check, judged from its name and, where the name leaves it open, from the description it links, with no fixed mark asked of its name. Where the cycle cannot tell, the request proposes the task and names the line as one that may already cover the check.

- **Scope:** task-cycle, product-guidelines

### WAY-320 — Where does a user keep the places outside every repository that the files of the-way name?

A user's places on their own disk that lie outside every repository, such as the place of a product's tasks and the place of its projects, are kept in one file, `~/.the-way/locations.json`, found at that place for every user and through no environment variable: a JSON object whose keys are repository names, each holding keys by name, such as `tasks`, `projects` and `task-rules`, whose values are paths on the user's disk. No file the repository tracks holds an absolute path, or a note link in a Markdown file, other than the files that the invariant `tracked-file-private-paths` names, which write example paths in order to find or to test them; a file that points to such a place names its key in the locations file. The copy of a task cycle's record and the description of a request are checked for a note link in every file, as WAY-309 gives.

A place that a script of the-way keeps for itself under `~/.the-way/`, such as the register of the runs of the gate, `~/.the-way/gate_runs`, needs no key of the locations file.

- **Scope:** agent-instructions, project-level, foundation-review, product-guidelines, task-cycle, process-audit

### WAY-330 — Where does the audit of the process get the class, weight and cost of an occurrence of each problem, and the tie of a problem to the fix meant to remove it?

The-way gives a template of a register of problems, which holds for each problem the cycle it comes from, its class, its weight, the cost of its occurrence, the issue it belongs to — the one matter that like problems of several cycles make — and that issue's fate, the fix of an implemented issue included. A user's own tool fills the register and the user adapts the template to their own needs; the audit reads the register that a key of the user's locations file names and gives no problem a class, a weight or a cost of an occurrence itself.

- **Scope:** process-audit

### WAY-337 — How is the cost of a cycle measured?

A cycle's cost is two numbers, neither divided by a measure of the size of the task: its cost at constant prices, computed from a price list of models that carries a date, and the share of that cost spent in fix rounds, a fix round being the fix of a review's findings and the review of that fix. A turn of an agent serves a fix round when the message that dispatches or resumes it names the round's findings file by its path in the cycle's `reports/`, which only the messages of that fix and of the review of that fix do, and the cycle's record names each round by that path. The share is `0.0%` only where the record says the cycle had no fix round, and unknown wherever the record and the stages cannot tie each round to the turns that served it.

The record's item *Review rounds* also takes a sub-item for a review that passed with no fix, in a form of its own that opens with the word `review` and holds the result `PASS` and the path of the review's report in `reports/`, with no findings file. Such a sub-item is no fix round for the cost of a cycle and for its share, and the audit of the process reads it as a round with no contradiction with the settlements (WAY-404).

- **Scope:** process-audit, task-cycle

### WAY-339 — When do the measures of the audit stop being comparable?

A new series of the cost of cycles, the two numbers of WAY-337, starts only with a new price list or with a change of the script that measures the cost, `task-cycle/cycle_stages.py` with the module `task-cycle/stage_transcripts.py` that it imports; a new series of the count of remarks starts wherever a series of the cost starts and also with a change of the form of a stage report, of the list of classes or of the instructions of the reviewer. The measures of how a cycle's agents use context and the prompt cache and the times of the gate form series of their own: a new series of those starts only with a change of the script that counts them or of the script that records them, and, for the times of the gate, also with a change of the test runner of the process; no change of the instructions of the cycle, the reviewer's and the author's included, starts one.

The audit compares each measure only within a series of its own kind, and judges a version of the process by the cycles that ran on it, never one week against another; and where a cycle's own change changes a tool that measures — the script that measures the cost, the script that counts the measures of context and cache use, the script that records the gate times or the test runner of the process — the audit gives the measures of that tool for that cycle as unknown, with the reason that the cycle changed the tool that wrote them, and its other measures as they stand under the version it ran on. The count gives each series as an image of all its cycles - what its kind carries, the answer Q3 and the fall standing only where two groups meet (WAY-417) - and, inside it, as a comparison before and after a change: the cycles on the versions that hold the change against those on the versions that lack it, both groups of that series, the version a cycle ran on, never its date, deciding its group; for the times of the gate both take only the runs that WAY-350 compares. That comparison is made for each fixed issue of the register of problems with a fix commit, and for no other change.

Only the cost, the total time of a gate run and the context and cache measures stand apart for each repository wherever shown, so no median or fall of them joins two products' cycles.

The measures of how a cycle's agents use the context and the prompt cache of the model — the number of model calls, the size of each call's context, the tokens written to the cache and the tokens written to it again, and, for each agent of the cycle, the bytes of the decision log and of the index of decisions that entered its context and how many times each entered it — are counted by a script of their own into a file of their own in the cycle's record, and are never columns of the stage report of the cycle's stages, the table of its tokens by model. The one exception is that this report holds, for each stage and model, the tokens written to the cache at each lifetime, as an input of the cost (WAY-337) and not as a measure of cache use: the script that measures the cost counts them, the script of the other measures counts the same tokens for its own file, and neither takes its figures from the file of the other.

- **Scope:** process-audit, task-cycle, gate

### WAY-350 — Which runs of the gate does the audit compare between versions of the process?

The script that runs the gate records, at each run, how many other gate runs by the script were going at the same time on the machine, from a registry that the script keeps in the user's own directory, outside every repository: an empty file for each run, made when the run starts and marked as ended when it ends, a run that has not ended counting for at most six hours, an ended one kept for a day and a file whose times cannot be, such as an end in the far future, deleted and counted for nothing. The audit compares the times of the gate between versions of the process — the median of each version and whether it falls against the previous version of the same series — only over the runs that passed and during which no other such run was going, and shows the other runs apart.

- **Scope:** process-audit, task-cycle

### WAY-404 — Who marks a contradiction with the settlements, and where does the audit of the process read it from?

A reviewer of a code review marks each blocking finding as a contradiction with the settlements or as none, and the mark is the reviewer's own. A finding is a contradiction where it says that the change does something against an entry of the foundation, one the change itself writes included, or against a settlement of the task document — an answer under its *Questions to settle*, a row of its *Settlements to record* or a decision of its *Decisions in play* — and a point of *To do* left undone is none. The cycle writes the mark into the sub-item of the round in the record's item *Review rounds*, and the audit of the process takes from that mark, with the marker of a discarded attempt (WAY-405), and never from the text of a reviewer's remarks, whether a contradiction with the settlements came out only after the code was written.

The round of the review of a spec — the fix of a spec whose review failed and the review of that fix — stands in the item *Review rounds* as a sub-item that opens with the word `spec` and names the findings file of that review, with no mark of a contradiction with the settlements. Among the rounds, the audit of the process reads for its answer whether a contradiction with the settlements came out only after the code was written those held after the code alone, so that the round of a spec stays out of that answer.

- **Scope:** process-audit, task-cycle

### WAY-405 — How does the audit of the process read the reason of a discarded attempt?

The reason of a discarded attempt stands at the start of the record's item *Discarded attempt* as `reason: ` and one of three markers in backticks — `open design choice`, `reserved choice` or `size` — or, where the cycle discarded more than one attempt, at the start of each sub-item under the item, one sub-item for each attempt; the item reads `none` where no attempt was discarded. The audit of the process takes from this item, for its answer whether a contradiction with the settlements came out only after the code was written, the markers alone and never the text of the item, so that an item that reads neither `none` nor a marker, written in any earlier form, gives the answer unknown.

Where the lines under the item are not sub-items at one indent alone — the first line a sub-item at that indent and no plain line at that indent or less — or text stands beside the colon, the whole is read as the text of one attempt, and gives the answer unknown unless it reads `none` or opens with `reason: ` and one marker and holds no second `reason: ` followed by a backtick (WAY-404); its later lines are details of that attempt, read for such a second `reason: ` alone, whatever word stands after the backtick, so that a second attempt written in them with no backtick after the `reason: ` or with its reason in other words is not read. Where the lines are sub-items at one indent alone and nothing stands beside the colon, a sub-item that opens with no marker gives the answer unknown unless another sub-item gives yes, and only the first line of each sub-item is read, so that a marker in a line deeper than the sub-item, or in a sub-item under it, is a detail and is not read. The item reads down to the next line at the left margin: a line written there, a continuation of a sub-item included, is no part of the item and is not read.

- **Scope:** process-audit, task-cycle

### WAY-416 — What does the command that counts the audit do when a file it reads lacks a field it needs?

For the command that counts the audit this decision prevails over WAY-344 in the cases that its sentences give, and in every other case WAY-344 binds that command. The command that counts the audit, in a file of a cycle's record that it reads from git history, gives the values that need a missing field as unknown, writes its result and ends with exit code 1 and a line `Error:` that names the file and the field — a field that an earlier form of the file never had being no missing field where the command reads the file as that form, which it does for a stage report that has no heading of its detailed section and holds a table of tokens by model, for one that has neither of its two time lines, and for one whose detailed section has no column *Files named*, and which gives the values that need that field as unknown, with no line `Error:` and no change of the exit code; a file of a tool that the cycle's own change changed is not read for that cycle (WAY-339), so none of its fields is missing and it gives no line `Error:`. The command that counts the audit, where a table of weights or a table of the costs of an occurrence in the register of problems lacks one of its levels, writes its result, gives the values that depend on the table as unknown and ends with exit code 1 and a line `Error:` that names the missing level.

Where a stage report has neither of the two columns of the cache writes in its detailed section, that command reads the report as an earlier form too, with no line `Error:`, giving the cost with the writes standing inside *Input* and priced as input, an approximation, and no value unknown for the missing columns, while a stage report that has one of the two columns and not the other has a missing field, with the line `Error:`. Where the command that counts the audit reads a cycle's record that lacks a line or an item it reads of it — the line `Process pin` or `Target branch and base`, or the item `Process remarks on the-way`, `Discarded attempt`, `Review rounds`, `Plan` or `Slices returned too large` — the record is of an earlier form and no field is missing: the command gives the values that need it as unknown, with a reason that names the line or the item, no line `Error:` and no change of the exit code. Where the locations file has no key `repository` under `the-way`, no field is missing and that command takes the checkout in which its script lies.

The command that counts the audit reads a `gate_times.md` of zero bytes, as a run of the gate stopped before it wrote a row leaves it, as it reads a copy of a record with no such file: the values of the runs of the gate are unknown, with a reason that says the file is empty, no field is missing, and the command gives no line `Error:` and no change of the exit code. A `gate_times.md` that holds any byte, white space alone included, is no empty file, and one with no table in it has a missing field.

- **Scope:** process-audit, task-cycle

### WAY-417 — How are the answers Q1 to Q3 of the audit of the process given for a group of many cycles?

The answer Q1 of the audit, whether a contradiction with the settlements came out only after the code was written (WAY-404), is given for each group of cycles — the cycles of one version of the process, the cycles of a whole series, the cycles on one side of a comparison before and after a change (WAY-339) — as the number of its cycles that answer yes, the number that answer no and the number that answer unknown, never as one word taken from them. The answer Q2 of such a group is the answer that the sum of the slices planned and the sum of the slices returned too large over its cycles whose plans are read give, and the image of a series and each side of a comparison show the two sums beside it.

The answer Q3, whether the median cost of a group is lower than that of the group it is set against, and the fall of a mechanism measure or of a gate time, a median lower than that of the group it is set against, stand only where two groups meet: a version against the previous version of its series, the cycles after a fix against the cycles before it. The image of a series, which sets no two groups against each other, gives a measure as its median and the number of its cycles with a known value.

- **Scope:** process-audit

### WAY-435 — Which activities of the task cycle does the audit of the process propose to remove?

At each run the audit of the process proposes to the human at most three activities of the task cycle for removal, an activity being one thing that the-way tells agents to do in every cycle or in every one where its condition holds. It proposes only an activity that itself leaves a result in the cycle's record, and only where the return of the error that the activity guards against would show elsewhere.

The audit reads what an activity gave from the records of cycles and from the register of problems. The cycle records nothing new for this, and the script that counts the audit does not count it.

- **Scope:** process-audit, task-cycle

### WAY-436 — Which series and comparisons of the count does the session of the audit show?

The session of the audit shows each series that holds a cycle or a comparison before and after a fix which the count of the earlier audit lacks, and each such comparison. It names the other series in one sentence.

- **Scope:** process-audit

### WAY-379 — Does the-way adopt the template of the coding discipline for its own code?

The-way adopts the template of the coding discipline for the code of each part named in *Scope*: its coding guidelines stand in the file `guidelines/coding.md`, with a file `guidelines/coding-<kind>.md` for each kind of code that has an exemplar, and the rules of the template bind its code through the decisions of this log that adopt them or depart from them. The-way departs from the template only by a decision of this log that gives the reason. The *Scope* names every part of the-way's part map that holds Python code, and a change that gives a part Python code, or adds a part that holds it, adds that part to this decision's *Scope*.

- **Scope:** elements-common, part-map, relation-model, project-level, task-cycle, gate, agent-instructions, instruction-files, installation, process-audit, product-guidelines

### WAY-380 — Which linter checks the-way's code, and which of its rules block a change?

Ruff 0.17.1 checks the code of the parts that WAY-379 names, tests included, with the default set of that version, which the environment fact `ruff-default-rules` gives, with no preview rules and for the target version `py314`. The rules that block a change are the default set less the 18 rules `UP031`, `ISC004`, `PLW1510`, `RUF100`, `FURB167`, `FLY002`, `I001`, `B023`, `UP017`, `SIM117`, `UP012`, `RUF015`, `SIM102`, `C419`, `RUF012`, `SIM114`, `SIM905` and `SIM115`, which stand among the examples of the coding guidelines. A comment in the code that turns a rule off has no effect, a fault of one file is fixed in that file, and turning a rule off for the whole of the-way, or moving a rule between the blocking rules and the examples, is a change of this decision.

- **Scope:** elements-common, part-map, relation-model, project-level, task-cycle, gate, agent-instructions, instruction-files, installation, process-audit, product-guidelines, repository

### WAY-382 — Does the-way's code get an automatic formatter?

The-way's code has an automatic formatter: the formatter of Ruff, in the version that WAY-381 pins, run with the configuration `ruff.toml` at a line width of 100 and every other setting at its default, so that `### Formatter` of its coding guidelines names this decision and the invariant `formatter-layout`. The code of the parts that WAY-379 names stands in the layout the formatter leaves, the formatter having entered the-way by one reformatting of the whole of that code (WAY-205).

The formatter and its invariant cover `.py` files only, never a Python example in a Markdown file, and a comment `fmt: off`, `fmt: on`, `fmt: skip`, `yapf: disable` or `yapf: enable` in a file that the rule covers is forbidden: the test of the formatter fails on it.

- **Scope:** elements-common, part-map, relation-model, project-level, task-cycle, gate, agent-instructions, instruction-files, installation, process-audit, product-guidelines, repository

### WAY-383 — Does the-way's code get an audit of its dependencies?

The-way departs from the audit of dependencies, so `### Dependency audit` of its coding guidelines reads `none — WAY-383`: its code imports nothing from outside the standard library of Python, and the one dependency it declares is the linter, in the version WAY-381 pins. A change that brings a dependency of its code other than the linter ends this departure and is a change of this decision.

- **Scope:** elements-common, part-map, relation-model, project-level, task-cycle, gate, agent-instructions, instruction-files, installation, process-audit, product-guidelines

### WAY-384 — Does the-way adopt the six rules of the coding template on failures and logs?

The-way's scripts write no logs: they print their result to the console and report a failure by an exit code and a line `Error:`. The-way departs from all six rules on failures and logs, so each of the headings `### Recording a failure`, `### Hiding a failure`, `### Identifiers in log lines`, `### Business events`, `### Secrets and personal data` and `### Logging scope` of its coding guidelines holds only `none — WAY-384`.

- **Scope:** elements-common, part-map, relation-model, project-level, task-cycle, gate, agent-instructions, instruction-files, installation, process-audit, product-guidelines

### WAY-385 — How large may a function and a file of a script of the-way be?

A function of a script of the-way has at most 110 lines, counted with the functions nested in it, and a file of a script has at most 1200 lines, in each part that WAY-379 names, both counted on the code as the formatter of WAY-382 leaves it; a test file stands outside the rule, and no function and no file is kept whole over a threshold as an exception. A test of the suite counts the lines with the `ast` module of the standard library, runs apart from the run of the linter and, where it fails, names every function and file over a threshold with its size (WAY-361).

- **Scope:** elements-common, part-map, relation-model, project-level, task-cycle, gate, agent-instructions, instruction-files, installation, process-audit, product-guidelines

### WAY-387 — Which file is the exemplar of the kind `measuring-report` in the-way's code?

`task-cycle/cycle_measures.py` is the exemplar of the kind `measuring-report` of the-way's code. The coding guidelines of the kind hold no rule that a test checks, so the exemplar stands there as an example and binds no later code.

- **Scope:** task-cycle, process-audit, project-level

### WAY-391 — Which file is the exemplar of the kind `shared-module` in the-way's code?

`relation-model/fingerprint.py` is the exemplar of the kind `shared-module` of the-way's code, and importing a file of the kind runs nothing.

- **Scope:** relation-model, process-audit, task-cycle, elements-common

### WAY-392 — Does the-way adopt the template of the testing discipline for its own tests?

The-way adopts the template of the testing discipline for the tests of each part named in *Scope*: its testing guidelines stand in the file `guidelines/testing.md`, and the rules of the template bind its tests through the decisions of this log that adopt them or depart from them. The-way departs from the template only by a decision of this log that gives the reason, as it does from the field *Time limit* of a recipe and from the rule of mutation testing, and the rule `### AI in tests` enters with no decision on a tool, since no test of the-way uses an AI tool. The *Scope* names every part of the-way's part map that holds a test, and a change that gives a part a test adds that part to this decision's *Scope*.

- **Scope:** elements-common, part-map, relation-model, project-level, task-cycle, gate, agent-instructions, instruction-files, installation, process-audit, product-guidelines

### WAY-393 — At which levels do the tests of the-way stand?

The tests of the-way stand at five levels: unit, files test, git test, repository test and e2e. The files test, the git test and the repository test are terms of the glossary, which gives each by the resources a test of that level may touch, and an e2e test runs a whole path of a session through several scripts.

- **Scope:** elements-common, part-map, relation-model, project-level, task-cycle, gate, agent-instructions, instruction-files, installation, process-audit, product-guidelines, glossary

### WAY-394 — Where does a test of the-way take its expected value from?

A test of the-way takes the value it expects from the entries of the-way's foundation, from its glossary, from the templates and skills that the script under test carries out, or from the description at the head of the script, which gives its exit codes and the form of its result, and from no other document (WAY-232).

- **Scope:** elements-common, part-map, relation-model, project-level, task-cycle, gate, agent-instructions, instruction-files, installation, process-audit, product-guidelines

### WAY-395 — Which fields of a recipe of a level of the-way's tests bind?

In the recipe of each level of the-way's tests the fields *Purpose*, *Files*, *Doubles*, *Data*, *Time and randomness*, *Exemplar* and *Command* bind and name this decision, and *Shape* stands as an example. *Purpose* says what the level is for and when not to use it; *Files* has the tests as files `test_*.py` in the directory of the part, beside the script they test, under `unittest`; *Doubles* allows a double only of the clock and of what a test cannot do on a git repository it builds in a temporary directory, git and the file system being real and standing in a temporary directory, and at the level of a repository test the checkout being real; *Data* has the values of a test written out in it, each with its source in a comment; *Time and randomness* has the test give the script its time, by replacing the clock function of the script in the process of the test or by giving a fixed time to a script that takes one, and no fixed pause; *Command* is `python -B gate/run_tests.py <directory>`, which the gate narrows to a directory and no further. The field *Time limit* reads `none — WAY-395`, since the-way has no file that holds a limit and each limit stands at the call that needs it.

- **Scope:** elements-common, part-map, relation-model, project-level, task-cycle, gate, agent-instructions, instruction-files, installation, process-audit, product-guidelines

### WAY-400 — Which test is the exemplar of the level e2e of the-way's tests?

`process-audit/test_audit_count.py::Cost.test_the_stage_report_cycle_stages_writes_gives_the_share` is the exemplar test of the level e2e of the-way's tests.

- **Scope:** process-audit

### WAY-401 — What does the-way deliberately not test?

The-way does not test automatically what an agent does when it follows a skill: its tests check the form of the texts of the skills and their consistency, and the behaviour of the agents is checked by the human's review of a cycle at the merge and by the audit of the process, never by the gate. The category is tested again when an error of an agent's behaviour repeats that the audit does not catch before the merge.

- **Scope:** elements-common, part-map, relation-model, project-level, task-cycle, gate, agent-instructions, instruction-files, installation, process-audit, product-guidelines

### WAY-402 — Does the-way adopt a mutation tool?

The-way adopts no mutation tool and departs from the rule of mutation testing of the template of the testing discipline, so `### Mutation testing` of its testing guidelines reads `none — WAY-402` and the author of a change checks its tests in every part by mutating the code in their head (WAY-253). A mutation tool enters the-way, for the parts whose complexity lies in computation, when an error passes after a merge in such a part for want of an assertion.

- **Scope:** elements-common, part-map, relation-model, project-level, task-cycle, gate, agent-instructions, instruction-files, installation, process-audit, product-guidelines

### WAY-424 — Which comments of the-way's code does its rule of comments reach?

The rule `### Comments` of the-way's coding guidelines reaches the comments a change writes and, with a function a change alters, the docstring and every comment of that function, and the description at the head of a file where the change alters what it says. What agents copy or are told to read stands in the form of the rule also where no change touches it: the exemplar of each kind of the-way's code and the description at the head of `elements/common/decision_index.py`.

- **Scope:** elements-common, part-map, relation-model, project-level, task-cycle, gate, agent-instructions, instruction-files, installation, process-audit, product-guidelines

### WAY-430 — Where do the rules of writing the-way's text stand, and whom do they bind?

The rules of writing the-way's text stand in `guidelines/prose.md`. These rules bind the-way alone and no product.

- **Scope:** decisions, part-map, relation-model, invariants, glossary, environment-facts, elements-common, project-level, task-cycle, foundation-review, process-audit, gate, repository, agent-instructions, instruction-files, installation, product-guidelines

### WAY-431 — Which texts of the-way do its rules of writing reach?

The rules of writing reach every text an agent writes into the repository of the-way, comments, descriptions of scripts and the messages that scripts print included. They reach the description of a request with its title and the commit messages as well. They do not reach quotations, the records of a cycle, or a form that a script reads or a template imposes.

- **Scope:** decisions, part-map, relation-model, invariants, glossary, environment-facts, elements-common, project-level, task-cycle, foundation-review, process-audit, gate, repository, agent-instructions, instruction-files, installation, product-guidelines

### WAY-432 — Which sentences of a text do the rules of writing bind?

The rules of writing bind each sentence that a change writes or alters. The rest of its paragraph stays as it is, and so does the text that no change touches.

- **Scope:** decisions, part-map, relation-model, invariants, glossary, environment-facts, elements-common, project-level, task-cycle, foundation-review, process-audit, gate, repository, agent-instructions, instruction-files, installation, product-guidelines

### WAY-433 — By which rules is the text of the-way written?

The text of the-way names the concrete thing as its source names it, and makes up no name. A name that a text gives to a verdict, a category or a group is no ordinary description in the sentences around it. A sentence states an action with a verb rather than with a noun.

A text uses no rhetorical effect. It has a hyphen where an em dash or an en dash would stand. One sentence carries one thought.

The identifier of a decision stands once, at the end of the passage that the decision carries. The limits on the sentences of a foundation entry prevail over the rule of one thought in a sentence.

- **Scope:** decisions, part-map, relation-model, invariants, glossary, environment-facts, elements-common, project-level, task-cycle, foundation-review, process-audit, gate, repository, agent-instructions, instruction-files, installation, product-guidelines

### WAY-434 — How are the rules of writing the-way's text kept?

The review of each change compares its new and altered sentences with the rules of writing. Before the author hands a change over, the author runs a ready command that lists the added lines with an em dash or an en dash, and judges each line. No test and no script checks the rules.

- **Scope:** decisions, part-map, relation-model, invariants, glossary, environment-facts, elements-common, project-level, task-cycle, foundation-review, process-audit, gate, repository, agent-instructions, instruction-files, installation, product-guidelines

## Listed by heading alone

