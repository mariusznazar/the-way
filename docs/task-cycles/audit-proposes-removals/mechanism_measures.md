# Measures of the cycle run

- Calls in all: 125
- Calls of the orchestrator: 53
- Calls of subagents: 72
- Mean context per call: 177929
- Mean context per call of the orchestrator: 187862
- Share of the context in calls above 200000 tokens: 62.2%
- Context of the orchestrator's first call: 44832
- Context of the orchestrator's middle call: 184717
- Context of the orchestrator's last call: 250103
- Cache written, 5 minutes: 475047
- Cache written, 1 hour: 509657
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 175130
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 6e578191-23ea-4904-8d94-8df88c4db77e | Claude Code | 53 | 44832 | 184717 | 250103 | 0 | 228392 | 0 | 0 | 519 | 3 | 29661 | 2 |
| review of the whole change (the-way-stage) | Claude Code | 22 | 24959 | 169054 | 209187 | 373415 | 0 | 175130 | 1 | 101150 | 8 | 25681 | 1 |
| author of audit change (the-way-author) | Claude Code | 40 | 25006 | 230482 | 281267 | 0 | 281265 | 0 | 0 | 226838 | 24 | 29124 | 1 |
| review of the return step (the-way-stage) | Claude Code | 9 | 24957 | 63021 | 88291 | 76753 | 0 | 0 | 0 | 77830 | 9 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24881 | 24881 | 24881 | 24879 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
