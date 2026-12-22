# Measures of the cycle run

- Calls in all: 105
- Calls of the orchestrator: 35
- Calls of subagents: 70
- Mean context per call: 153088
- Mean context per call of the orchestrator: 146367
- Share of the context in calls above 200000 tokens: 34.2%
- Context of the orchestrator's first call: 44947
- Context of the orchestrator's middle call: 151917
- Context of the orchestrator's last call: 201538
- Cache written, 5 minutes: 536509
- Cache written, 1 hour: 424379
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 201850
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 1b4bc679-4423-4c15-93e3-968b8954fbc9 | Claude Code | 35 | 44947 | 151917 | 201538 | 0 | 179827 | 0 | 0 | 22883 | 4 | 7915 | 1 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24885 | 24885 | 24885 | 13983 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Author the whole change (the-way-author) | Claude Code | 38 | 25065 | 193234 | 244554 | 0 | 244552 | 0 | 0 | 106625 | 21 | 0 | 0 |
| Review the return step (the-way-stage) | Claude Code | 10 | 25016 | 84865 | 117309 | 105771 | 0 | 0 | 0 | 25745 | 5 | 0 | 0 |
| Review the whole change (the-way-stage) | Claude Code | 21 | 25020 | 196133 | 225807 | 416755 | 0 | 201850 | 1 | 76112 | 8 | 37833 | 2 |
