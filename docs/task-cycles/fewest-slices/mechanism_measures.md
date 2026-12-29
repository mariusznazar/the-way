# Measures of the cycle run

- Calls in all: 89
- Calls of the orchestrator: 36
- Calls of subagents: 53
- Mean context per call: 127407
- Mean context per call of the orchestrator: 139889
- Share of the context in calls above 200000 tokens: 0.0%
- Context of the orchestrator's first call: 44992
- Context of the orchestrator's middle call: 143334
- Context of the orchestrator's last call: 185032
- Cache written, 5 minutes: 146964
- Cache written, 1 hour: 331163
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 40a8eade-499f-44f1-b67d-5e8f1f57f82d | Claude Code | 36 | 44992 | 143334 | 185032 | 0 | 163236 | 0 | 0 | 29019 | 3 | 32270 | 1 |
| Review whole change (the-way-stage) | Claude Code | 18 | 25048 | 118124 | 145226 | 133604 | 0 | 0 | 0 | 15225 | 6 | 35026 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24982 | 24982 | 24982 | 13360 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| One author: fewest slices rule (the-way-author) | Claude Code | 34 | 25097 | 150256 | 179597 | 0 | 167927 | 0 | 0 | 125527 | 18 | 0 | 0 |
