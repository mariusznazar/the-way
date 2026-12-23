"""Probe of the review of slice 4. Run `python -B review-slice-4-probe.py <checkout> m2|m3` on a
throwaway checkout only: it edits `process-audit/record_items.py` there. Then run
`python -B process-audit/test_record_items.py`, `test_record_reading.py`, `test_audit_count.py` and
`test_process_versions.py` in that checkout. Exit code 0: the mutation was applied."""

import sys
from pathlib import Path

MUTATIONS = {
    # item_texts reads an item that stands in a code fence
    "m2": (
        'if fenced[index] or not line.startswith("- "):',
        'if not line.startswith("- "):',
    ),
    # item_texts no longer ends an item at a line at the left margin
    "m3": (
        "            if remarks_check.indent_of(text) == 0:\n                break\n            below",
        "            if remarks_check.indent_of(text) == 0:\n                continue\n            below",
    ),
}


def main() -> int:
    path = Path(sys.argv[1]) / "process-audit" / "record_items.py"
    old, new = MUTATIONS[sys.argv[2]]
    data = path.read_bytes()
    assert data.count(old.encode()) == 1
    path.write_bytes(data.replace(old.encode(), new.encode()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
