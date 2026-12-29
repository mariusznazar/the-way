# Measures of the cycle run

- Calls in all: 78
- Calls of the orchestrator: 28
- Calls of subagents: 50
- Mean context per call: 156571
- Mean context per call of the orchestrator: 106347
- Share of the context in calls above 200000 tokens: 54.3%
- Context of the orchestrator's first call: 45049
- Context of the orchestrator's middle call: 110891
- Context of the orchestrator's last call: 153965
- Cache written, 5 minutes: 212651
- Cache written, 1 hour: 414045
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator b39063fc-a863-4459-91dd-2ddc4e6eb311 | Claude Code | 28 | 45049 | 110891 | 153965 | 0 | 131848 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 15 | 25100 | 165351 | 210918 | 199296 | 0 | 0 | 0 | 45780 | 5 | 36288 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24977 | 24977 | 24977 | 13355 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Author of the change (the-way-author) | Claude Code | 34 | 25145 | 236628 | 293099 | 0 | 282197 | 0 | 0 | 152946 | 21 | 0 | 0 |
