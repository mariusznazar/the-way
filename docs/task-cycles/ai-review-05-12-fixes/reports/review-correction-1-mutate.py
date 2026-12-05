"""Write one mutation of the rows check into a directory, checking that the replaced text exists.

Usage: python -B mutate.py SOURCE TARGET_DIR NUMBER
"""

import sys
from pathlib import Path

MUTATIONS = {
    # 1: every pipe divides cells, escaped or not
    "1": (r'CELL_DIVIDER = re.compile(r"(?<!\\)\|")', r'CELL_DIVIDER = re.compile(r"\|")'),
    # 2: every bar at the end of the line is taken off, escaped or not
    "2": (r'OUTER_PIPES = re.compile(r"^\|+|(?<!\\)\|+$")', r'OUTER_PIPES = re.compile(r"^\|+|\|+$")'),
    # 3: the backslash of an escaped pipe is kept in the cell's words
    "3": (r'part.replace("\\|", "|").strip()', r"part.strip()"),
}

source, target, number = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
text = source.read_bytes().decode("utf-8")
old, new = MUTATIONS[number]
if text.count(old) != 1:
    sys.exit(f"mutation {number}: the text to replace stands {text.count(old)} times")
(target / "handoff_rows_check.py").write_bytes(text.replace(old, new).encode("utf-8"))
print(f"mutation {number} written")
