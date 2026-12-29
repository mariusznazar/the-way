# Measures of the cycle run

- Calls in all: 111
- Calls of the orchestrator: 45
- Calls of subagents: 66
- Mean context per call: 177601
- Mean context per call of the orchestrator: 133151
- Share of the context in calls above 200000 tokens: 56.4%
- Context of the orchestrator's first call: 45049
- Context of the orchestrator's middle call: 129244
- Context of the orchestrator's last call: 193176
- Cache written, 5 minutes: 420193
- Cache written, 1 hour: 470529
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 200016
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator b39063fc-a863-4459-91dd-2ddc4e6eb311 | Claude Code | 45 | 45049 | 129244 | 193176 | 0 | 170608 | 0 | 0 | 10767 | 1 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 19 | 25100 | 193153 | 218444 | 406838 | 0 | 200016 | 1 | 45780 | 5 | 36288 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24977 | 24977 | 24977 | 13355 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Author of the change (the-way-author) | Claude Code | 46 | 25145 | 245039 | 310823 | 0 | 299921 | 0 | 0 | 158849 | 23 | 0 | 0 |
