Uwagi doradcy dnia w imieniu Mariusza

Minor findings, 1 — fix in this request. A line of the decisions template still says a decision written from a task's row needs no acceptance at the merge, without the new exception (`elements/decisions/template.md:234-236`). The template is what an agent writing a decision reads, so it contradicts WAY-05 for exactly the case this change adds; that two other places already cover it does not stop the next agent who reads only the template. Give the template's restatement of WAY-114 the exception WAY-05 now carries.

Minor findings, 2 (the *Rationale* of WAY-05 says twice that the human sees the new decision at the merge) — let through, nothing breaks.

