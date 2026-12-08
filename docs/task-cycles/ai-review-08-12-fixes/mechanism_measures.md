# Measures of the cycle run

- Calls in all: 146
- Calls of the orchestrator: 49
- Calls of subagents: 97
- Mean context per call: 124507
- Mean context per call of the orchestrator: 160880
- Share of the context in calls above 200000 tokens: 7.0%
- Context of the orchestrator's first call: 43647
- Context of the orchestrator's middle call: 165191
- Context of the orchestrator's last call: 221753
- Cache written, 5 minutes: 175833
- Cache written, 1 hour: 327473
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 34400b7a-57d2-473f-b8a9-cb7ccdbf77b5 | Claude Code | 49 | 43647 | 165191 | 221753 | 0 | 202980 | 0 | 0 | 9592 | 3 | 6844 | 1 |
| Review of the whole change (the-way-stage) | Claude Code | 48 | 24714 | 124314 | 162640 | 151254 | 0 | 0 | 0 | 48284 | 8 | 51851 | 2 |
| Author of the task change (the-way-author) | Claude Code | 48 | 24784 | 106340 | 135950 | 0 | 124493 | 0 | 0 | 33210 | 5 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24581 | 24581 | 24581 | 24579 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
