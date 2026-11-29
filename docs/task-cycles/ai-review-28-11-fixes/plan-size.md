# Slice sizes

Too large: more than 150000 estimated tokens to read at 2.5 characters a token, or more than 10 files to change.

| Slice | Files to change | Characters to read | Estimated tokens | Verdict | Why |
|---|---|---|---|---|---|
| 1 | 2 | 93320 | 37328 | fits | — |
| 2 | 4 | 118868 | 47548 | fits | — |
| 3 | 3 | 89006 | 35603 | fits | — |
| 4 | 4 | 229669 | 91868 | fits | — |
| 5 | 3 | 67812 | 27125 | fits | — |
| 6 | 6 | 267313 | 106926 | fits | — |
| 7 | 7 | 334546 | 133819 | fits by ranges of process-audit/audit_count.py | counted whole it reads about 150544 tokens, more than 150000 |
| 8 | 7 | 337211 | 134885 | fits by ranges of process-audit/audit_count.py | counted whole it reads about 151610 tokens, more than 150000 |
