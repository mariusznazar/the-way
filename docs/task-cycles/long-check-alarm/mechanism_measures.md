# Measures of the cycle run

- Calls in all: 244
- Calls of the orchestrator: 56
- Calls of subagents: 188
- Mean context per call: 196145
- Mean context per call of the orchestrator: 196659
- Share of the context in calls above 200000 tokens: 63.7%
- Context of the orchestrator's first call: 43930
- Context of the orchestrator's middle call: 211311
- Context of the orchestrator's last call: 280852
- Cache written, 5 minutes: 510040
- Cache written, 1 hour: 745199
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 162506
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 2945b845-ca92-412f-ab2d-1953d4077181 | Claude Code | 56 | 43930 | 211311 | 280852 | 0 | 260614 | 0 | 0 | 7909 | 6 | 62673 | 2 |
| Review of the return step (the-way-stage) | Claude Code | 50 | 24052 | 98542 | 152599 | 141889 | 0 | 0 | 0 | 68046 | 18 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 59 | 24053 | 133382 | 193073 | 344233 | 0 | 162506 | 1 | 56436 | 12 | 41777 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 23920 | 23920 | 23920 | 23918 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Author of long-check-alarm change (the-way-author) | Claude Code | 78 | 24097 | 327829 | 484587 | 0 | 484585 | 0 | 0 | 156177 | 30 | 6000 | 1 |
