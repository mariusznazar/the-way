# Measures of the cycle run

- Calls in all: 186
- Calls of the orchestrator: 64
- Calls of subagents: 122
- Mean context per call: 126044
- Mean context per call of the orchestrator: 147416
- Share of the context in calls above 200000 tokens: 6.1%
- Context of the orchestrator's first call: 44441
- Context of the orchestrator's middle call: 143510
- Context of the orchestrator's last call: 207907
- Cache written, 5 minutes: 550474
- Cache written, 1 hour: 333591
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 335266
- Calls of subagents with a cache write again: 2

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 41c83c08-06ef-49c7-9501-0f5ed20745b7 | Claude Code | 64 | 44441 | 143510 | 207907 | 0 | 185416 | 0 | 0 | 13753 | 8 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24809 | 24809 | 24809 | 24807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 56 | 25022 | 132566 | 190403 | 525667 | 0 | 335266 | 2 | 43976 | 19 | 72218 | 2 |
| Author of the change (the-way-author) | Claude Code | 65 | 25081 | 107541 | 148177 | 0 | 148175 | 0 | 0 | 40125 | 36 | 776 | 1 |
