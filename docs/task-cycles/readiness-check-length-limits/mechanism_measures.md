# Measures of the cycle run

- Calls in all: 286
- Calls of the orchestrator: 72
- Calls of subagents: 214
- Mean context per call: 161320
- Mean context per call of the orchestrator: 145425
- Share of the context in calls above 200000 tokens: 37.4%
- Context of the orchestrator's first call: 44008
- Context of the orchestrator's middle call: 146642
- Context of the orchestrator's last call: 207779
- Cache written, 5 minutes: 751874
- Cache written, 1 hour: 423450
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 452621
- Calls of subagents with a cache write again: 2

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator edb5245f-9157-4e02-aff5-a54b45b58e82 | Claude Code | 72 | 44008 | 146642 | 207779 | 0 | 188580 | 0 | 0 | 229 | 1 | 2014 | 1 |
| One author makes the change (the-way-author) | Claude Code | 101 | 24977 | 156680 | 234872 | 0 | 234870 | 0 | 0 | 50979 | 19 | 30962 | 1 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24804 | 24804 | 24804 | 24802 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 112 | 24975 | 175762 | 285925 | 727072 | 0 | 452621 | 2 | 69108 | 17 | 40496 | 2 |
