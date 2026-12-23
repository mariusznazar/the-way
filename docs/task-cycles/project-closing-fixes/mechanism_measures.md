# Measures of the cycle run

- Calls in all: 140
- Calls of the orchestrator: 37
- Calls of subagents: 103
- Mean context per call: 175294
- Mean context per call of the orchestrator: 160685
- Share of the context in calls above 200000 tokens: 52.6%
- Context of the orchestrator's first call: 45452
- Context of the orchestrator's middle call: 160739
- Context of the orchestrator's last call: 220559
- Cache written, 5 minutes: 470010
- Cache written, 1 hour: 492074
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 189345
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 5799b40b-0f63-4ce0-b73b-cb7b038b43de | Claude Code | 37 | 45452 | 160739 | 220559 | 0 | 198190 | 0 | 0 | 51162 | 7 | 4605 | 1 |
| review return step (the-way-stage) | Claude Code | 8 | 24980 | 53962 | 83569 | 72031 | 0 | 0 | 0 | 30142 | 4 | 0 | 0 |
| author (the-way-author) | Claude Code | 63 | 25056 | 227572 | 305470 | 0 | 293884 | 0 | 0 | 19126 | 10 | 0 | 0 |
| review whole change (the-way-stage) | Claude Code | 31 | 24981 | 165992 | 218006 | 396449 | 0 | 189345 | 1 | 46543 | 4 | 35496 | 2 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24889 | 24889 | 24889 | 1530 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
