# Measures of the cycle run

- Calls in all: 271
- Calls of the orchestrator: 68
- Calls of subagents: 203
- Mean context per call: 230252
- Mean context per call of the orchestrator: 219810
- Share of the context in calls above 200000 tokens: 81.5%
- Context of the orchestrator's first call: 44804
- Context of the orchestrator's middle call: 216382
- Context of the orchestrator's last call: 327602
- Cache written, 5 minutes: 987298
- Cache written, 1 hour: 698549
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 561715
- Calls of subagents with a cache write again: 2

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 04b7bbb6-ad62-4dd5-94d8-202f69c11dbb | Claude Code | 68 | 44804 | 216382 | 327602 | 0 | 308733 | 0 | 0 | 10998 | 10 | 41863 | 2 |
| Review of the whole change (the-way-stage) | Claude Code | 109 | 24974 | 236886 | 338819 | 889060 | 0 | 561715 | 2 | 89203 | 24 | 86177 | 3 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24809 | 24809 | 24809 | 24807 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Author of the-way change (the-way-author) | Claude Code | 77 | 25018 | 291138 | 401337 | 0 | 389816 | 0 | 0 | 134060 | 32 | 0 | 0 |
| Review of the return step (the-way-stage) | Claude Code | 16 | 24961 | 68974 | 84905 | 73431 | 0 | 0 | 0 | 30271 | 6 | 0 | 0 |
