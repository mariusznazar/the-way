# Measures of the cycle run

- Calls in all: 107
- Calls of the orchestrator: 28
- Calls of subagents: 79
- Mean context per call: 201028
- Mean context per call of the orchestrator: 146405
- Share of the context in calls above 200000 tokens: 70.2%
- Context of the orchestrator's first call: 45278
- Context of the orchestrator's middle call: 153872
- Context of the orchestrator's last call: 177798
- Cache written, 5 minutes: 488810
- Cache written, 1 hour: 503879
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 224782
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator bb16ef32-f807-42b3-8e53-303ac6eab78f | Claude Code | 28 | 45278 | 153872 | 177798 | 0 | 158922 | 0 | 0 | 24434 | 1 | 7873 | 1 |
| review of the whole change (the-way-stage) | Claude Code | 17 | 25224 | 205617 | 238883 | 463663 | 0 | 224782 | 1 | 9682 | 4 | 40769 | 2 |
| author of five cycle fixes (the-way-author) | Claude Code | 61 | 25269 | 252839 | 344959 | 0 | 344957 | 0 | 0 | 174596 | 19 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 25149 | 25149 | 25149 | 25147 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
