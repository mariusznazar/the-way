# Measures of the cycle run

- Calls in all: 163
- Calls of the orchestrator: 57
- Calls of subagents: 106
- Mean context per call: 116410
- Mean context per call of the orchestrator: 135447
- Share of the context in calls above 200000 tokens: 0.0%
- Context of the orchestrator's first call: 44469
- Context of the orchestrator's middle call: 130997
- Context of the orchestrator's last call: 184481
- Cache written, 5 minutes: 340501
- Cache written, 1 hour: 301743
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 154146
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 71e90609-d86a-4de9-a8bf-b11e9d8ef6af | Claude Code | 57 | 44469 | 130997 | 184481 | 0 | 165230 | 0 | 0 | 11478 | 4 | 0 | 0 |
| Author of the change (the-way-author) | Claude Code | 47 | 25036 | 113608 | 136515 | 0 | 136513 | 0 | 0 | 58535 | 15 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24814 | 24814 | 24814 | 24812 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of whole change (the-way-stage) | Claude Code | 58 | 24965 | 118004 | 161545 | 315689 | 0 | 154146 | 1 | 34755 | 15 | 36671 | 2 |
