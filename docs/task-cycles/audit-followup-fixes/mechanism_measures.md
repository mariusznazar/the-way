# Measures of the cycle run

- Calls in all: 147
- Calls of the orchestrator: 61
- Calls of subagents: 86
- Mean context per call: 165025
- Mean context per call of the orchestrator: 170206
- Share of the context in calls above 200000 tokens: 45.3%
- Context of the orchestrator's first call: 45426
- Context of the orchestrator's middle call: 181591
- Context of the orchestrator's last call: 240605
- Cache written, 5 minutes: 470005
- Cache written, 1 hour: 460942
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 193632
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 3fe64017-074e-4aaf-8460-8803a7390c11 | Claude Code | 61 | 45426 | 181591 | 240605 | 0 | 218601 | 0 | 0 | 261 | 2 | 30504 | 2 |
| Review the return step (the-way-stage) | Claude Code | 8 | 25200 | 54877 | 68021 | 56399 | 0 | 0 | 0 | 25346 | 3 | 0 | 0 |
| Author the audit fixes change (the-way-author) | Claude Code | 51 | 25253 | 196262 | 254011 | 0 | 242341 | 0 | 0 | 58977 | 18 | 0 | 0 |
| Review the whole change (the-way-stage) | Claude Code | 26 | 25208 | 171681 | 206468 | 388478 | 0 | 193632 | 1 | 20101 | 4 | 20931 | 1 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 25130 | 25130 | 25130 | 25128 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
