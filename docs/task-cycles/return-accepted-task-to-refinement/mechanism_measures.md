# Measures of the cycle run

- Calls in all: 158
- Calls of the orchestrator: 41
- Calls of subagents: 117
- Mean context per call: 134256
- Mean context per call of the orchestrator: 165458
- Share of the context in calls above 200000 tokens: 4.0%
- Context of the orchestrator's first call: 44789
- Context of the orchestrator's middle call: 175364
- Context of the orchestrator's last call: 221219
- Cache written, 5 minutes: 441557
- Cache written, 1 hour: 378034
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 180028
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 0555a216-9973-4545-92cd-0007d15a947d | Claude Code | 41 | 44789 | 175364 | 221219 | 0 | 199417 | 0 | 0 | 10999 | 4 | 0 | 0 |
| Review the return step (the-way-stage) | Claude Code | 16 | 24932 | 48745 | 57067 | 57065 | 0 | 0 | 0 | 16090 | 6 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24806 | 24806 | 24806 | 24804 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Author the return-to-refinement change (the-way-author) | Claude Code | 43 | 24981 | 156642 | 190138 | 0 | 178617 | 0 | 0 | 115372 | 22 | 0 | 0 |
| Review the whole change (the-way-stage) | Claude Code | 57 | 24937 | 147582 | 191134 | 359688 | 0 | 180028 | 1 | 101036 | 18 | 40270 | 2 |
