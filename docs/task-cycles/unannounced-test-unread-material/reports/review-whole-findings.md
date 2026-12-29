# Findings for the one fix - review of the whole change (bc3ad67e..ca3d5b37)

Blocking findings: none.

## Minor findings within the task

1. **The measurement in *Rejected* does not say what was measured.** Within the task.
   - Place: `foundations/decisions.md:6924-6926` (*Rejected* of WAY-136) and `foundations/decisions.md:7159-7161` (*Rejected* of WAY-229): "such a probe was missing in two of four slices looked at (the measurement is this product's own, and its record is not open to a reader of this repository)".
   - What is wrong: `elements/decisions/template.md:62-67` and WAY-90 have such a measurement stand "with what was measured and under which conditions"; the example of WAY-90 that complies "states what was counted and over which cycles". The passage says neither whose slices these were nor how they were chosen. The task's *Context* gives both: they are slices of two planned changes of a game product (three slices of one, one of the other), each of which left a test failing that its plan did not announce.
   - Why it matters: a reader of the-way's log takes "four slices looked at" for four slices of the-way, or for any four slices, and cannot weigh the figure. Neighbouring entries name it, as "on the slices of one game product" and "on changes of one game product" in the same *Rejected* of WAY-136.
   - Repair: name the conditions in both places, for example "in two of four slices, of two changes of one game product, that left a test failing which the plan did not name". Name no task, request or path.
   - Grade: a departure from the form of the entry that agrees with the change's files and misleads about no rule (WAY-364).
