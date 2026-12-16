# Measures of the cycle run

- Calls in all: 205
- Calls of the orchestrator: 61
- Calls of subagents: 144
- Mean context per call: 151534
- Mean context per call of the orchestrator: 191803
- Share of the context in calls above 200000 tokens: 42.3%
- Context of the orchestrator's first call: 44713
- Context of the orchestrator's middle call: 180238
- Context of the orchestrator's last call: 264723
- Cache written, 5 minutes: 359674
- Cache written, 1 hour: 487227
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 0
- Calls of subagents with a cache write again: 0

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator e02b128f-67af-4c7f-bff7-7688e5d3d371 | Claude Code | 61 | 44713 | 180238 | 264723 | 0 | 245854 | 0 | 0 | 24750 | 9 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24724 | 24724 | 24724 | 24722 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of the return step (the-way-stage) | Claude Code | 16 | 24860 | 62653 | 77896 | 66422 | 0 | 0 | 0 | 26329 | 10 | 0 | 0 |
| Author of the styleguide change (the-way-author) | Claude Code | 57 | 24909 | 188992 | 241375 | 0 | 241373 | 0 | 0 | 66886 | 32 | 17842 | 1 |
| Review of correction 1 (the-way-stage) | Claude Code | 16 | 24884 | 58348 | 68196 | 68194 | 0 | 0 | 0 | 24326 | 7 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 54 | 24862 | 154183 | 211810 | 200336 | 0 | 0 | 0 | 66639 | 18 | 11296 | 2 |
