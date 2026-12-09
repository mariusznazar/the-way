# Measures of the cycle run

- Calls in all: 181
- Calls of the orchestrator: 81
- Calls of subagents: 100
- Mean context per call: 119020
- Mean context per call of the orchestrator: 157552
- Share of the context in calls above 200000 tokens: 24.2%
- Context of the orchestrator's first call: 43531
- Context of the orchestrator's middle call: 157405
- Context of the orchestrator's last call: 239115
- Cache written, 5 minutes: 257314
- Cache written, 1 hour: 339836
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 110671
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 42a702e9-bd70-4932-a09b-4e3d28c94211 | Claude Code | 81 | 43531 | 157405 | 239115 | 0 | 220341 | 0 | 0 | 9592 | 7 | 0 | 0 |
| One author: two skill sentences (the-way-author) | Claude Code | 45 | 24892 | 79607 | 119497 | 0 | 119495 | 0 | 0 | 21604 | 12 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 54 | 24838 | 91791 | 144212 | 243497 | 0 | 110671 | 1 | 21345 | 6 | 45165 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24567 | 24567 | 24567 | 13817 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
