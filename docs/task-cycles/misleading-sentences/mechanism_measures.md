# Measures of the cycle run

- Calls in all: 116
- Calls of the orchestrator: 35
- Calls of subagents: 81
- Mean context per call: 213040
- Mean context per call of the orchestrator: 177179
- Share of the context in calls above 200000 tokens: 74.9%
- Context of the orchestrator's first call: 45067
- Context of the orchestrator's middle call: 190252
- Context of the orchestrator's last call: 232361
- Cache written, 5 minutes: 575320
- Cache written, 1 hour: 528024
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 271578
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 8bbd85a0-0e09-4a5b-a021-0637bffc6193 | Claude Code | 35 | 45067 | 190252 | 232361 | 0 | 210648 | 0 | 0 | 17387 | 6 | 0 | 0 |
| Author the sentence fixes (the-way-author) | Claude Code | 59 | 25014 | 264922 | 328962 | 0 | 317376 | 0 | 0 | 141299 | 25 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24889 | 24889 | 24889 | 13987 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 21 | 24963 | 247929 | 301293 | 561333 | 0 | 271578 | 1 | 80464 | 8 | 56200 | 2 |
