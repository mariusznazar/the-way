# A long check in a request

Read by the orchestrator of `implement-task` where "Long checks" of its skill names this file: a run
of the cycle is long. It gives what the request's description says of each long check (WAY-421), in
the description before the request opens and in each later edit that brings a new run, such as the
one that writes the result of CI.

## One item or line for each check

Group the long runs by check. The product's gate is one check: its runs on your own system and the
runs of each check of CI that runs the gate's declared command, as the product's CI configuration
shows, whatever tree or head they ran on, so that one slow suite asks the human once. Any other
check of CI, one whose command you cannot tell among them, is one by its name on the host, whatever
head it ran on; a check command, an agent's or your own, is one by its words, whoever ran it and
from whichever directory. Each check with a long run gets one item, or the one line where an open
task speeds it up, with its longest run in the cycle, whatever session of the cycle held it, a
stopped run counting as longer than one that finished; where more than one of your own system and
the checks of CI had a long run of the gate, it gives the longest run of each, the longest first. It
gives:

- which check it is, in plain words, since the top part names no file;
- how long that run lasted, such as "23 minutes", for a command stopped at the limit that held for
  it "stopped after 30 minutes" or "stopped after 50 minutes", or, for a check of CI still running
  when the cycle stopped waiting, "CI gave no result in 30 minutes; the check had run 18 minutes";
- how many other gate runs went beside it: for a run of the gate on your own system, the column
  *Other gate runs at the same time* of its row in `gate_times.md`, `unknown` said as not known; for
  any other run, that they were not counted, since only the script that runs the gate counts them.

*Checks* in the lower part holds the evidence: each long run with its command or name, its time, the
commit it ran on and, from `gate_times.md`, the other gate runs.

## An open task that speeds the check up

Where a run is long, read the product's backlog as `project-level/backlog_place.md` gives, once for
all the long checks. A line that is open, as the rules of the task place say (WAY-107), speeds a
check up where what it sets out to do is shorten the time of that check, such as by running it in
parallel or making it faster; judge it from the line's name and, where the name leaves it open, from
the description the line links. A task that changes what the check covers, or lengthens it, is none.
The line needs no fixed mark in its name, so that a task a human wrote in their own words counts
(WAY-421). Where you cannot tell, propose the task and name the line as one that may already cover
it: a second proposal costs the human a glance, while a wrong pointer silences the alarm. The cycle
adds no line to the backlog and changes none but the line of its own task (WAY-140).

## What the description says

- **No open task** — item 18 of `task-cycle/skill/request_template.md`, under *Fix or let through*,
  with the parts that template asks of an item in which the human chooses. It proposes a task: a
  name it could take, which says that it speeds up this check, so that a later cycle knows it; which
  check is long; and whether the check can run in parallel — yes, no or not known — with what that
  rests on, such as the times by directory in `gate_times.md`, what an agent's report says it saw,
  the options of the command or the product's testing guidelines. Claim no more than those show;
  where the answer is not known, the proposed task starts by finding it out. Where the backlog could
  not be read, the item says that it was not checked for a task that already does this. Its question
  is "Make a task of it?" alone, since speeding up a check is a change of its own.
- **An open task** — one line in *How to merge*, as that template gives, and no item of *For you to
  decide*: the check, the time of its longest run, the other gate runs beside it and the open task,
  with no proposal and no question. Name the task so that the human finds it: by its identifier or
  address where the backlog is public or lies in the repository, and otherwise by what its line sets
  out to do, with no path, note link or title of a note (WAY-308).
- **A check that did not run** — where *For you to decide* already holds the check as one that did
  not run (item 4), it stands there once and takes no item 18 and no line in *How to merge*. That is
  a command an agent stopped unfinished at the limit that held for it, or a check of CI that had
  started and gave no result in the time the cycle waits, where no later run of that command or of
  that check of CI finished; where it is a check of CI that runs the gate's command, item 4 holds
  the gate's other long runs as well. Item 4 then says "stopped after" with that limit in minutes,
  or, for a check of CI, that CI gave no result in 30 minutes and how long the check had run, in the
  words *Checks* uses, gives the other gate runs as above, and carries the proposal as the task of
  its answer to make one, with whether the check can run in parallel, or, in place of the proposal,
  the one line that points to the open task. Among the ways of a stopped command it says that an
  agent that runs it again stops it after 30 minutes again unless it ends sooner, or after the
  longer limit that the stopped run gives, where it gives one (WAY-255).
