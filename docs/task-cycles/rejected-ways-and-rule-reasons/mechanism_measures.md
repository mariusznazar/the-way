# Measures of the cycle run

- Calls in all: 141
- Calls of the orchestrator: 38
- Calls of subagents: 103
- Mean context per call: 109337
- Mean context per call of the orchestrator: 116781
- Share of the context in calls above 200000 tokens: 0.0%
- Context of the orchestrator's first call: 44441
- Context of the orchestrator's middle call: 117712
- Context of the orchestrator's last call: 149374
- Cache written, 5 minutes: 360073
- Cache written, 1 hour: 266340
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 154486
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 41c83c08-06ef-49c7-9501-0f5ed20745b7 | Claude Code | 38 | 44441 | 117712 | 149374 | 0 | 128593 | 0 | 0 | 8900 | 4 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24809 | 24809 | 24809 | 24807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 49 | 25022 | 117028 | 180782 | 335266 | 0 | 154486 | 1 | 42168 | 17 | 72218 | 2 |
| Author of the change (the-way-author) | Claude Code | 53 | 25081 | 100087 | 137749 | 0 | 137747 | 0 | 0 | 30330 | 29 | 0 | 0 |
