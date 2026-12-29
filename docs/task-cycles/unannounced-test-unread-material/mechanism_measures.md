# Measures of the cycle run

- Calls in all: 95
- Calls of the orchestrator: 36
- Calls of subagents: 59
- Mean context per call: 131018
- Mean context per call of the orchestrator: 132173
- Share of the context in calls above 200000 tokens: 0.0%
- Context of the orchestrator's first call: 45189
- Context of the orchestrator's middle call: 133243
- Context of the orchestrator's last call: 170200
- Cache written, 5 minutes: 252094
- Cache written, 1 hour: 331290
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 23edfcfd-ba1a-44a1-b78b-364a384b0b0c | Claude Code | 36 | 45189 | 133243 | 170200 | 0 | 151209 | 0 | 0 | 4610 | 4 | 4123 | 1 |
| Review of the return step (the-way-stage) | Claude Code | 7 | 25116 | 63855 | 76083 | 65181 | 0 | 0 | 0 | 74355 | 8 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24983 | 24983 | 24983 | 13361 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Author of the whole change (the-way-author) | Claude Code | 34 | 25165 | 164068 | 191751 | 0 | 180081 | 0 | 0 | 92896 | 30 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 17 | 25114 | 166573 | 185174 | 173552 | 0 | 0 | 0 | 27702 | 6 | 41217 | 2 |
