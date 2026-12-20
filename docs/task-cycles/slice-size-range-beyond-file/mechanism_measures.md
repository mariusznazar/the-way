# Measures of the cycle run

- Calls in all: 135
- Calls of the orchestrator: 45
- Calls of subagents: 90
- Mean context per call: 114867
- Mean context per call of the orchestrator: 122809
- Share of the context in calls above 200000 tokens: 0.0%
- Context of the orchestrator's first call: 44049
- Context of the orchestrator's middle call: 124851
- Context of the orchestrator's last call: 173887
- Cache written, 5 minutes: 165757
- Cache written, 1 hour: 320069
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator d35e7ad9-cd03-44d3-aa04-9744107495e8 | Claude Code | 45 | 44049 | 124851 | 173887 | 0 | 155077 | 0 | 0 | 5680 | 2 | 0 | 0 |
| Author of slice_size change (the-way-author) | Claude Code | 48 | 25097 | 121045 | 164994 | 0 | 164992 | 0 | 0 | 15560 | 9 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24819 | 24819 | 24819 | 24817 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of whole change (the-way-stage) | Claude Code | 41 | 25020 | 107859 | 152414 | 140940 | 0 | 0 | 0 | 38151 | 6 | 45573 | 2 |
