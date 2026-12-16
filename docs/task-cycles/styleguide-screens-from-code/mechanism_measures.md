# Measures of the cycle run

- Calls in all: 159
- Calls of the orchestrator: 38
- Calls of subagents: 121
- Mean context per call: 143795
- Mean context per call of the orchestrator: 159080
- Share of the context in calls above 200000 tokens: 25.4%
- Context of the orchestrator's first call: 44713
- Context of the orchestrator's middle call: 160280
- Context of the orchestrator's last call: 212039
- Cache written, 5 minutes: 291480
- Cache written, 1 hour: 425223
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator e02b128f-67af-4c7f-bff7-7688e5d3d371 | Claude Code | 38 | 44713 | 160280 | 212039 | 0 | 193172 | 0 | 0 | 9982 | 6 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24724 | 24724 | 24724 | 24722 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of the return step (the-way-stage) | Claude Code | 16 | 24860 | 62653 | 77896 | 66422 | 0 | 0 | 0 | 26329 | 10 | 0 | 0 |
| Author of the styleguide change (the-way-author) | Claude Code | 50 | 24909 | 187444 | 232053 | 0 | 232051 | 0 | 0 | 63115 | 31 | 17842 | 1 |
| Review of the whole change (the-way-stage) | Claude Code | 54 | 24862 | 154183 | 211810 | 200336 | 0 | 0 | 0 | 66639 | 18 | 11296 | 2 |
