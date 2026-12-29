# Measures of the cycle run

- Calls in all: 97
- Calls of the orchestrator: 38
- Calls of subagents: 59
- Mean context per call: 129121
- Mean context per call of the orchestrator: 138626
- Share of the context in calls above 200000 tokens: 11.4%
- Context of the orchestrator's first call: 45042
- Context of the orchestrator's middle call: 134513
- Context of the orchestrator's last call: 187573
- Cache written, 5 minutes: 275807
- Cache written, 1 hour: 365768
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 117258
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 5f1c529b-f714-4ef0-8cfa-23dc45b6c6aa | Claude Code | 38 | 45042 | 134513 | 187573 | 0 | 168641 | 0 | 0 | 36152 | 5 | 0 | 0 |
| Author: CI full-run wording (the-way-author) | Claude Code | 38 | 25128 | 120812 | 208797 | 0 | 197127 | 0 | 0 | 49986 | 10 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 20 | 25079 | 123643 | 156794 | 262430 | 0 | 117258 | 1 | 104108 | 11 | 40284 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24999 | 24999 | 24999 | 13377 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
