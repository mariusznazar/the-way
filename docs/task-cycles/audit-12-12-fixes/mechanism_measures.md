# Measures of the cycle run

- Calls in all: 260
- Calls of the orchestrator: 36
- Calls of subagents: 224
- Mean context per call: 291568
- Mean context per call of the orchestrator: 155301
- Share of the context in calls above 200000 tokens: 83.9%
- Context of the orchestrator's first call: 44257
- Context of the orchestrator's middle call: 156323
- Context of the orchestrator's last call: 213115
- Cache written, 5 minutes: 602035
- Cache written, 1 hour: 881197
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 241184
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator f2088476-3a23-4d68-8470-641f8acc103c | Claude Code | 36 | 44257 | 156323 | 213115 | 0 | 194314 | 0 | 0 | 27652 | 4 | 9827 | 1 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24667 | 24667 | 24667 | 24665 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 88 | 24768 | 197203 | 254712 | 495894 | 0 | 241184 | 1 | 67939 | 11 | 57413 | 2 |
| Author of audit fixes (the-way-author) | Claude Code | 111 | 24808 | 535004 | 686885 | 0 | 686883 | 0 | 0 | 154254 | 38 | 43028 | 2 |
| Review of the return step (the-way-stage) | Claude Code | 24 | 24770 | 59272 | 92920 | 81476 | 0 | 0 | 0 | 22791 | 3 | 0 | 0 |
