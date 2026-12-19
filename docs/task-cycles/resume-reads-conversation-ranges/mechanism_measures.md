# Measures of the cycle run

- Calls in all: 130
- Calls of the orchestrator: 35
- Calls of subagents: 95
- Mean context per call: 103836
- Mean context per call of the orchestrator: 110656
- Share of the context in calls above 200000 tokens: 0.0%
- Context of the orchestrator's first call: 44469
- Context of the orchestrator's middle call: 114251
- Context of the orchestrator's last call: 154577
- Cache written, 5 minutes: 178958
- Cache written, 1 hour: 268899
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 71e90609-d86a-4de9-a8bf-b11e9d8ef6af | Claude Code | 35 | 44469 | 114251 | 154577 | 0 | 135451 | 0 | 0 | 0 | 0 | 0 | 0 |
| Author of the change (the-way-author) | Claude Code | 42 | 25036 | 111144 | 133450 | 0 | 133448 | 0 | 0 | 58535 | 15 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24814 | 24814 | 24814 | 24812 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of whole change (the-way-stage) | Claude Code | 52 | 24965 | 113449 | 154148 | 154146 | 0 | 0 | 0 | 34515 | 14 | 36671 | 2 |
