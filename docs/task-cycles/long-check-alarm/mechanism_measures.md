# Measures of the cycle run

- Calls in all: 363
- Calls of the orchestrator: 105
- Calls of subagents: 258
- Mean context per call: 239955
- Mean context per call of the orchestrator: 266126
- Share of the context in calls above 200000 tokens: 75.1%
- Context of the orchestrator's first call: 43930
- Context of the orchestrator's middle call: 273635
- Context of the orchestrator's last call: 401508
- Cache written, 5 minutes: 668801
- Cache written, 1 hour: 986024
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 162506
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 2945b845-ca92-412f-ab2d-1953d4077181 | Claude Code | 105 | 43930 | 273635 | 401508 | 0 | 378250 | 0 | 0 | 15868 | 11 | 62673 | 2 |
| Review of the return step (the-way-stage) | Claude Code | 50 | 24052 | 98542 | 152599 | 141889 | 0 | 0 | 0 | 68046 | 18 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 59 | 24053 | 133382 | 193073 | 344233 | 0 | 162506 | 1 | 56436 | 12 | 41777 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 23920 | 23920 | 23920 | 23918 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Author of long-check-alarm change (the-way-author) | Claude Code | 110 | 24097 | 387979 | 607776 | 0 | 607774 | 0 | 0 | 227876 | 45 | 6000 | 1 |
| Review of correction 1 (the-way-stage) | Claude Code | 38 | 24091 | 112954 | 169471 | 158761 | 0 | 0 | 0 | 75132 | 16 | 0 | 0 |
