# Measures of the cycle run

- Calls in all: 96
- Calls of the orchestrator: 37
- Calls of subagents: 59
- Mean context per call: 159759
- Mean context per call of the orchestrator: 166562
- Share of the context in calls above 200000 tokens: 47.7%
- Context of the orchestrator's first call: 44832
- Context of the orchestrator's middle call: 172433
- Context of the orchestrator's last call: 219658
- Cache written, 5 minutes: 276762
- Cache written, 1 hour: 459771
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 6e578191-23ea-4904-8d94-8df88c4db77e | Claude Code | 37 | 44832 | 172433 | 219658 | 0 | 197947 | 0 | 0 | 317 | 2 | 29661 | 2 |
| review of the whole change (the-way-stage) | Claude Code | 16 | 24959 | 155288 | 186032 | 175130 | 0 | 0 | 0 | 98034 | 6 | 25681 | 1 |
| author of audit change (the-way-author) | Claude Code | 33 | 25006 | 223409 | 261826 | 0 | 261824 | 0 | 0 | 203727 | 20 | 29124 | 1 |
| review of the return step (the-way-stage) | Claude Code | 9 | 24957 | 63021 | 88291 | 76753 | 0 | 0 | 0 | 77830 | 9 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24881 | 24881 | 24881 | 24879 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
