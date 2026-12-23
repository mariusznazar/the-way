"""Compare the two results of the count: base against head. Prints counts and differing lines."""
import difflib
import pathlib
import re
import sys

here = pathlib.Path(__file__).resolve().parent
read = lambda n: (here / f"result-{n}" / "count-latest.md").read_text("utf-8").splitlines()
base, head = read("base"), read("head")
for name, lines in (("base", base), ("head", head)):
    print(name, len(lines), "gate_times:", sum("gate_times" in x for x in lines),
          "Gate runs sections:", lines.count("## Gate runs"),
          "Gate rows:", sum("| Gate runs" in x for x in lines))
kept, skip = [], False
for line in base:
    if line.startswith("## "):
        skip = line == "## Gate runs"
    if not skip and "| Gate runs" not in line:
        kept.append(line)
diff = [x for x in difflib.unified_diff(kept, head, n=0, lineterm="") if not x.startswith("@@")]
out = here / "compare.diff"
out.write_text("\n".join(diff), "utf-8")
print("differing lines:", len(diff))
