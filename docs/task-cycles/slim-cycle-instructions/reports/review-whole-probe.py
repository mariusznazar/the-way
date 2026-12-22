"""Probe of the review of the whole change: items held by the opening line of the remarks.
Run from the worktree's root: python -B <this file>"""
import subprocess
import sys
import tempfile
from pathlib import Path


def run(*arguments):
    done = subprocess.run(
        [sys.executable, "-B", "task-cycle/remarks_check.py", *arguments],
        capture_output=True, text=True, encoding="utf-8",
    )
    print("  exit", done.returncode, "|", done.stdout.strip().splitlines()[-1])


for items in (["no", "the route is unclear"], ["one", "the route is unclear"], ["the-way"]):
    with tempfile.TemporaryDirectory(dir=".runs") as directory:
        record = Path(directory)
        (record / "reports").mkdir()
        (record / "cycle.md").write_text("- Process remarks on the-way: none\n", encoding="utf-8")
        body = "".join(f"- {item}\n" for item in items)
        (record / "reports" / "01-report.md").write_text(
            "## Searches not found or unclear\n\n" + body, encoding="utf-8"
        )
        print("items:", items)
        for _ in range(2):
            run("--apply", directory)
            print("  record:", ascii((record / "cycle.md").read_text(encoding="utf-8")))
