# Measures of the cycle run

- Calls in all: 194
- Calls of the orchestrator: 65
- Calls of subagents: 129
- Mean context per call: 152994
- Mean context per call of the orchestrator: 198521
- Share of the context in calls above 200000 tokens: 24.2%
- Context of the orchestrator's first call: 44789
- Context of the orchestrator's middle call: 195657
- Context of the orchestrator's last call: 283182
- Cache written, 5 minutes: 640794
- Cache written, 1 hour: 450259
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 371160
- Calls of subagents with a cache write again: 2

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 0555a216-9973-4545-92cd-0007d15a947d | Claude Code | 65 | 44789 | 195657 | 283182 | 0 | 261380 | 0 | 0 | 18315 | 8 | 0 | 0 |
| Review the return step (the-way-stage) | Claude Code | 16 | 24932 | 48745 | 57067 | 57065 | 0 | 0 | 0 | 16090 | 6 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24806 | 24806 | 24806 | 24804 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Author the return-to-refinement change (the-way-author) | Claude Code | 49 | 24981 | 164197 | 200400 | 0 | 188879 | 0 | 0 | 119904 | 23 | 0 | 0 |
| Review the whole change (the-way-stage) | Claude Code | 63 | 24937 | 152703 | 199239 | 558925 | 0 | 371160 | 2 | 101036 | 18 | 40270 | 2 |
