# Measures of the cycle run

- Calls in all: 119
- Calls of the orchestrator: 54
- Calls of subagents: 65
- Mean context per call: 145355
- Mean context per call of the orchestrator: 163671
- Share of the context in calls above 200000 tokens: 18.6%
- Context of the orchestrator's first call: 44992
- Context of the orchestrator's middle call: 156174
- Context of the orchestrator's last call: 223131
- Cache written, 5 minutes: 162550
- Cache written, 1 hour: 383882
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 40a8eade-499f-44f1-b67d-5e8f1f57f82d | Claude Code | 54 | 44992 | 156174 | 223131 | 0 | 201163 | 0 | 0 | 37522 | 5 | 32270 | 1 |
| Review whole change (the-way-stage) | Claude Code | 21 | 25048 | 130049 | 160812 | 149190 | 0 | 0 | 0 | 35712 | 8 | 35026 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24982 | 24982 | 24982 | 13360 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| One author: fewest slices rule (the-way-author) | Claude Code | 43 | 25097 | 160813 | 194389 | 0 | 182719 | 0 | 0 | 133961 | 20 | 0 | 0 |
