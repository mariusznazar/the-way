# Measures of the cycle run

- Calls in all: 212
- Calls of the orchestrator: 38
- Calls of subagents: 174
- Mean context per call: 183767
- Mean context per call of the orchestrator: 146317
- Share of the context in calls above 200000 tokens: 60.4%
- Context of the orchestrator's first call: 44753
- Context of the orchestrator's middle call: 154590
- Context of the orchestrator's last call: 197825
- Cache written, 5 minutes: 540875
- Cache written, 1 hour: 795557
- Cache written again by the orchestrator: 127998
- Calls of the orchestrator with a cache write again: 1
- Cache written again by subagents: 485983
- Calls of subagents with a cache write again: 2

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 6929c0fd-033a-4326-9115-3e6aa5e808c4 | Claude Code | 38 | 44753 | 154590 | 197825 | 0 | 304023 | 127998 | 1 | 27456 | 2 | 0 | 0 |
| Author of the task's change (the-way-author) | Claude Code | 62 | 24935 | 225081 | 265272 | 0 | 491534 | 237783 | 1 | 61839 | 12 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 111 | 24889 | 197579 | 279351 | 516077 | 0 | 248200 | 1 | 90946 | 20 | 87537 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24800 | 24800 | 24800 | 24798 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
