# Measures of the cycle run

- Calls in all: 115
- Calls of the orchestrator: 33
- Calls of subagents: 82
- Mean context per call: 107321
- Mean context per call of the orchestrator: 126675
- Share of the context in calls above 200000 tokens: 0.0%
- Context of the orchestrator's first call: 44859
- Context of the orchestrator's middle call: 125572
- Context of the orchestrator's last call: 176931
- Cache written, 5 minutes: 125165
- Cache written, 1 hour: 302395
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator ffc5f3fd-4d32-400d-b572-f0aa0354366a | Claude Code | 33 | 44859 | 125572 | 176931 | 0 | 155102 | 0 | 0 | 2117 | 2 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24914 | 24914 | 24914 | 13376 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Author: add 5.6 model prices (the-way-author) | Claude Code | 66 | 25149 | 98098 | 147295 | 0 | 147293 | 0 | 0 | 31788 | 16 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 15 | 25077 | 103085 | 123327 | 111789 | 0 | 0 | 0 | 33300 | 4 | 44758 | 2 |
