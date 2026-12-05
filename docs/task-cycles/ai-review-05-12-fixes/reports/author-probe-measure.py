import importlib.util
import subprocess
import sys

sys.dont_write_bytecode = True


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


old = load("old_rows", sys.argv[2])  # the script of the base, from git show 196ddca2:task-cycle/handoff_rows_check.py
new = load("new_rows", "task-cycle/handoff_rows_check.py")
LOOP2 = sys.argv[1]  # a checkout of the product repository whose cycles are measured


def git(*args):
    return subprocess.run(
        ["git", "-C", LOOP2, *args], capture_output=True, check=True
    ).stdout.decode("utf-8")


out = []
for commit, task in (
    ("53a0988", "katalog-przedmiotow"),
    ("4a29928", "pierwsze-narzedzie"),
    ("9b0a108", "samouczek"),
):
    base = f"docs/task-cycles/{task}"
    names = git("ls-tree", "-r", "--name-only", commit, base).split()
    table = new.settlements(git("show", f"{commit}:{base}/task.md"), task)
    plan = git("show", f"{commit}:{base}/plan.md")
    sources = new.entry_sources(plan, task)
    totals = [0, 0]
    detail = []
    lacked_all = []
    for name in names:
        if not name.endswith("handoff.md"):
            continue
        lines = git("show", f"{commit}:{name}").split("\n")
        if not any(line.startswith("### Slice ") for line in lines):
            continue
        for start, end in new.copied_sections(lines, name):
            section = "\n".join(lines[start:end])
            before = old.named_rows(section, table)
            through, lacked = new.entry_rows(section, sources, table)
            after = sorted(new.own_rows(section, table) | through)
            totals[0] += len(before)
            totals[1] += len(after)
            if before != after:
                detail.append(f"  {name.rsplit('/', 1)[1]} {lines[start][:30]}: {before} -> {after} (through entries {sorted(through)})")
            if lacked:
                lacked_all.append((name, sorted(lacked)))
    out.append(f"== {task}: entries {len(sources)}, rows named old {totals[0]}, new {totals[1]}; lacked {lacked_all}")
    for index, source in enumerate(sources, 1):
        out.append(f"  entry {index}: From={source!r} -> {sorted(new.own_rows(source, table))}")
    out.extend(detail)
open(sys.argv[3] + "/measure.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("done", len(out))

res = []
for commit, task in (
    ("53a0988", "katalog-przedmiotow"),
    ("4a29928", "pierwsze-narzedzie"),
    ("9b0a108", "samouczek"),
):
    base = f"docs/task-cycles/{task}"
    names = git("ls-tree", "-r", "--name-only", commit, base).split()
    table = new.settlements(git("show", f"{commit}:{base}/task.md"), task)
    total = 0
    shown = []
    for name in names:
        if not name.endswith("handoff.md"):
            continue
        lines = git("show", f"{commit}:{name}").split("\n")
        if not any(line.startswith("### Slice ") for line in lines):
            continue
        for start, end in new.copied_sections(lines, name):
            section = "\n".join(lines[start:end])
            total += len(new.own_rows(section, table))
            for found in new.ROW_NAMES.finditer(section):
                if found["table"] is None and name.rsplit("/", 1)[1].startswith("executor"):
                    left = " ".join(section[max(0, found.start() - 70) : found.end() + 20].split())
                    shown.append(f"  {name.rsplit('/', 1)[1]}: ...{left}...")
    res.append(f"== {task}: own rows alone {total}")
    res.extend(shown)
open(sys.argv[3] + "/residual.txt", "w", encoding="utf-8", newline="\n").write("\n".join(res) + "\n")
print("done", len(res))
