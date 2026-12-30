# Measures of the cycle run

- Calls in all: 104
- Calls of the orchestrator: 28
- Calls of subagents: 76
- Mean context per call: 178920
- Mean context per call of the orchestrator: 132406
- Share of the context in calls above 200000 tokens: 58.4%
- Context of the orchestrator's first call: 45073
- Context of the orchestrator's middle call: 139213
- Context of the orchestrator's last call: 175334
- Cache written, 5 minutes: 321494
- Cache written, 1 hour: 522003
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 33c6f9d5-ea0a-4f27-9127-1287ec35e8e8 | Claude Code | 28 | 45073 | 139213 | 175334 | 0 | 156460 | 0 | 0 | 7417 | 2 | 10738 | 1 |
| review of the return step (the-way-stage) | Claude Code | 7 | 25071 | 48837 | 84470 | 72848 | 0 | 0 | 0 | 61225 | 4 | 29163 | 1 |
| author: four cycle fixes (the-way-author) | Claude Code | 48 | 25128 | 224312 | 365545 | 0 | 365543 | 0 | 0 | 96380 | 18 | 0 | 0 |
| review of the whole change (the-way-stage) | Claude Code | 20 | 25086 | 178829 | 223648 | 223646 | 0 | 0 | 0 | 54239 | 6 | 41576 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 25002 | 25002 | 25002 | 25000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
