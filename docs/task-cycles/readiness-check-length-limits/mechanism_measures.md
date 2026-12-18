# Measures of the cycle run

- Calls in all: 224
- Calls of the orchestrator: 46
- Calls of subagents: 178
- Mean context per call: 143831
- Mean context per call of the orchestrator: 118571
- Share of the context in calls above 200000 tokens: 20.9%
- Context of the orchestrator's first call: 44008
- Context of the orchestrator's middle call: 119597
- Context of the orchestrator's last call: 172678
- Cache written, 5 minutes: 465951
- Cache written, 1 hour: 361829
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 200711
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator edb5245f-9157-4e02-aff5-a54b45b58e82 | Claude Code | 46 | 44008 | 119597 | 172678 | 0 | 153568 | 0 | 0 | 229 | 1 | 2014 | 1 |
| One author makes the change (the-way-author) | Claude Code | 82 | 24977 | 146565 | 208263 | 0 | 208261 | 0 | 0 | 45228 | 18 | 30962 | 1 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24804 | 24804 | 24804 | 24802 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 95 | 24975 | 166150 | 251912 | 441149 | 0 | 200711 | 1 | 65142 | 14 | 40496 | 2 |
