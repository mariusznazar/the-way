# Measures of the cycle run

- Calls in all: 72
- Calls of the orchestrator: 33
- Calls of subagents: 39
- Mean context per call: 100899
- Mean context per call of the orchestrator: 137313
- Share of the context in calls above 200000 tokens: 0.0%
- Context of the orchestrator's first call: 44869
- Context of the orchestrator's middle call: 151305
- Context of the orchestrator's last call: 172859
- Cache written, 5 minutes: 129960
- Cache written, 1 hour: 238872
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator c2192144-7ca9-4ae4-91e1-412f77595a2f | Claude Code | 33 | 44869 | 151305 | 172859 | 0 | 153922 | 0 | 0 | 13000 | 4 | 0 | 0 |
| Author of the plan-correction paragraph (the-way-author) | Claude Code | 27 | 25085 | 68489 | 84952 | 0 | 84950 | 0 | 0 | 14417 | 8 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 11 | 25013 | 94621 | 128314 | 116692 | 0 | 0 | 0 | 44575 | 4 | 46761 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24890 | 24890 | 24890 | 13268 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
