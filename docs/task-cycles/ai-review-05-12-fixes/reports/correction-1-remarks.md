Uwagi doradcy dnia w imieniu Mariusza

1. Fix or let through, item 1 (the changed script was never walked through in a real large change) — let through, no task. The script already ran on the orders of three real changes; a fault would show at the next large change of a product.
2. Fix or let through, item 2 (a settled point whose text holds an escaped vertical bar is cut at that bar, and the script still reports success) — fix in this request: the script keeps the whole text of such a point, with a test on a point holding `\|`. The loss is silent, and the fix is small.

Items 3–7 under "You accept by merging" are accepted.

