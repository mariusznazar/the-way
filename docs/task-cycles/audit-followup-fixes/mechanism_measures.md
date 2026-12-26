# Measures of the cycle run

- Calls in all: 115
- Calls of the orchestrator: 40
- Calls of subagents: 75
- Mean context per call: 149531
- Mean context per call of the orchestrator: 144399
- Share of the context in calls above 200000 tokens: 26.2%
- Context of the orchestrator's first call: 45426
- Context of the orchestrator's middle call: 141213
- Context of the orchestrator's last call: 191234
- Cache written, 5 minutes: 263539
- Cache written, 1 hour: 402633
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 3fe64017-074e-4aaf-8460-8803a7390c11 | Claude Code | 40 | 45426 | 141213 | 191234 | 0 | 169521 | 0 | 0 | 261 | 2 | 30504 | 2 |
| Review the return step (the-way-stage) | Claude Code | 8 | 25200 | 54877 | 68021 | 56399 | 0 | 0 | 0 | 25346 | 3 | 0 | 0 |
| Author the audit fixes change (the-way-author) | Claude Code | 46 | 25253 | 190267 | 244782 | 0 | 233112 | 0 | 0 | 58977 | 18 | 0 | 0 |
| Review the whole change (the-way-stage) | Claude Code | 20 | 25208 | 156646 | 193634 | 182012 | 0 | 0 | 0 | 6108 | 3 | 20931 | 1 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 25130 | 25130 | 25130 | 25128 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
