# Measures of the cycle run

- Calls in all: 307
- Calls of the orchestrator: 95
- Calls of subagents: 212
- Mean context per call: 274842
- Mean context per call of the orchestrator: 234426
- Share of the context in calls above 200000 tokens: 84.0%
- Context of the orchestrator's first call: 44110
- Context of the orchestrator's middle call: 239909
- Context of the orchestrator's last call: 353083
- Cache written, 5 minutes: 801163
- Cache written, 1 hour: 942645
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 479675
- Calls of subagents with a cache write again: 2

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 3fbac327-63ae-461e-aaa9-786a41c2557c | Claude Code | 95 | 44110 | 239909 | 353083 | 0 | 331919 | 0 | 0 | 30746 | 8 | 49585 | 2 |
| review of the whole change (the-way-stage) | Claude Code | 87 | 24084 | 196371 | 320240 | 788569 | 0 | 479675 | 2 | 160970 | 19 | 70286 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 23940 | 23940 | 23940 | 12594 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| author of the change (the-way-author) | Claude Code | 124 | 24128 | 362727 | 614703 | 0 | 610726 | 0 | 0 | 134098 | 61 | 55949 | 2 |
