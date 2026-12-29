# Measures of the cycle run

- Calls in all: 129
- Calls of the orchestrator: 59
- Calls of subagents: 70
- Mean context per call: 147696
- Mean context per call of the orchestrator: 156146
- Share of the context in calls above 200000 tokens: 11.8%
- Context of the orchestrator's first call: 45189
- Context of the orchestrator's middle call: 163642
- Context of the orchestrator's last call: 208981
- Cache written, 5 minutes: 436954
- Cache written, 1 hour: 381892
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 173552
- Calls of subagents with a cache write again: 1

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 23edfcfd-ba1a-44a1-b78b-364a384b0b0c | Claude Code | 59 | 45189 | 163642 | 208981 | 0 | 189861 | 0 | 0 | 8567 | 7 | 4123 | 1 |
| Review of the return step (the-way-stage) | Claude Code | 7 | 25116 | 63855 | 76083 | 65181 | 0 | 0 | 0 | 74355 | 8 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24983 | 24983 | 24983 | 13361 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Author of the whole change (the-way-author) | Claude Code | 41 | 25165 | 170072 | 203701 | 0 | 192031 | 0 | 0 | 100868 | 35 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 21 | 25114 | 174148 | 196482 | 358412 | 0 | 173552 | 1 | 36723 | 8 | 41217 | 2 |
