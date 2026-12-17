# Measures of the cycle run

- Calls in all: 271
- Calls of the orchestrator: 67
- Calls of subagents: 204
- Mean context per call: 199078
- Mean context per call of the orchestrator: 180269
- Share of the context in calls above 200000 tokens: 71.0%
- Context of the orchestrator's first call: 44753
- Context of the orchestrator's middle call: 181150
- Context of the orchestrator's last call: 242886
- Cache written, 5 minutes: 837374
- Cache written, 1 hour: 851595
- Cache written again by the orchestrator: 127998
- Calls of the orchestrator with a cache write again: 1
- Cache written again by subagents: 765332
- Calls of subagents with a cache write again: 3

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 6929c0fd-033a-4326-9115-3e6aa5e808c4 | Claude Code | 67 | 44753 | 181150 | 242886 | 0 | 349082 | 127998 | 1 | 35878 | 3 | 0 | 0 |
| Author of the task's change (the-way-author) | Claude Code | 74 | 24935 | 232640 | 276251 | 0 | 502513 | 237783 | 1 | 61839 | 12 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 129 | 24889 | 214687 | 296501 | 812576 | 0 | 527549 | 2 | 92810 | 22 | 87537 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24800 | 24800 | 24800 | 24798 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
