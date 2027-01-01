# Measures of the cycle run

- Calls in all: 73
- Calls of the orchestrator: 31
- Calls of subagents: 42
- Mean context per call: 155972
- Mean context per call of the orchestrator: 134582
- Share of the context in calls above 200000 tokens: 41.2%
- Context of the orchestrator's first call: 45087
- Context of the orchestrator's middle call: 140600
- Context of the orchestrator's last call: 183494
- Cache written, 5 minutes: 214213
- Cache written, 1 hour: 419337
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 91272560-6b36-4563-bda4-e725a927907c | Claude Code | 31 | 45087 | 140600 | 183494 | 0 | 164485 | 0 | 0 | 25418 | 4 | 0 | 0 |
| author (the-way-author) | Claude Code | 26 | 24993 | 222547 | 265754 | 0 | 254852 | 0 | 0 | 170011 | 19 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24880 | 24880 | 24880 | 13258 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| review whole change (the-way-stage) | Claude Code | 15 | 24948 | 179215 | 212577 | 200955 | 0 | 0 | 0 | 150373 | 7 | 36384 | 2 |
