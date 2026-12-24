# Measures of the cycle run

- Calls in all: 72
- Calls of the orchestrator: 29
- Calls of subagents: 43
- Mean context per call: 119346
- Mean context per call of the orchestrator: 133020
- Share of the context in calls above 200000 tokens: 0.0%
- Context of the orchestrator's first call: 45076
- Context of the orchestrator's middle call: 133084
- Context of the orchestrator's last call: 176589
- Cache written, 5 minutes: 157699
- Cache written, 1 hour: 299178
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator ac2057ac-61b4-4920-80b5-4661e6844f58 | Claude Code | 29 | 45076 | 133084 | 176589 | 0 | 157585 | 0 | 0 | 41099 | 5 | 15755 | 1 |
| Author of the three notes change (the-way-author) | Claude Code | 27 | 25194 | 127835 | 152495 | 0 | 141593 | 0 | 0 | 54672 | 14 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 15 | 25145 | 137439 | 155719 | 144181 | 0 | 0 | 0 | 51584 | 5 | 49020 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 25056 | 25056 | 25056 | 13518 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
