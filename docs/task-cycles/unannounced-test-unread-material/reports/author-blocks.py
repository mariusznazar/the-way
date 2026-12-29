import re
from pathlib import Path

task = Path(".runs/task-cycles/unannounced-test-unread-material/task.md").read_text(encoding="utf-8")
texts = {n: " ".join(Path(n).read_text(encoding="utf-8").split()) for n in (
    "task-cycle/skill/SKILL.md", "task-cycle/skill/planning.md", "task-cycle/change/slice.md",
    "task-cycle/plan/SKILL.md", "foundations/decisions.md")}
for i, block in enumerate(re.findall(r"^ *```\n(.*?)\n *```", task, re.S | re.M), 1):
    words = " ".join(block.split())
    print(i, [(n, t.count(words)) for n, t in texts.items() if words in t], words[:50])
