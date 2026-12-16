# Measures of the cycle run

- Calls in all: 197
- Calls of the orchestrator: 39
- Calls of subagents: 158
- Mean context per call: 195699
- Mean context per call of the orchestrator: 168522
- Share of the context in calls above 200000 tokens: 70.1%
- Context of the orchestrator's first call: 44804
- Context of the orchestrator's middle call: 176445
- Context of the orchestrator's last call: 224008
- Cache written, 5 minutes: 639737
- Cache written, 1 hour: 550784
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 263231
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 04b7bbb6-ad62-4dd5-94d8-202f69c11dbb | Claude Code | 39 | 44804 | 176445 | 224008 | 0 | 205139 | 0 | 0 | 10187 | 6 | 41863 | 2 |
| Review of the whole change (the-way-stage) | Claude Code | 82 | 24974 | 203225 | 289742 | 541499 | 0 | 263231 | 1 | 54128 | 19 | 86177 | 3 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24809 | 24809 | 24809 | 24807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Author of the-way change (the-way-author) | Claude Code | 59 | 25018 | 279960 | 357166 | 0 | 345645 | 0 | 0 | 116012 | 29 | 0 | 0 |
| Review of the return step (the-way-stage) | Claude Code | 16 | 24961 | 68974 | 84905 | 73431 | 0 | 0 | 0 | 30271 | 6 | 0 | 0 |
