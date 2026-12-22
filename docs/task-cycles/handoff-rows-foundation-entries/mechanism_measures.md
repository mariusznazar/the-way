# Measures of the cycle run

- Calls in all: 153
- Calls of the orchestrator: 47
- Calls of subagents: 106
- Mean context per call: 174966
- Mean context per call of the orchestrator: 148347
- Share of the context in calls above 200000 tokens: 51.8%
- Context of the orchestrator's first call: 44841
- Context of the orchestrator's middle call: 153626
- Context of the orchestrator's last call: 206707
- Cache written, 5 minutes: 289860
- Cache written, 1 hour: 496342
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 36409ee4-e1e4-4fbb-b230-845e1135e521 | Claude Code | 47 | 44841 | 153626 | 206707 | 0 | 187833 | 0 | 0 | 30193 | 6 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24859 | 24859 | 24859 | 13321 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| review of the return step (the-way-stage) | Claude Code | 13 | 24943 | 86600 | 96506 | 84968 | 0 | 0 | 0 | 52656 | 6 | 0 | 0 |
| the-way author of the change (the-way-author) | Claude Code | 72 | 25002 | 237600 | 308511 | 0 | 308509 | 0 | 0 | 100910 | 23 | 0 | 0 |
| review of the whole change (the-way-stage) | Claude Code | 20 | 24954 | 182201 | 203109 | 191571 | 0 | 0 | 0 | 8650 | 2 | 39486 | 2 |
