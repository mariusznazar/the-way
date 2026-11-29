# Measures of the cycle run

- Calls in all: 1204
- Calls of the orchestrator: 156
- Calls of subagents: 1048
- Mean context per call: 183496
- Mean context per call of the orchestrator: 276271
- Share of the context in calls above 200000 tokens: 60.7%
- Context of the orchestrator's first call: 43626
- Context of the orchestrator's middle call: 268974
- Context of the orchestrator's last call: 444467
- Cache written, 5 minutes: 4248638
- Cache written, 1 hour: 443862
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 880069
- Calls of subagents with a cache write again: 3

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator ca49e236-d68c-4f70-a9b2-a90967765b53 | Claude Code | 156 | 43626 | 268974 | 444467 | 0 | 443862 | 0 | 0 | 12378 | 12 | 0 | 0 |
| Review of slice 7 (the-way-stage) | Claude Code | 67 | 24796 | 138995 | 176598 | 176596 | 0 | 0 | 0 | 46936 | 6 | 0 | 0 |
| Slice 8 executor (the-way-stage) | Claude Code | 146 | 24794 | 234801 | 279524 | 279522 | 0 | 0 | 0 | 21595 | 3 | 0 | 0 |
| Review of the whole change (the-way-stage) | Claude Code | 101 | 24791 | 269136 | 396885 | 1095090 | 0 | 709550 | 2 | 183050 | 21 | 103839 | 2 |
| Slice 1 executor (the-way-stage) | Claude Code | 14 | 24815 | 79670 | 92010 | 92008 | 0 | 0 | 0 | 27650 | 6 | 0 | 0 |
| Return step of correction 1 (the-way-stage) | Claude Code | 24 | 24796 | 65545 | 78153 | 66808 | 0 | 0 | 0 | 37576 | 8 | 0 | 0 |
| Slice 2 executor (the-way-stage) | Claude Code | 12 | 24815 | 69746 | 82926 | 71558 | 0 | 0 | 0 | 2078 | 2 | 0 | 0 |
| Review of slice 4 (the-way-stage) | Claude Code | 36 | 24796 | 108444 | 142005 | 142003 | 0 | 0 | 0 | 56711 | 8 | 0 | 0 |
| Slice 6 executor (the-way-stage) | Claude Code | 47 | 24794 | 136220 | 156266 | 156264 | 0 | 0 | 0 | 31769 | 7 | 0 | 0 |
| Write the plan's foundation entries (the-way-stage) | Claude Code | 75 | 24795 | 220603 | 272297 | 260952 | 0 | 0 | 0 | 190139 | 61 | 6728 | 2 |
| Correction 1 agent (the-way-stage) | Claude Code | 28 | 24894 | 74117 | 88740 | 88738 | 0 | 0 | 0 | 7568 | 2 | 0 | 0 |
| Slice 3 executor (the-way-stage) | Claude Code | 29 | 24815 | 153687 | 175988 | 164620 | 0 | 0 | 0 | 30627 | 4 | 0 | 0 |
| Plan the change into slices (the-way-stage) | Claude Code | 110 | 24780 | 227475 | 355633 | 344288 | 0 | 0 | 0 | 116347 | 20 | 79843 | 2 |
| Fix of the whole review's Minor findings (the-way-stage) | Claude Code | 85 | 24897 | 159921 | 237547 | 237545 | 0 | 0 | 0 | 55811 | 21 | 0 | 0 |
| Slice 7 executor (the-way-stage) | Claude Code | 79 | 24794 | 200690 | 271275 | 259930 | 0 | 0 | 0 | 21095 | 4 | 0 | 0 |
| Return step (the-way-stage) | Claude Code | 51 | 24782 | 176886 | 212916 | 201571 | 0 | 0 | 0 | 130973 | 14 | 0 | 0 |
| Slice 4 executor (the-way-stage) | Claude Code | 74 | 24815 | 142907 | 177512 | 336663 | 0 | 170519 | 1 | 17805 | 12 | 0 | 0 |
| Slice 5 executor (the-way-stage) | Claude Code | 20 | 24815 | 90964 | 113040 | 101672 | 0 | 0 | 0 | 23022 | 4 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24605 | 24605 | 24605 | 24603 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Review of slice 8 (the-way-stage) | Claude Code | 49 | 24796 | 117149 | 148209 | 148207 | 0 | 0 | 0 | 49246 | 5 | 0 | 0 |
