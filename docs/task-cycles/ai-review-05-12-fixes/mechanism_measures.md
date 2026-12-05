# Measures of the cycle run

- Calls in all: 292
- Calls of the orchestrator: 90
- Calls of subagents: 202
- Mean context per call: 240456
- Mean context per call of the orchestrator: 249855
- Share of the context in calls above 200000 tokens: 80.6%
- Context of the orchestrator's first call: 43878
- Context of the orchestrator's middle call: 262082
- Context of the orchestrator's last call: 378608
- Cache written, 5 minutes: 338155
- Cache written, 1 hour: 821912
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 10800d15-e560-4abd-84b5-79b8bc82f036 | Claude Code | 90 | 43878 | 262082 | 378608 | 0 | 353592 | 0 | 0 | 59061 | 13 | 58878 | 3 |
| Review of the whole change (the-way-stage) | Claude Code | 61 | 24650 | 175754 | 238564 | 227218 | 0 | 0 | 0 | 91823 | 16 | 6455 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24503 | 24503 | 24503 | 13157 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of correction 1 (the-way-stage) | Claude Code | 33 | 24674 | 76067 | 108490 | 97780 | 0 | 0 | 0 | 350 | 3 | 0 | 0 |
| Author of the task's change (the-way-author) | Claude Code | 107 | 24694 | 339331 | 479713 | 0 | 468320 | 0 | 0 | 286656 | 42 | 0 | 0 |
