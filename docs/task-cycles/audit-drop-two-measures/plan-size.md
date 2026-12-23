# Slice sizes

Too large: more than 150000 estimated tokens to read at 2.5 characters a token, or more than 10 files to change.

| Slice | Files to change | Characters to read | Estimated tokens | Verdict | Why |
|---|---|---|---|---|---|
| 1 | 5 | 330555 | 132222 | fits | — |
| 2 | 7 | 340275 | 136110 | fits by ranges of process-audit/test_audit_count.py | counted whole it reads about 192024 tokens, more than 150000 |
| 3 | 5 | 317258 | 126904 | fits | — |
| 4 | 5 | 251734 | 100694 | fits by ranges of process-audit/test_audit_count.py | counted whole it reads about 166486 tokens, more than 150000 |
| 5 | 8 | 236752 | 94701 | fits | — |
| 6 | 6 | 264597 | 105839 | fits by ranges of process-audit/test_audit_count.py | counted whole it reads about 170192 tokens, more than 150000 |
| 7 | 8 | 363347 | 145339 | fits by ranges of process-audit/test_audit_count.py | counted whole it reads about 210332 tokens, more than 150000 |
| 8 | 5 | 266446 | 106579 | fits by ranges of process-audit/test_audit_count.py | counted whole it reads about 171571 tokens, more than 150000 |
| 9 | 7 | 320671 | 128269 | fits by ranges of process-audit/test_process_versions.py | counted whole it reads about 172150 tokens, more than 150000 |
