# Measures of the cycle run

- Calls in all: 226
- Calls of the orchestrator: 67
- Calls of subagents: 159
- Mean context per call: 165160
- Mean context per call of the orchestrator: 185422
- Share of the context in calls above 200000 tokens: 55.1%
- Context of the orchestrator's first call: 45125
- Context of the orchestrator's middle call: 189687
- Context of the orchestrator's last call: 267738
- Cache written, 5 minutes: 441435
- Cache written, 1 hour: 532284
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator ff80de42-5c33-4773-b770-aeedfe1cc17c | Claude Code | 67 | 45125 | 189687 | 267738 | 0 | 245936 | 0 | 0 | 12810 | 6 | 4997 | 1 |
| Review of correction 1 (the-way-stage) | Claude Code | 17 | 24906 | 72151 | 91364 | 91362 | 0 | 0 | 0 | 31166 | 9 | 0 | 0 |
| Author of the change (the-way-author) | Claude Code | 46 | 24919 | 230030 | 297869 | 0 | 286348 | 0 | 0 | 135184 | 20 | 0 | 0 |
| Review of the return step (the-way-stage) | Claude Code | 16 | 24870 | 67403 | 78385 | 66911 | 0 | 0 | 0 | 20009 | 4 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24804 | 24804 | 24804 | 24802 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 79 | 24871 | 178665 | 269834 | 258360 | 0 | 0 | 0 | 104993 | 28 | 85217 | 2 |
