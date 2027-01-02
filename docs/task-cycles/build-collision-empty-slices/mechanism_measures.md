# Measures of the cycle run

- Calls in all: 66
- Calls of the orchestrator: 27
- Calls of subagents: 39
- Mean context per call: 109480
- Mean context per call of the orchestrator: 139354
- Share of the context in calls above 200000 tokens: 0.0%
- Context of the orchestrator's first call: 45013
- Context of the orchestrator's middle call: 151556
- Context of the orchestrator's last call: 169764
- Cache written, 5 minutes: 124380
- Cache written, 1 hour: 266995
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 5fbb3a62-8952-40df-b450-1f1825f33e35 | Claude Code | 27 | 45013 | 151556 | 169764 | 0 | 150862 | 0 | 0 | 5455 | 3 | 10188 | 1 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24904 | 24904 | 24904 | 13282 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 13 | 24958 | 98903 | 122720 | 111098 | 0 | 0 | 0 | 23948 | 3 | 34925 | 2 |
| Author of the two text fixes (the-way-author) | Claude Code | 25 | 25029 | 100271 | 116135 | 0 | 116133 | 0 | 0 | 20653 | 7 | 0 | 0 |
