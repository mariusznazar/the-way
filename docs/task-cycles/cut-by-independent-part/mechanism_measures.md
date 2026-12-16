# Measures of the cycle run

- Calls in all: 179
- Calls of the orchestrator: 44
- Calls of subagents: 135
- Mean context per call: 159564
- Mean context per call of the orchestrator: 155119
- Share of the context in calls above 200000 tokens: 45.2%
- Context of the orchestrator's first call: 45125
- Context of the orchestrator's middle call: 146448
- Context of the orchestrator's last call: 206761
- Cache written, 5 minutes: 350073
- Cache written, 1 hour: 456955
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator ff80de42-5c33-4773-b770-aeedfe1cc17c | Claude Code | 44 | 45125 | 146448 | 206761 | 0 | 184959 | 0 | 0 | 4906 | 4 | 4997 | 1 |
| Author of the change (the-way-author) | Claude Code | 39 | 24919 | 174765 | 283517 | 0 | 271996 | 0 | 0 | 131761 | 17 | 0 | 0 |
| Review of the return step (the-way-stage) | Claude Code | 16 | 24870 | 67403 | 78385 | 66911 | 0 | 0 | 0 | 20009 | 4 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24804 | 24804 | 24804 | 24802 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 79 | 24871 | 178665 | 269834 | 258360 | 0 | 0 | 0 | 104993 | 28 | 85217 | 2 |
