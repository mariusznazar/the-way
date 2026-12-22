# Findings of the review of the whole change - range a093617b..826cf35a

No blocking finding. The Minor findings within the task, in the reviewer's words:

**M1. The skill does not state the condition of WAY-435 that the activity itself leaves a result.**
Within the task (*To do* 4).
- Place: `process-audit/SKILL.md:369-379`, the conditions under "Propose the candidate only where each of these holds".
- What: *To do* 4 and WAY-435 give two conditions: the activity itself leaves a result in the cycle's record, and its error would show elsewhere. The list holds the second and not the first. The first follows only indirectly: a run whose result the record does not give is not counted (lines 363-364), so the window of such an activity never fills.
- Why it matters: the outcome is the right one, so nothing wrong is proposed. A session has to derive the condition, though, and may name such an activity in the closing sentence as one that "gave nothing" with a window not full, where its result is in truth not recorded.
- Evidence: the lines named, read against WAY-435 (`foundations/decisions.md`, its first paragraph).

**M2. Two general sentences of step 3 still speak of every matter, though they fit points 1-4 alone.**
Within the task (*To do* 9).
- Place: `process-audit/SKILL.md:176-180` ("Before the question, name from the rows what they show as broken or out of date") and `:190-191` ("Where the rows show nothing to change, say so in one sentence; the question that the rows answer is then a question of assessment, open and with no recommendation").
- What: the sentences around them are now limited to points 1-4 or given for point 5. These two are not. Point 5 says that "None" "asks the human nothing", while the second sentence asks an open question where nothing is to change. The author's report says the general rule holds for points 1-4; the skill does not say it.
- Why it matters: point 5 is the more specific text and has no rows of the count, so a careful session follows it. A session that applies the general sentence asks the human one needless open question.
- Evidence: the lines named.
