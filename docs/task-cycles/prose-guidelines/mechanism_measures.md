# Measures of the cycle run

- Calls in all: 81
- Calls of the orchestrator: 32
- Calls of subagents: 49
- Mean context per call: 153638
- Mean context per call of the orchestrator: 169793
- Share of the context in calls above 200000 tokens: 22.1%
- Context of the orchestrator's first call: 45164
- Context of the orchestrator's middle call: 175404
- Context of the orchestrator's last call: 218695
- Cache written, 5 minutes: 205720
- Cache written, 1 hour: 403812
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 7565f4b2-8330-41e7-9d78-d2ab6baed595 | Claude Code | 32 | 45164 | 175404 | 218695 | 0 | 196984 | 0 | 0 | 22758 | 5 | 30568 | 2 |
| Author of prose guidelines change (the-way-author) | Claude Code | 32 | 25048 | 181161 | 218414 | 0 | 206828 | 0 | 0 | 74618 | 17 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24881 | 24881 | 24881 | 24879 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 16 | 25009 | 150486 | 192379 | 180841 | 0 | 0 | 0 | 142065 | 13 | 39188 | 2 |
