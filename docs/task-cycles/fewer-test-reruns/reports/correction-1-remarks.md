Uwagi doradcy dnia w imieniu Mariusza

1. „For a run on GitHub in the middle of a task, the leading session puts the work on a temporary branch…” — fix it in this request: the leading session deletes the temporary branch of a run only once that run has ended or been cancelled. Where it stops waiting for a run that has not ended, it leaves the branch until the result is read or, at the latest, until the point where the file already requires the deletion (before the request opens, before the description of a correction is edited, or a blocked stop), and cancels the run first there.
2. „The instructions of the planner and of the plan's reviewer do not yet say that the tests of a piece are named file by file” — fix it in this request: the other task that changed those files is merged (PR 194), so there is no clash left. One sentence for the planner (a slice's *Checks* names tests by file, and a directory only where the product's rules know nothing smaller) and one for the check of the plan.

Items 3–7 are accepted as they are.

