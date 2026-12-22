"""Walk: the new script on the records of past cycles of a product, read through git show."""

import re
import subprocess
import sys
from pathlib import Path

repo = sys.argv[1]
out = Path(".runs/author/walk")
out.mkdir(parents=True, exist_ok=True)
script = "task-cycle/handoff_rows_check.py"


def git(*args: str) -> str | None:
    run = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    return run.stdout.decode("utf-8") if run.returncode == 0 else None


def run(*args: str) -> tuple[int, str, str]:
    r = subprocess.run([sys.executable, "-B", script, *args], capture_output=True, encoding="utf-8")
    return r.returncode, r.stdout, r.stderr


log = []
for commit, cycle in (("da27cf3", "wiedza"), ("8192a22", "odrzucony-zapis-bez-utraty"), ("1109ea59", "ekran-wyprawy")):
    base = f"docs/task-cycles/{cycle}"
    names = git("ls-tree", "-r", "--name-only", commit, base).split()
    task_names = [n for n in names if n.endswith(("/task.md", "/frozen-task.md"))]
    plan = git("show", f"{commit}:{base}/plan.md")
    task = git("show", f"{commit}:{task_names[0]}") if task_names else None
    if task is None:
        # The record names the frozen task by its path in cycle.md; search the tree for it.
        found = [n for n in git("ls-tree", "-r", "--name-only", commit).split() if n.endswith(f"{cycle}.md")]
        log.append(f"{cycle}: task candidates {found}")
        task = git("show", f"{commit}:{found[0]}") if found else None
    if task is None or plan is None:
        log.append(f"{cycle}: task or plan missing")
        continue
    (out / f"{cycle}-task.md").write_text(task, encoding="utf-8", newline="")
    (out / f"{cycle}-plan.md").write_text(plan, encoding="utf-8", newline="")
    totals = dict(handoffs=0, written=0, warnings=0, second_bad=0, errors=0)
    for name in names:
        if not re.search(r"(executor|reviewer|slice)[^/]*handoff[^/]*\.md$", name):
            continue
        text = git("show", f"{commit}:{name}")
        if "\n### Slice " not in text:
            continue
        # Drop the block of the old form, so that the run fills the handoff as a fresh one.
        text = re.sub(r"\nRows of the task's \*Settlements to record\* that the section above names:\r?\n(?:(?:- .*|\s*)\r?\n)*", "\n", text)
        handoff = out / f"{cycle}-{Path(name).name}"
        handoff.write_text(text, encoding="utf-8", newline="")
        args = (str(handoff), str(out / f"{cycle}-task.md"), str(out / f"{cycle}-plan.md"), "--fix")
        code, stdout, stderr = run(*args)
        totals["handoffs"] += 1
        if code:
            totals["errors"] += 1
            log.append(f"{name}: exit {code} {stderr.strip()}")
            continue
        totals["written"] += "wrote " in stdout
        totals["warnings"] += stdout.count("Warning: ")
        before = handoff.read_bytes()
        code2, stdout2, _ = run(*args)
        if code2 or handoff.read_bytes() != before or "wrote " in stdout2:
            totals["second_bad"] += 1
        if name.endswith(("executor-11-handoff.md", "executor-17-handoff.md", "executor-3-handoff.md")):
            log.append(f"--- {name}\n{stdout}")
            after = handoff.read_text(encoding="utf-8")
            at = after.find("Rows of the ")
            log.append(after[at : at + 2500] if at >= 0 else "(no block)")
    log.append(f"{cycle}: {totals}")
(out / "log.txt").write_text("\n".join(log), encoding="utf-8")
print(len(log))
