# Measures of the cycle run

- Calls in all: 196
- Calls of the orchestrator: 53
- Calls of subagents: 143
- Mean context per call: 220845
- Mean context per call of the orchestrator: 187348
- Share of the context in calls above 200000 tokens: 74.1%
- Context of the orchestrator's first call: 43878
- Context of the orchestrator's middle call: 194328
- Context of the orchestrator's last call: 284537
- Cache written, 5 minutes: 240375
- Cache written, 1 hour: 665675
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 10800d15-e560-4abd-84b5-79b8bc82f036 | Claude Code | 53 | 43878 | 194328 | 284537 | 0 | 262328 | 0 | 0 | 58098 | 11 | 58878 | 3 |
| Review of the whole change (the-way-stage) | Claude Code | 61 | 24650 | 175754 | 238564 | 227218 | 0 | 0 | 0 | 91823 | 16 | 6455 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24503 | 24503 | 24503 | 13157 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Author of the task's change (the-way-author) | Claude Code | 81 | 24694 | 315398 | 414740 | 0 | 403347 | 0 | 0 | 266443 | 40 | 0 | 0 |
