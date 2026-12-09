# Measures of the cycle run

- Calls in all: 118
- Calls of the orchestrator: 49
- Calls of subagents: 69
- Mean context per call: 94360
- Mean context per call of the orchestrator: 122473
- Share of the context in calls above 200000 tokens: 0.0%
- Context of the orchestrator's first call: 43531
- Context of the orchestrator's middle call: 122889
- Context of the orchestrator's last call: 176861
- Cache written, 5 minutes: 123852
- Cache written, 1 hour: 242851
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 42a702e9-bd70-4932-a09b-4e3d28c94211 | Claude Code | 49 | 43531 | 122889 | 176861 | 0 | 158087 | 0 | 0 | 3781 | 2 | 0 | 0 |
| One author: two skill sentences (the-way-author) | Claude Code | 26 | 24892 | 63356 | 84766 | 0 | 84764 | 0 | 0 | 13740 | 6 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 42 | 24838 | 84351 | 121421 | 110035 | 0 | 0 | 0 | 16932 | 4 | 45165 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24567 | 24567 | 24567 | 13817 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
