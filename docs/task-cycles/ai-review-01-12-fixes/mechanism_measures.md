# Measures of the cycle run

- Calls in all: 211
- Calls of the orchestrator: 55
- Calls of subagents: 156
- Mean context per call: 224552
- Mean context per call of the orchestrator: 180629
- Share of the context in calls above 200000 tokens: 71.5%
- Context of the orchestrator's first call: 44110
- Context of the orchestrator's middle call: 185225
- Context of the orchestrator's last call: 253792
- Cache written, 5 minutes: 480925
- Cache written, 1 hour: 688354
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 227458
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 3fbac327-63ae-461e-aaa9-786a41c2557c | Claude Code | 55 | 44110 | 185225 | 253792 | 0 | 234769 | 0 | 0 | 29777 | 6 | 49585 | 2 |
| review of the whole change (the-way-stage) | Claude Code | 63 | 24084 | 182832 | 252219 | 468331 | 0 | 227458 | 1 | 102047 | 12 | 70286 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 23940 | 23940 | 23940 | 12594 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| author of the change (the-way-author) | Claude Code | 92 | 24128 | 283056 | 457562 | 0 | 453585 | 0 | 0 | 96770 | 46 | 55949 | 2 |
