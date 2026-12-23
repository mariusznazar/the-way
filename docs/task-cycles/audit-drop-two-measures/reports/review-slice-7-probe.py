"""Probe of the review of slice 7: every turn of a review round also serves a correction round.

Run with the root of a checkout of 2573ea22 as the working directory:
python -B <this file>
It reuses the helpers of process-audit/test_audit_count.py, so the count runs on a temporary
repository with its own locations file.
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / "process-audit"))
import test_audit_count as t  # noqa: E402


class Probe(t.Cost):
    def test_probe(self):
        stages = t.equal_stages(f"{t.WHOLE}, {t.CORRECTION}", f"{t.WHOLE}, {t.CORRECTION}")
        row, why = self.share_of(stages, t.fix_record(rounds=t.TWO_KINDS))
        print("row:", row[3:7], "reasons:", why + self.remarks_why())


if __name__ == "__main__":
    suite = unittest.TestSuite([Probe("test_probe")])
    raise SystemExit(not unittest.TextTestRunner().run(suite).wasSuccessful())
