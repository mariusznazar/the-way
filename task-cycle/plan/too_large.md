# Planning after a change proved too large

What the planner reads, and how it writes the plan again, after a one-author attempt or a planned
slice proved too large.

## Read

- After a one-author attempt proved too large, its report; the whole attempt, foundation entries
  included, has been discarded. After a planned slice proved too large, its report and plan;
  the slices already made remain, reviewed where their *Risk* called for it.

## Writing the plan again

- After a one-author attempt proved too large: its whole attempt, including its foundation
  entries, is gone (WAY-136). Divide the change from the task, any reviewed spec and its report;
  there is no completed slice to preserve from that attempt. Do not join all the slices back into
  one, also where `task-cycle/slice_size.py` would let that one slice fit (WAY-440).
- After a slice proved too large: its code is gone (WAY-136). Split that slice in the plan, keep
  the slices already made, and run the script again; the report of the slice's agent
  says where the size lay. Do not join the parts of that slice again, neither with each other nor
  with a neighbour (WAY-440).
