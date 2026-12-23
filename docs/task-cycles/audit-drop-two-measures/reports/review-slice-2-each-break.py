"""Apply the reviewer's probe with only one of its three breaks: argv = probe, worktree, number."""
import pathlib
import re
import sys

probe, root, number = sys.argv[1], sys.argv[2], sys.argv[3]
text = pathlib.Path(probe).read_text("utf-8")
head, *parts = re.split(r"(?m)^(?=# M[123]:)", text)
sys.argv = [probe, root]
exec(compile(head + parts[int(number) - 1], probe, "exec"), {"__name__": "__main__"})
