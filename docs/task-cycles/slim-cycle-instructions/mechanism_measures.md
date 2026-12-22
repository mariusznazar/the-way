# Measures of the cycle run

- Calls in all: 119
- Calls of the orchestrator: 35
- Calls of subagents: 84
- Mean context per call: 188097
- Mean context per call of the orchestrator: 146162
- Share of the context in calls above 200000 tokens: 51.5%
- Context of the orchestrator's first call: 44858
- Context of the orchestrator's middle call: 148298
- Context of the orchestrator's last call: 185057
- Cache written, 5 minutes: 599959
- Cache written, 1 hour: 746895
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 281049
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 92b55a12-689d-4f41-9540-c463f004c718 | Claude Code | 35 | 44858 | 148298 | 185057 | 0 | 165802 | 0 | 0 | 5488 | 2 | 5510 | 1 |
| author: slim cycle instructions (the-way-author) | Claude Code | 59 | 25089 | 113730 | 225921 | 0 | 581093 | 0 | 0 | 323736 | 32 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24904 | 24904 | 24904 | 24902 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| review whole change (the-way-stage) | Claude Code | 24 | 25048 | 242657 | 304910 | 575057 | 0 | 281049 | 1 | 121753 | 11 | 80777 | 3 |
