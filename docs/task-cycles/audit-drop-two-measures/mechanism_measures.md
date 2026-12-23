# Measures of the cycle run

- Calls in all: 1322
- Calls of the orchestrator: 167
- Calls of subagents: 1155
- Mean context per call: 189516
- Mean context per call of the orchestrator: 239174
- Share of the context in calls above 200000 tokens: 61.1%
- Context of the orchestrator's first call: 45096
- Context of the orchestrator's middle call: 292098
- Context of the orchestrator's last call: 193641
- Cache written, 5 minutes: 7791540
- Cache written, 1 hour: 515410
- Cache written again by the orchestrator: 0
- Calls of the orchestrator with a cache write again: 0
- Cache written again by subagents: 2872071
- Calls of subagents with a cache write again: 16

## Agents

| Agent | Tool | Calls | First call | Middle call | Last call | Cache written, 5 minutes | Cache written, 1 hour | Cache written again | Calls with a cache write again | Decision log bytes | Decision log reads | Decision index bytes | Decision index reads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| orchestrator 07249293-4389-4834-8725-746ba02a22fe | Claude Code | 167 | 45096 | 292098 | 193641 | 0 | 515410 | 0 | 0 | 30663 | 15 | 0 | 0 |
| review of slice 9 (the-way-stage) | Claude Code | 32 | 25025 | 139185 | 174074 | 296632 | 0 | 134096 | 1 | 12403 | 3 | 0 | 0 |
| executor of slice 1 (the-way-stage) | Claude Code | 152 | 25007 | 250332 | 333553 | 629786 | 0 | 307795 | 1 | 20172 | 6 | 0 | 0 |
| planner of audit change (the-way-stage) | Claude Code | 24 | 24973 | 266639 | 329331 | 317793 | 0 | 0 | 0 | 139609 | 16 | 28965 | 2 |
| review of slice 6 (the-way-stage) | Claude Code | 37 | 25025 | 137491 | 201876 | 190338 | 0 | 0 | 0 | 41015 | 5 | 0 | 0 |
| review of slice 4 (the-way-stage) | Claude Code | 25 | 25025 | 124250 | 143305 | 255278 | 0 | 123511 | 1 | 17985 | 1 | 0 | 0 |
| executor of slice 5 (the-way-stage) | Claude Code | 24 | 25001 | 220646 | 239382 | 227844 | 0 | 0 | 0 | 45882 | 2 | 0 | 0 |
| foundation entries of plan (the-way-stage) | Claude Code | 23 | 24985 | 195688 | 243669 | 232131 | 0 | 0 | 0 | 100276 | 15 | 43516 | 1 |
| return step (the-way-stage) | Claude Code | 35 | 25025 | 206916 | 254771 | 243233 | 0 | 0 | 0 | 18116 | 7 | 0 | 0 |
| review of the whole change (the-way-stage) | Claude Code | 33 | 25022 | 91913 | 157843 | 611119 | 0 | 110787 | 1 | 138710 | 12 | 7296 | 1 |
| executor of slice 4 (the-way-stage) | Claude Code | 125 | 25054 | 167929 | 260830 | 477285 | 0 | 228017 | 1 | 10109 | 4 | 0 | 0 |
| review of slice 7 (the-way-stage) | Claude Code | 33 | 25025 | 119333 | 168159 | 554654 | 0 | 398033 | 3 | 19996 | 6 | 0 | 0 |
| executor of slice 2 (the-way-stage) | Claude Code | 192 | 25034 | 216418 | 317308 | 585398 | 0 | 279652 | 1 | 5926 | 6 | 0 | 0 |
| executor of slice 7 (the-way-stage) | Claude Code | 39 | 25037 | 189182 | 222626 | 404423 | 0 | 193335 | 1 | 32571 | 5 | 0 | 0 |
| fix of whole-change findings (the-way-stage) | Claude Code | 33 | 25059 | 183591 | 215600 | 204062 | 0 | 0 | 0 | 77332 | 7 | 0 | 0 |
| executor of slice 6 (the-way-stage) | Claude Code | 43 | 25037 | 216196 | 250444 | 470486 | 0 | 231580 | 1 | 28063 | 4 | 0 | 0 |
| executor of slice 8 (the-way-stage) | Claude Code | 39 | 25037 | 165975 | 201298 | 358673 | 0 | 168913 | 1 | 14928 | 1 | 0 | 0 |
| model probe 1 (the-way-stage) | Claude Code | 1 | 24889 | 24889 | 24889 | 1530 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| executor of slice 3 (the-way-stage) | Claude Code | 123 | 25053 | 200920 | 266483 | 255580 | 0 | 0 | 0 | 17534 | 3 | 0 | 0 |
| executor of slice 9 (the-way-stage) | Claude Code | 62 | 25037 | 222563 | 303789 | 546029 | 0 | 253778 | 1 | 57145 | 10 | 0 | 0 |
| review of the return step (the-way-stage) | Claude Code | 21 | 25016 | 178477 | 200045 | 366764 | 0 | 177621 | 1 | 13860 | 5 | 0 | 0 |
| review of slice 8 (the-way-stage) | Claude Code | 31 | 25025 | 109753 | 149206 | 256321 | 0 | 118653 | 1 | 23063 | 2 | 0 | 0 |
| review of slice 2 (the-way-stage) | Claude Code | 28 | 25010 | 142721 | 170783 | 306181 | 0 | 146300 | 1 | 32933 | 4 | 0 | 0 |
