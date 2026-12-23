# Measures of the cycle run

- Calls in all: 94
- Calls of the orchestrator: 29
- Calls of subagents: 65
- Mean context per call: 184116
- Mean context per call of the orchestrator: 145447
- Share of the context in calls above 200000 tokens: 62.3%
- Context of the orchestrator's first call: 45004
- Context of the orchestrator's middle call: 152582
- Context of the orchestrator's last call: 190677
- Cache written, 5 minutes: 239666
- Cache written, 1 hour: 464939
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 1fda7ae1-9dff-409b-85c6-5eebe8ac2c3e | Claude Code | 29 | 45004 | 152582 | 190677 | 0 | 168966 | 0 | 0 | 13498 | 5 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 14 | 25011 | 145574 | 237196 | 225658 | 0 | 0 | 0 | 48031 | 6 | 80985 | 3 |
| Author of the rule changes (the-way-author) | Claude Code | 50 | 25060 | 247309 | 307559 | 0 | 295973 | 0 | 0 | 155937 | 27 | 14572 | 1 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24910 | 24910 | 24910 | 14008 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
